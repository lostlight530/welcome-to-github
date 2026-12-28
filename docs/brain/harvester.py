"""Profile-driven GitHub document harvester using only the standard library."""
import base64
import datetime as dt
import difflib
import fnmatch
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
import urllib.parse
from pathlib import Path

from document_hygiene import atomic_write, render_snapshot, validate_owned_punctuation


TEXT_SOURCE_SUFFIXES = frozenset({'.md', '.mdx', '.markdown', '.rst', '.txt', '.py', '.ipynb'})


class Harvester:
    def __init__(self, root=None):
        here = Path(__file__).resolve()
        if root is not None and (Path(root) / "inputs").exists():
            self.inputs = Path(root) / "inputs"
            self.profile_path = Path(root) / "source_profiles.json"
        else:
            project = Path(root) if root else here.parents[3]
            self.inputs = project / "data" / "inputs"
            self.profile_path = self.inputs / "source_profiles.json"
        self.state_path = self.inputs / ".harvester_state.json"
        self.token = os.environ.get("GITHUB_TOKEN", "")
        self.dry = os.environ.get("HARVESTER_DRY_RUN", "0") == "1"
        self.bootstrap = os.environ.get("HARVESTER_BOOTSTRAP", "0") == "1"
        self.profiles = self._json(self.profile_path, label="source profiles")
        old = self._json(
            self.state_path,
            label="harvester state",
            allow_missing=self.bootstrap,
            default={"schema_version": 5, "repositories": {}},
        )
        old_schema = old.get("schema_version", 3) if isinstance(old, dict) else None
        self.state = self._validated_state(old)
        self.validate_profiles()
        self._migrate_and_validate_snapshot_state(old_schema)

    @staticmethod
    def _json(path, *, label, allow_missing=False, default=None):
        path = Path(path)
        try:
            raw = path.read_text(encoding="utf-8")
        except FileNotFoundError:
            if allow_missing:
                return default
            raise FileNotFoundError(f"required {label} file is missing: {path}")
        except OSError as exc:
            raise OSError(f"failed to read {label}: {path}: {exc}") from exc
        try:
            return json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid JSON in {label}: {path}: {exc}") from exc

    @staticmethod
    def _validated_state(state):
        if not isinstance(state, dict):
            raise ValueError("harvester state must be a mapping")
        repositories = state.get("repositories")
        if repositories is None:
            raise ValueError("harvester state is missing repositories")
        if not isinstance(repositories, dict):
            raise ValueError("harvester state repositories must be a mapping")
        for repo, repo_state in repositories.items():
            if not isinstance(repo, str) or not repo:
                raise ValueError("repository state keys must be non-empty strings")
            if not isinstance(repo_state, dict):
                raise ValueError(f"repository state must be a mapping: {repo}")
            documents = repo_state.get("documents")
            if not isinstance(documents, dict):
                raise ValueError(f"repository documents must be a mapping: {repo}")
            for path, document in documents.items():
                if not isinstance(path, str) or not isinstance(document, dict):
                    raise ValueError(f"invalid repository document state: {repo}")
        schema = state.get("schema_version", 4)
        if not isinstance(schema, int) or schema < 1 or schema > 5:
            raise ValueError(f"unsupported harvester state schema: {schema}")
        state["schema_version"] = 5
        return state

    @staticmethod
    def _snapshot_metadata(text, *, label):
        fields = {}
        patterns = {
            "commit_sha": r"\| 来源版本 \| `([0-9a-f]{40})` \|",
            "tree_sha": r"\| 来源目录 Tree \| `([0-9a-f]{40})` \|",
            "blob_sha": r"\| 来源内容 Blob \| `([0-9a-f]{40})` \|",
        }
        for field, pattern in patterns.items():
            match = re.search(pattern, text)
            if not match:
                raise ValueError(f"missing snapshot provenance {field}: {label}")
            fields[field] = match.group(1)
        return fields

    @staticmethod
    def _snapshot_source(text, *, label):
        marker = "\n</details>\n\n<details>\n<summary>"
        first = re.search(r"<details>\s*<summary>.*?</summary>\s*\n", text, flags=re.DOTALL)
        boundary = text.rfind(marker)
        match = first if first and boundary > first.end() else None
        if not match:
            raise ValueError(f"missing snapshot source body: {label}")
        return text[match.end():boundary].rstrip()

    def _profile_for(self, repo):
        matches = [
            profile
            for profile in self.profiles.get("sources", [])
            if profile.get("repo") == repo
        ]
        if len(matches) != 1:
            raise ValueError(f"snapshot source profile must be unique: {repo}")
        return matches[0]

    def _expected_output(self, repo, source_path, provenance):
        profile = self._profile_for(repo)
        namespace = repo.lower().replace("/", "_").replace("-", "_")
        filename = (
            source_path.replace("/", "__")
            + f"__{provenance['blob_sha'][:12]}__{provenance['commit_sha'][:12]}.md"
        )
        return Path("current") / profile["layer"] / namespace / filename

    def _snapshot_file_provenance(self, snapshot, *, repo, source_path):
        try:
            text = snapshot.read_text(encoding="utf-8")
        except FileNotFoundError as exc:
            raise ValueError(f"missing current snapshot: {repo}:{source_path}: {snapshot}") from exc
        except OSError as exc:
            raise ValueError(f"failed to read current snapshot: {repo}:{source_path}: {exc}") from exc
        provenance = self._snapshot_metadata(text, label=f"{repo}:{source_path}")
        source_url = f"https://github.com/{repo}/blob/{provenance['commit_sha']}/{source_path}"
        if source_url not in text:
            raise ValueError(f"snapshot provenance source mismatch: {repo}:{source_path}")
        mode = re.search(
            r"^[|] 快照模式 [|] `([^`]+)` [|]$", text, flags=re.MULTILINE
        )
        if mode:
            if mode.group(1) != "PINNED_EXTERNAL_REFERENCE":
                raise ValueError(f"unsupported snapshot mode: {repo}:{source_path}")
            recorded = re.search(
                r"^[|] 规范内容 SHA256 [|] `([0-9a-f]{64})` [|]$",
                text,
                flags=re.MULTILINE,
            )
            if not recorded:
                raise ValueError(f"missing bounded source content hash: {repo}:{source_path}")
            provenance["content_hash"] = recorded.group(1)
        else:
            source = self._snapshot_source(text, label=f"{repo}:{source_path}")
            provenance["content_hash"] = hashlib.sha256(
                self._normalized(source).encode()
            ).hexdigest()
        return provenance

    def _find_current_snapshot(self, *, repo, source_path):
        profile = self._profile_for(repo)
        namespace = repo.lower().replace("/", "_").replace("-", "_")
        directory = self.inputs / "current" / profile["layer"] / namespace
        prefix = source_path.replace("/", "__") + "__"
        candidates = []
        for snapshot in sorted(directory.glob(prefix + "*.md")):
            provenance = self._snapshot_file_provenance(
                snapshot, repo=repo, source_path=source_path
            )
            expected = (self.inputs / self._expected_output(repo, source_path, provenance)).resolve()
            if snapshot.resolve() == expected:
                candidates.append((snapshot, provenance))
        if len(candidates) != 1:
            raise ValueError(
                f"expected exactly one current snapshot: {repo}:{source_path}: {len(candidates)}"
            )
        return candidates[0]

    def _snapshot_provenance(self, document, *, repo, source_path):
        output = document.get("output")
        if not isinstance(output, str) or not output:
            raise ValueError(f"missing snapshot output: {repo}:{source_path}")
        relative = Path(output)
        if (
            relative.is_absolute()
            or not relative.parts
            or relative.parts[0].lower() != "current"
            or any(part in {"", ".", ".."} for part in relative.parts)
        ):
            raise ValueError(f"snapshot output must be canonical current path: {repo}:{source_path}")
        snapshot = (self.inputs / relative).resolve()
        inputs = self.inputs.resolve()
        current = (inputs / "current").resolve()
        if (
            snapshot == current
            or current not in snapshot.parents
            or inputs not in snapshot.parents
            or "archive" in {part.lower() for part in relative.parts}
        ):
            raise ValueError(f"snapshot output escapes current inputs: {repo}:{source_path}")
        provenance = self._snapshot_file_provenance(
            snapshot, repo=repo, source_path=source_path
        )
        expected = (self.inputs / self._expected_output(repo, source_path, provenance)).resolve()
        if snapshot != expected:
            raise ValueError(f"snapshot output is not canonical current location: {repo}:{source_path}")
        return provenance

    def _migrate_and_validate_snapshot_state(self, old_schema):
        if not isinstance(old_schema, int) or old_schema < 1 or old_schema > 5:
            raise ValueError(f"unsupported harvester state schema: {old_schema}")
        for repo, repo_state in self.state["repositories"].items():
            for source_path, document in repo_state["documents"].items():
                current = {
                    field: document.get(field)
                    for field in ("commit_sha", "tree_sha", "blob_sha")
                }
                if old_schema < 4 and not all(
                    isinstance(value, str) and value for value in current.values()
                ):
                    continue
                if old_schema < 5:
                    if not all(isinstance(value, str) and value for value in current.values()):
                        raise ValueError(
                            f"cannot migrate incomplete observed provenance: {repo}:{source_path}"
                        )
                    snapshot_path, snapshot = self._find_current_snapshot(
                        repo=repo, source_path=source_path
                    )
                    document.update(
                        {
                            "observed_commit_sha": current["commit_sha"],
                            "observed_tree_sha": current["tree_sha"],
                            "observed_blob_sha": current["blob_sha"],
                            **snapshot,
                            "sha": snapshot["blob_sha"],
                            "output": snapshot_path.relative_to(self.inputs).as_posix(),
                        }
                    )
                    continue
                snapshot = self._snapshot_provenance(
                    document,
                    repo=repo,
                    source_path=source_path,
                )
                observed = [
                    document.get(field)
                    for field in (
                        "observed_commit_sha",
                        "observed_tree_sha",
                        "observed_blob_sha",
                    )
                ]
                if not all(isinstance(value, str) and value for value in observed):
                    raise ValueError(
                        f"incomplete observed provenance: {repo}:{source_path}"
                    )
                snapshot_shas = {field: snapshot[field] for field in current}
                content_hash = document.get("content_hash")
                if (
                    current != snapshot_shas
                    or document.get("sha") != snapshot["blob_sha"]
                    or not isinstance(content_hash, str)
                    or not re.fullmatch(r"[0-9a-f]{64}", content_hash)
                    or content_hash != snapshot["content_hash"]
                ):
                    raise ValueError(
                        f"snapshot provenance or content hash state mismatch: {repo}:{source_path}"
                    )

    def _blob_text(self, repo, sha):
        blob = self._api(f"https://api.github.com/repos/{repo}/git/blobs/{sha}")
        if not isinstance(blob, dict) or blob.get("encoding") != "base64":
            raise ValueError(f"unsupported blob encoding: {repo}@{sha}")
        raw = base64.b64decode(blob["content"])
        if 0 in raw:
            raise ValueError(f"non-text source blob: {repo}@{sha}")
        try:
            return raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ValueError(f"non-text source blob: {repo}@{sha}") from exc

    @staticmethod
    def _move_to_archive(source, destination):
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists():
            if source.read_bytes() != destination.read_bytes():
                raise FileExistsError(f"archive collision: {destination}")
            source.unlink()
            return
        os.replace(source, destination)

    def _api(self, url):
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "Nexus-Document-Harvester/3"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        request = urllib.request.Request(url, headers=headers)
        for attempt in range(3):
            try:
                with urllib.request.urlopen(request, timeout=30) as response:
                    return json.loads(response.read().decode("utf-8"))
            except urllib.error.HTTPError as exc:
                if exc.code not in {429, 500, 502, 503, 504} or attempt == 2:
                    raise
            except urllib.error.URLError:
                if attempt == 2:
                    raise
            time.sleep(2 ** attempt)
        raise RuntimeError(f"unreachable retry state: {url}")
    @staticmethod
    def _selected(path, patterns, ignored):
        value = path.lower()
        if Path(value).suffix not in TEXT_SOURCE_SUFFIXES:
            return False
        if any(fnmatch.fnmatch(value, pattern.lower()) for pattern in ignored):
            return False
        return value == "readme.md" or any(fnmatch.fnmatch(value, pattern.lower()) for pattern in patterns)

    @staticmethod
    def _normalized(text):
        kept = []
        for line in text.splitlines():
            if re.search(r"(?i)(badge|shields\.io|updated[_ -]?at|last[_ -]?updated)", line):
                continue
            line = re.sub(r"\s+", " ", line).strip()
            if line:
                kept.append(line)
        return "\n".join(kept)

    @staticmethod
    def _presentation_noise_only(path, previous, current):
        """Ignore only simple standalone Shields badges in a Markdown header.

        The legacy normalized digest remains a custody/lookup field. It is not
        a semantic equality test for source code, notebooks or document bodies.
        """
        if previous == current:
            return True
        if Path(path.lower()).suffix not in {".md", ".mdx", ".markdown"}:
            return False
        badge = re.compile(r"^!\[[^\]\r\n]*\]\(https://(?:img\.)?shields\.io/[^)\s]+\)$")

        def without_header_badges(text):
            retained = []
            header = True
            for line in text.splitlines(keepends=True):
                content = line.rstrip("\r\n")
                if header and badge.fullmatch(content):
                    continue
                if header and content.strip() and not content.startswith("# "):
                    header = False
                retained.append(line)
            return "".join(retained)

        return without_header_badges(previous) == without_header_badges(current)

    def _validate_notice_custody(self, profile):
        notices = profile.get("notice_custody", {})
        if not isinstance(notices, dict):
            raise ValueError("source notice custody must be a mapping")
        if not isinstance(profile.get("reference_only", False), bool):
            raise ValueError("reference_only must be boolean")
        if not notices:
            return
        namespace = profile["repo"].lower().replace("/", "_").replace("-", "_")
        base = (self.inputs / "source-notices" / namespace).resolve()
        for name, sha in notices.items():
            if (not isinstance(name, str) or not name or "\\" in name
                    or Path(name).is_absolute() or Path(name).as_posix() != name
                    or any(part in {"", ".", ".."} for part in Path(name).parts)
                    or not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha)):
                raise ValueError(f"invalid source notice identity: {profile['repo']}")
            target = base / sha / name
            if not target.resolve().is_relative_to(base) or not target.is_file():
                raise ValueError(f"missing source notice custody: {profile['repo']}:{name}")
            raw = target.read_bytes()
            actual = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
            if actual != sha:
                raise ValueError(f"source notice custody mismatch: {profile['repo']}:{name}")

    @staticmethod
    def _verify_notice_tree(profile, items):
        notices = profile.get("notice_custody", {})
        seen = {item.get("path"): item.get("sha") for item in items
                if item.get("type") == "blob" and item.get("path") in notices}
        if seen != notices:
            raise ValueError(f"source notice identity changed; review required: {profile['repo']}")

    def validate_profiles(self):
        if not isinstance(self.profiles, dict):
            raise ValueError("source profiles must be a mapping")
        owner = self.profiles.get("owner")
        sources = self.profiles.get("sources")
        if not isinstance(owner, str) or not owner:
            raise ValueError("source profiles owner must be a non-empty string")
        if self.profiles.get("collection_status") == "AWAITING_APPROVED_SOURCES":
            if sources != [] or self.state["repositories"]:
                raise ValueError("pending source phase must have empty profiles and repository state")
            return True
        if not isinstance(sources, list) or (not sources and not self.bootstrap):
            raise ValueError("source profiles sources must be a non-empty list")
        seen = set()
        for profile in sources:
            if not isinstance(profile, dict):
                raise ValueError("source profile entries must be mappings")
            key = profile.get("repo", "")
            if not isinstance(key, str) or "/" not in key:
                raise ValueError(f"invalid source repository: {key}")
            key = key.lower()
            if profile.get("primary_owner") != owner:
                raise ValueError(f"owner mismatch: {key}")
            if owner == "zero" and not profile.get("promotion_approved"):
                raise ValueError(f"unapproved source: {key}")
            layer = profile.get("layer")
            if (
                not isinstance(layer, str)
                or not layer
                or Path(layer).is_absolute()
                or len(Path(layer).parts) != 1
                or layer in {".", ".."}
                or "/" in layer
                or "\\" in layer
            ):
                raise ValueError(f"invalid source layer: {key}")
            if not isinstance(profile.get("documents"), list):
                raise ValueError(f"invalid source documents: {key}")
            if not isinstance(profile.get("ignore_patterns", []), list):
                raise ValueError(f"invalid source ignore patterns: {key}")
            self._validate_notice_custody(profile)
            policy = profile.get("availability_policy", "fail_closed")
            if policy not in {"fail_closed", "retain_verified_on_repo_404"}:
                raise ValueError(f"unsupported availability policy: {key}")
            if key in seen:
                raise ValueError(f"duplicate source: {key}")
            seen.add(key)
        return True

    def _archive_stale(self, target, source_path, layer, namespace):
        prefix = source_path.replace("/", "__") + "__"
        archive = self.inputs / "archive" / dt.datetime.now(dt.timezone.utc).strftime("%Y/%m") / layer / namespace
        archived = []
        for stale in target.parent.glob(prefix + "*.md"):
            if stale == target:
                continue
            destination = archive / stale.name
            self._move_to_archive(stale, destination)
            archived.append(destination.relative_to(self.inputs).as_posix())
        return archived

    def _source(self, profile):
        repo = profile["repo"]
        meta = self._api(f"https://api.github.com/repos/{repo}")
        if not isinstance(meta, dict) or not isinstance(meta.get("default_branch"), str):
            raise ValueError(f"invalid repository metadata: {repo}")
        branch = urllib.parse.quote(meta["default_branch"], safe="")
        commit = self._api(f"https://api.github.com/repos/{repo}/commits/{branch}")
        try:
            commit_sha = commit["sha"]
            tree_sha = commit["commit"]["tree"]["sha"]
        except (KeyError, TypeError) as exc:
            raise ValueError(f"invalid commit metadata: {repo}") from exc
        if not all(isinstance(value, str) and value for value in (commit_sha, tree_sha)):
            raise ValueError(f"invalid commit provenance: {repo}")
        tree = self._api(
            f"https://api.github.com/repos/{repo}/git/trees/{tree_sha}?recursive=1"
        )
        if not isinstance(tree, dict) or not isinstance(tree.get("tree"), list):
            raise ValueError(f"invalid repository tree: {repo}@{tree_sha}")
        if tree.get("truncated"):
            raise ValueError(f"truncated repository tree: {repo}")
        self._verify_notice_tree(profile, tree["tree"])
        repo_state = self.state["repositories"].setdefault(repo, {"documents": {}})
        if not isinstance(repo_state, dict) or not isinstance(
            repo_state.get("documents"), dict
        ):
            raise ValueError(f"invalid repository state: {repo}")
        changed = []
        namespace = repo.lower().replace("/", "_").replace("-", "_")
        items = [
            item
            for item in tree["tree"]
            if item.get("type") == "blob"
            and isinstance(item.get("path"), str)
            and isinstance(item.get("sha"), str)
            and self._selected(
                item["path"],
                profile.get("documents", []),
                profile.get("ignore_patterns", []),
            )
        ]
        selected_paths = {item["path"] for item in items}
        for item in sorted(items, key=lambda value: value["path"]):
            path, blob_sha = item["path"], item["sha"]
            previous = repo_state["documents"].get(path, {})
            if not isinstance(previous, dict):
                raise ValueError(f"invalid document state: {repo}:{path}")
            previous_blob_sha = previous.get("blob_sha") or previous.get("sha")
            provenance_complete = all(
                isinstance(previous.get(field), str) and previous[field]
                for field in ("commit_sha", "tree_sha", "blob_sha")
            )
            if previous_blob_sha == blob_sha and provenance_complete:
                continue
            text = self._blob_text(repo, blob_sha)
            digest = hashlib.sha256(self._normalized(text).encode()).hexdigest()
            old = (
                self._blob_text(repo, previous_blob_sha)
                if previous_blob_sha and previous_blob_sha != blob_sha
                else ""
            )
            # A matching legacy normalized digest does not establish semantic
            # equivalence. Compare pinned source text before suppressing noise.
            if (previous.get("content_hash") == digest and provenance_complete
                    and self._presentation_noise_only(path, old, text)):
                continue
            entity = previous.get("entity_id") or (
                f"external_doc_{namespace}_"
                f"{re.sub(r'[^a-z0-9]+', '_', path.lower()).strip('_')}"
            )
            filename = (
                path.replace("/", "__")
                + f"__{blob_sha[:12]}__{commit_sha[:12]}.md"
            )
            target = (
                self.inputs
                / "current"
                / profile["layer"]
                / namespace
                / filename
            )
            diff = "\n".join(
                difflib.unified_diff(
                    old.splitlines(),
                    text.splitlines(),
                    fromfile="previous",
                    tofile=blob_sha,
                    n=3,
                )
            )
            provenance = {
                "source_repo": repo,
                "source_path": path,
                "source_sha": commit_sha,
                "commit_sha": commit_sha,
                "tree_sha": tree_sha,
                "blob_sha": blob_sha,
                "retrieved_at": dt.datetime.now(dt.timezone.utc).isoformat(),
                "primary_owner": profile["primary_owner"],
                "entity_id": entity,
            }
            rendered = render_snapshot(
                provenance,
                text,
                diff,
                profile["layer"],
                normalized_content_hash=digest,
                reference_only=profile.get("reference_only", False),
                notice_custody=profile.get("notice_custody", {}),
            )
            validate_owned_punctuation(rendered)
            if not self.dry:
                target.parent.mkdir(parents=True, exist_ok=True)
                self._archive_stale(target, path, profile["layer"], namespace)
                atomic_write(target, rendered)
            relative = target.relative_to(self.inputs).as_posix()
            repo_state["documents"][path] = {
                "sha": blob_sha,
                "blob_sha": blob_sha,
                "commit_sha": commit_sha,
                "tree_sha": tree_sha,
                "observed_blob_sha": blob_sha,
                "observed_commit_sha": commit_sha,
                "observed_tree_sha": tree_sha,
                "content_hash": digest,
                "entity_id": entity,
                "output": relative,
            }
            changed.append(relative)
        removed = False
        for path in sorted(set(repo_state["documents"]) - selected_paths):
            previous = repo_state["documents"][path]
            output = previous.get("output")
            if output and not self.dry:
                snapshot = self.inputs / output
                if snapshot.exists():
                    destination = (
                        self.inputs
                        / "archive"
                        / dt.datetime.now(dt.timezone.utc).strftime("%Y/%m")
                        / profile["layer"]
                        / namespace
                        / snapshot.name
                    )
                    self._move_to_archive(snapshot, destination)
            del repo_state["documents"][path]
            removed = True
        if changed or removed:
            repo_state["last_checked_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
        return changed
    def _compact_active_snapshots(self, max_inline_bytes=65536):
        if self.dry:
            return []
        changed = []
        for repo, repo_state in sorted(self.state["repositories"].items()):
            profile = self._profile_for(repo)
            namespace = repo.lower().replace("/", "_").replace("-", "_")
            for source_path, document in sorted(repo_state["documents"].items()):
                output = document.get("output")
                if not isinstance(output, str) or not output:
                    raise ValueError(f"missing snapshot output: {repo}:{source_path}")
                target = self.inputs / output
                try:
                    text = target.read_text(encoding="utf-8")
                except FileNotFoundError as exc:
                    raise ValueError(
                        f"missing current snapshot: {repo}:{source_path}: {target}"
                    ) from exc
                if "| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |" in text:
                    continue
                source = self._snapshot_source(text, label=f"{repo}:{source_path}")
                if (
                    len(source.encode("utf-8")) <= max_inline_bytes
                    and target.stat().st_size <= 196608
                ):
                    continue
                pinned = self._snapshot_file_provenance(
                    target, repo=repo, source_path=source_path
                )
                if pinned["content_hash"] != document.get("content_hash"):
                    raise ValueError(
                        f"snapshot content hash state mismatch: {repo}:{source_path}"
                    )
                retrieved = re.search(
                    r"^[|] 摄取时间 [|] `([^`]+)` [|]$", text, flags=re.MULTILINE
                )
                if not retrieved:
                    raise ValueError(f"missing snapshot retrieval time: {repo}:{source_path}")
                provenance = {
                    "source_repo": repo,
                    "source_path": source_path,
                    "source_sha": pinned["commit_sha"],
                    "commit_sha": pinned["commit_sha"],
                    "tree_sha": pinned["tree_sha"],
                    "blob_sha": pinned["blob_sha"],
                    "retrieved_at": retrieved.group(1),
                    "primary_owner": profile["primary_owner"],
                    "entity_id": document["entity_id"],
                }
                rendered = render_snapshot(
                    provenance,
                    source,
                    "",
                    profile["layer"],
                    max_inline_bytes=0,
                    normalized_content_hash=pinned["content_hash"],
                    reference_only=profile.get("reference_only", False),
                    notice_custody=profile.get("notice_custody", {}),
                )
                validate_owned_punctuation(rendered)
                destination = (
                    self.inputs
                    / "archive"
                    / dt.datetime.now(dt.timezone.utc).strftime("%Y/%m")
                    / profile["layer"]
                    / namespace
                    / target.name
                )
                self._move_to_archive(target, destination)
                atomic_write(target, rendered)
                verified = self._snapshot_file_provenance(
                    target, repo=repo, source_path=source_path
                )
                if verified["content_hash"] != document["content_hash"]:
                    raise ValueError(
                        f"bounded snapshot verification failed: {repo}:{source_path}"
                    )
                changed.append(target.relative_to(self.inputs).as_posix())
        return changed

    def validate_active_snapshots(self, max_snapshot_bytes=196608):
        documents = bounded = 0
        for repo, repo_state in sorted(self.state["repositories"].items()):
            for source_path, document in sorted(repo_state["documents"].items()):
                if Path(source_path.lower()).suffix not in TEXT_SOURCE_SUFFIXES:
                    raise ValueError(f"non-text path in active state: {repo}:{source_path}")
                output = document.get("output")
                if not isinstance(output, str) or not output:
                    raise ValueError(f"missing snapshot output: {repo}:{source_path}")
                target = self.inputs / output
                try:
                    size = target.stat().st_size
                except FileNotFoundError as exc:
                    raise ValueError(
                        f"missing current snapshot: {repo}:{source_path}: {target}"
                    ) from exc
                if size > max_snapshot_bytes:
                    raise ValueError(
                        f"unbounded current snapshot: {repo}:{source_path}:{size}"
                    )
                pinned = self._snapshot_file_provenance(
                    target, repo=repo, source_path=source_path
                )
                if pinned["content_hash"] != document.get("content_hash"):
                    raise ValueError(
                        f"snapshot content hash state mismatch: {repo}:{source_path}"
                    )
                text = target.read_text(encoding="utf-8")
                if self._profile_for(repo).get("reference_only", False):
                    if ("| 证据范围 | `REFERENCE_ONLY` |" not in text
                            or "<summary>展开完整外部原文</summary>" in text):
                        raise ValueError(f"reference-only evidence boundary mismatch: {repo}:{source_path}")
                if "| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |" in text:
                    bounded += 1
                documents += 1
        return {"documents": documents, "bounded_references": bounded}

    def _verified_cached_repository_404(self, profile, exc):
        """Only an opted-in repository metadata 404 with intact local custody may degrade."""
        repo = profile["repo"]
        fetch_repo = profile.get("fetch_repo", repo)
        url = urllib.parse.urlsplit(exc.url)
        if (
            profile.get("availability_policy", "fail_closed") != "retain_verified_on_repo_404"
            or exc.code != 404
            or url.scheme != "https"
            or url.netloc != "api.github.com"
            or url.path != f"/repos/{fetch_repo}"
            or url.query
        ):
            return False
        repo_state = self.state["repositories"].get(repo)
        if not isinstance(repo_state, dict):
            return False
        documents = repo_state.get("documents")
        if not isinstance(documents, dict) or not documents:
            return False
        if not isinstance(repo_state.get("last_checked_at"), str) or not repo_state["last_checked_at"]:
            return False
        for source_path, document in documents.items():
            if not isinstance(document, dict):
                return False
            provenance = self._snapshot_provenance(
                document, repo=repo, source_path=source_path
            )
            if any(
                document.get(field) != provenance[field]
                for field in ("commit_sha", "tree_sha", "blob_sha")
            ):
                return False
            if (
                document.get("sha") != provenance["blob_sha"]
                or document.get("content_hash") != provenance["content_hash"]
            ):
                return False
        return True

    def fetch_github_data(self):
        self.validate_profiles()
        if self.profiles.get("collection_status") == "AWAITING_APPROVED_SOURCES":
            print(json.dumps({"updated": 0, "failed": 0, "status": "AWAITING_APPROVED_SOURCES"}, sort_keys=True))
            return []
        changed, failures, degraded = [], [], []
        for profile in self.profiles.get("sources", []):
            repo = profile["repo"]
            try:
                changed.extend(self._source(profile))
                repo_state = self.state["repositories"].get(repo)
                if repo_state is not None:
                    repo_state.pop("source_health", None)
            except urllib.error.HTTPError as exc:
                endpoint = urllib.parse.urlsplit(exc.url).path
                if self._verified_cached_repository_404(profile, exc):
                    repo_state = self.state["repositories"][repo]
                    previous = repo_state.get("source_health") or {}
                    repo_state["source_health"] = {
                        "status": "SOURCE_UNAVAILABLE",
                        "reason": "UPSTREAM_REPOSITORY_HTTP_404",
                        "endpoint": endpoint,
                        "last_verified_at": repo_state["last_checked_at"],
                        "first_observed_at": previous.get("first_observed_at")
                        or dt.datetime.now(dt.timezone.utc).isoformat(),
                    }
                    degraded.append({"repo": repo, "status": "SOURCE_UNAVAILABLE",
                                     "http_status": 404, "endpoint": endpoint})
                else:
                    failures.append(f"{repo}: HTTP {exc.code} at {endpoint}")
            except (urllib.error.URLError, KeyError, ValueError) as exc:
                failures.append(f"{repo}: {exc}")
        if failures:
            raise RuntimeError("harvest failed: " + " | ".join(failures))
        if not self.dry:
            changed.extend(self._compact_active_snapshots())
            self._migrate_and_validate_snapshot_state(5)
            atomic_write(self.state_path, json.dumps(self.state, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
        status = "DEGRADED_SOURCE_UNAVAILABLE" if degraded else "PASS"
        if degraded:
            details = " | ".join(f"{item['repo']}: HTTP 404 at {item['endpoint']}" for item in degraded)
            print(f"::warning title=External source unavailable::{details}; cached source is unchanged")
            summary = os.environ.get("GITHUB_STEP_SUMMARY")
            if summary and not self.dry:
                with open(summary, "a", encoding="utf-8") as output:
                    output.write(
                        "\n### External source custody: DEGRADED (not a full source PASS)\n"
                        + "".join(f"- {item['repo']}: HTTP 404 at {item['endpoint']}; "
                                  "previous verified snapshot retained; new content NOT_OBSERVED\n"
                                  for item in degraded)
                    )
        print(json.dumps({"updated": len(changed), "failed": 0,
                          "degraded": len(degraded), "degraded_sources": degraded,
                          "status": status}, ensure_ascii=False, sort_keys=True))
        return changed
