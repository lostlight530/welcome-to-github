# Release and Archival Policy

> **Current bilingual reading guide / 当前双语阅读指引（2026-11-13）**  
> **中文**：Git 当前分支、冻结归档和 DOI 不能混用作现时能力认证
>
> **English**: Current Git state, frozen archives and DOI identifiers cannot substitute for runtime capability validation


This repository treats `main` as the current repository state and release tags as immutable point-in-time snapshots.

## Policy

- Create a release or tag only from a reviewed and merged `main` revision.
- A release records a historical snapshot; it does not override later repository state, governance, contracts, or evidence.
- Release identifiers may be repository-specific. Do not invent a semantic version where the repository has not established one.
- Add `version`, `date-released`, DOI, SWHID, or other archival identifiers to citation metadata only after those identifiers actually exist.
- Do not rewrite historical tags or releases to reflect later corrections; publish a new release or correction record instead.
- Archive externally only after the release snapshot and its metadata have been validated.

For current repository truth, follow the repository's native implementation, evidence, governance, and recovery surfaces rather than citation or archival metadata.

## Initial archived software publication — 2026-09-16

The repository has a public Zenodo software publication dated **2026-09-16**.

- Software-family concept DOI: `10.5281/zenodo.22790907`
- Concept DOI resolver: `https://doi.org/10.5281/zenodo.22790907`
- Code repository: `https://github.com/lostlight530/welcome-to-github`

The concept DOI identifies this software family; the specific initial archive uses the version DOI listed in the lineage below. Neither is a moving identifier for every later `main` revision. Later repository changes must not be represented as part of the archived publication unless a new archival release explicitly includes them.

A future archived release should preserve this record as point-in-time publication history and use its own confirmed release metadata. DOI presence, citation metadata, or archival availability does not by itself establish runtime execution, scientific validity, or reproduction.

## Verified archived version lineage (2026-10-10)

The September 16 publication described above is the **initial archival snapshot**; it is not the only release now registered under this software concept. The citation/CodeMeta DOI `10.5281/zenodo.22790907` is the **concept DOI**, not the DOI for the latest specific release.

| Archived release | Published/release date | Immutable version DOI |
| --- | --- | --- |
| `v2026.09-open-research-baseline` | 2026-09-16 | [`10.5281/zenodo.22790908`](https://doi.org/10.5281/zenodo.22790908) |
| `v2026.09-natural-month-close` | 2026-09-30 | [`10.5281/zenodo.23068145`](https://doi.org/10.5281/zenodo.23068145) |
| `v2026.10-open-research-production-framework` | 2026-10-04 | [`10.5281/zenodo.23137203`](https://doi.org/10.5281/zenodo.23137203) |

The October GitHub release [`v2026.10-open-research-production-framework`](https://github.com/lostlight530/welcome-to-github/releases/tag/v2026.10-open-research-production-framework) reports `published_at=2026-10-04T13:00:12Z`. These identifiers are confirmed public release/DOI records, **not a claim that present `main` was frozen in that snapshot**. The existing `CITATION.cff` September 16 date remains a recorded archival baseline; do not silently rewrite it into a present-day retrieval or publication date. This documentation note creates **no new software release, DOI, prospective observation, or evidence of external research adoption**. The [independent identity audit](https://github.com/lostlight530/research-software-identity-audit) observes ten fixed software objects and remains an external control repository, not an eleventh research sample.

## Archived checkpoint — 2026-10-14

The fourth archived version is [v2026.10-fourteen-day-evidence-checkpoint](https://github.com/lostlight530/welcome-to-github/releases/tag/v2026.10-fourteen-day-evidence-checkpoint).

- Version DOI: [10.5281/zenodo.23365504](https://doi.org/10.5281/zenodo.23365504)
- GitHub `published_at`: `2026-10-14T11:14:44Z`
- Tagged source commit: [`d1e732f81a03497af1c5afe43c1a00a77e87a828`](https://github.com/lostlight530/welcome-to-github/tree/d1e732f81a03497af1c5afe43c1a00a77e87a828)
- Software-family concept DOI: [10.5281/zenodo.22790907](https://doi.org/10.5281/zenodo.22790907)

Use the version DOI for this exact checkpoint and the concept DOI for the software family. `CITATION.cff` and CodeMeta retain the family identifier and recorded September 16 baseline date. Later changes to `main` belong to subsequent repository state; the checkpoint tag remains unchanged.

### Publication identity versus longitudinal display / 出版身份与长期展示数据

**中文**：本仓公开门户、Yearbook、Horizon／Parallax 的阶段记录以及十仓软件出版物分别有自己的来源和时间窗；阶段展示引用的是来源文件、Git 修订、观察截止时间、原始与派生口径、未执行或失败状态，不因出现新 release 就重新解释历史事实；Git tag 和 Zenodo version DOI 固定所归档的版本字节，concept DOI 仅表示软件家族，当前 `main` 不随之冻结

**English**: The portal, Yearbook, Horizon/Parallax stages and ten-repository software releases have distinct provenance and cutoffs. A stage display cites source path, Git revision, observation time, raw/derived denominator, and unexecuted or failed state; later releases do not rewrite historical observations. Tags and Zenodo version DOIs identify fixed archived objects; concept DOI identifies the family, while `main` continues evolving

## Open-science reuse and research records

- Cite the software family through [CITATION.cff](CITATION.cff) or [CodeMeta](codemeta.json); cite the version DOI above when a result depends on this checkpoint.
- Use the linked tagged source commit for code inspection and retrieval, and record the revision, environment, procedure and observed result when performing a rerun.
- Follow [OPEN_RESEARCH.md](OPEN_RESEARCH.md) and the repository-native research contracts; use [RESEARCH_TEMPLATE.md](RESEARCH_TEMPLATE.md) for a new bounded research record where a more specific native template does not apply.
- Reuse repository-owned material under [LICENSE](LICENSE), preserve [authorship attribution](AUTHORS), and submit changes through [CONTRIBUTING.md](CONTRIBUTING.md).
- Keep later findings and corrections in new dated records so the archived checkpoint remains recoverable.


## Archived checkpoint — 2026-11-10

The November 10 archived repository snapshot is `v2026.11-ten-day-evidence-checkpoint`. See [current GitHub Releases](https://github.com/lostlight530/welcome-to-github/releases) for newer tags; the GitHub release list does not by itself verify a Zenodo archive or version DOI.

- GitHub Release: [v2026.11-ten-day-evidence-checkpoint](https://github.com/lostlight530/welcome-to-github/releases/tag/v2026.11-ten-day-evidence-checkpoint)
- GitHub release published: `2026-11-10T14:40:19Z`
- Tagged source commit: [`197a236b684bf6c1afc39df2d55c3c8976c5bfab`](https://github.com/lostlight530/welcome-to-github/commit/197a236b684bf6c1afc39df2d55c3c8976c5bfab)
- Zenodo exact-version record: [10.5281/zenodo.24112453](https://doi.org/10.5281/zenodo.24112453)
- Software-family concept DOI: [10.5281/zenodo.22790907](https://doi.org/10.5281/zenodo.22790907)

The Zenodo version record identifies the exact GitHub tag as its source reference. This is an immutable 2026-11-10 snapshot; subsequent changes on `main` are not part of this archive. The concept DOI remains the software-family identifier and is intentionally distinct from the version DOI.

## Additional verified archived checkpoints — 2026-12-31 metadata readback

The [DataCite family record](https://api.datacite.org/dois/10.5281/zenodo.22790907) lists ten `HasVersion` relationships as of this metadata readback. The five exact version DOIs already recorded above remain unchanged; these are the other five. Each additional DataCite version record reports `IsVersionOf` the concept DOI and an `IsSupplementTo` URL for the matching GitHub tag. The GitHub release date/time and direct tag commit were independently retrieved, and the DOI's issued date is listed separately from GitHub publication time.

| GitHub release / tag | DataCite issued date | GitHub `published_at` (UTC) | Tagged source commit | Version DOI |
| --- | --- | --- | --- | --- |
| [`v2026.10-30-evidence-snapshot`](https://github.com/lostlight530/welcome-to-github/releases/tag/v2026.10-30-evidence-snapshot) | 2026-10-30 | `2026-10-30T15:44:08Z` | [`28cfc63d48efea1422e2ec6ab2a973b3df46db9f`](https://github.com/lostlight530/welcome-to-github/commit/28cfc63d48efea1422e2ec6ab2a973b3df46db9f) | [`10.5281/zenodo.23811380`](https://doi.org/10.5281/zenodo.23811380) |
| [`v2026.11-twenty-day-evidence-checkpoint`](https://github.com/lostlight530/welcome-to-github/releases/tag/v2026.11-twenty-day-evidence-checkpoint) | 2026-11-20 | `2026-11-20T04:55:43Z` | [`e7de8e59c3bca4a80ec23e3826de50e444d1ea8c`](https://github.com/lostlight530/welcome-to-github/commit/e7de8e59c3bca4a80ec23e3826de50e444d1ea8c) | [`10.5281/zenodo.24387218`](https://doi.org/10.5281/zenodo.24387218) |
| [`v2026.11-30-evidence-checkpoint`](https://github.com/lostlight530/welcome-to-github/releases/tag/v2026.11-30-evidence-checkpoint) | 2026-11-30 | `2026-11-30T12:15:56Z` | [`3850c173773e297ec4c7f4353486b88b076cc395`](https://github.com/lostlight530/welcome-to-github/commit/3850c173773e297ec4c7f4353486b88b076cc395) | [`10.5281/zenodo.24683532`](https://doi.org/10.5281/zenodo.24683532) |
| [`v2026.12-10-d10-as-of-evidence-checkpoint`](https://github.com/lostlight530/welcome-to-github/releases/tag/v2026.12-10-d10-as-of-evidence-checkpoint) | 2026-12-10 | `2026-12-10T07:51:30Z` | [`6e4632c552d723acf612beb883de2347022caf89`](https://github.com/lostlight530/welcome-to-github/commit/6e4632c552d723acf612beb883de2347022caf89) | [`10.5281/zenodo.25039128`](https://doi.org/10.5281/zenodo.25039128) |
| [`v2026.12-20-d20-as-of-evidence-checkpoint`](https://github.com/lostlight530/welcome-to-github/releases/tag/v2026.12-20-d20-as-of-evidence-checkpoint) | 2026-12-20 | `2026-12-20T06:06:29Z` | [`b8b67fcb58b37d77750473489ce098e710f1e4bd`](https://github.com/lostlight530/welcome-to-github/commit/b8b67fcb58b37d77750473489ce098e710f1e4bd) | [`10.5281/zenodo.25440816`](https://doi.org/10.5281/zenodo.25440816) |

This is a metadata/reference reconciliation of existing records, not a new publication, archive-byte checksum verification, runtime replay, natural-month or annual close. The last listed release is the December 20 as-of evidence checkpoint. `CITATION.cff` and CodeMeta continue to identify the family DOI and the original September 16 baseline date. Refer to the version DOI and its tagged source commit for the corresponding archived snapshot.

## Current archival pointer — 2027-01-01 metadata readback

The ten-version table above retains its earlier observation boundary. The later eleventh archival release is now linked below; the [exact DataCite version record](https://api.datacite.org/dois/10.5281/zenodo.25826812) returns HTTP 200, Issued 2026-12-31, findable Software, `IsVersionOf` concept DOI `10.5281/zenodo.22790907` and `IsSupplementTo` the matching GitHub tag source URL. GitHub release publication time and direct tag commit were separately read.

| GitHub release / tag | DataCite issued date | GitHub `published_at` (UTC) | Tagged source commit | Version DOI |
| --- | --- | --- | --- | --- |
| [`v2026.12-31-evidence-snapshot`](https://github.com/lostlight530/welcome-to-github/releases/tag/v2026.12-31-evidence-snapshot) | 2026-12-31 | `2026-12-31T08:10:55Z` | [`751fb88fd418fd4b0d86c43ecc8a031090dee71d`](https://github.com/lostlight530/welcome-to-github/commit/751fb88fd418fd4b0d86c43ecc8a031090dee71d) | [`10.5281/zenodo.25826812`](https://doi.org/10.5281/zenodo.25826812) |

This forward metadata pointer does not revise the prior ten-version cutoff, verify archive bytes, create another release or change the family DOI or original CFF/CodeMeta publication date.
