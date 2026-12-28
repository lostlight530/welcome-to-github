import os
import ast
import re
import datetime
import json
import fnmatch
from pathlib import Path

# Try to connect to the Mind
try:
    from cortex import Cortex
except ImportError:
    pass

class Scholar:
    PROTECTED_ROOTS = ("horizon-cortex", "parallax", "agi/workflows", "agi/observation-history")
    SUPPORTED_SUFFIXES = {
        ".py", ".js", ".jsx", ".ts", ".tsx",
        ".cpp", ".cc", ".h", ".hpp", ".c",
        ".json", ".yaml", ".yml",
    }

    @classmethod
    def _is_supported_path(cls, path):
        normalized = Path(path).as_posix().strip("./").lower()
        protected = any(
            normalized == root or normalized.startswith(root + "/")
            for root in cls.PROTECTED_ROOTS
        )
        return not protected and Path(normalized).suffix in cls.SUPPORTED_SUFFIXES

    def __init__(self, brain_path):
        self.brain_path = Path(brain_path)
        self.memories_path = self.brain_path / "memories"
        self.db_path = self.brain_path / "cortex.db"
        self.config_path = self.brain_path / "brain_config.json"

        # Connect to Cortex (The Mind)
        self.cortex = Cortex(self.db_path) if self.db_path.parent.exists() else None

        # Load Config (For future personalization)
        self.config = self._load_config()

        # Ignored patterns (Noise Filter)
        self.ignore_dirs = {
            '.git', '__pycache__', 'node_modules', 'dist', 'build', '.github',
            'docs/brain/knowledge', 'docs/brain/inputs', 'docs/brain/memories', '.raw_cache',
            'AGI/observation-history', 'docs/archaeology', 'docs/brain/inputs/archive', 'horizon-cortex', 'parallax'
        }
        self.ignore_files = {
            '.DS_Store', 'cortex.db', 'cortex.db-journal', '.gitignore',
            '*.md', '*.js', '*.css', '*.html', 'package.json', 'package-lock.json',
            'tailwind.config.js', 'postcss.config.js', '__init__.py', '.gitkeep'
        }

    def _load_config(self):
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r') as f: return json.load(f)
            except: pass
        return {}

    def ingest_repository(self, root_path):
        """[Omniscience Protocol] Deep scan of the codebase."""
        print(f"🧠 Scholar starting deep scan of: {root_path} / 学者开始深度扫描: {root_path}")
        root = Path(root_path)
        count = 0

        for dirpath, dirnames, filenames in os.walk(root):
            # Phase IV: Directory pruning. We check if the dirpath + d ends with our ignored full paths,
            # or if the dirname exactly matches base ignore patterns.
            valid_dirs = []
            for d in dirnames:
                full_d_path = (Path(dirpath) / d).as_posix()
                should_ignore = False
                for ig in self.ignore_dirs:
                    if d == ig or full_d_path.endswith(ig):
                        should_ignore = True
                        break
                if not should_ignore:
                    valid_dirs.append(d)
            dirnames[:] = valid_dirs

            # Ouroboros Prevention
            if '.raw_cache' in dirnames: dirnames.remove('.raw_cache')

            for file in filenames:
                if any(fnmatch.fnmatch(file, pat) for pat in self.ignore_files) or file.endswith(('.pyc', '.db', '.md', '.jsonl')): continue

                filepath = Path(dirpath) / file
                if not self._is_supported_path(filepath.relative_to(root)):
                    continue
                try:
                    self._digest_file(root, filepath)
                    count += 1
                except Exception as e:
                    print(f"   ⚠️ Failed to digest {file}: {e} / 无法提取文件: {file}")

        print(f"✅ Ingestion Complete. {count} files mapped into Cortex. / 提取完成。共映射 {count} 个文件至皮质层。")

    def _file_id(self, rel_path):
        """Build a platform-independent entity ID from a repository path."""
        normalized = rel_path.as_posix()
        return self._strip_version(
            "file_" + normalized.replace("/", "_").replace(".", "_")
        )

    def _digest_file(self, root, filepath):
        rel_path = filepath.relative_to(root)
        file_id = self._file_id(rel_path)

        # 1. Register File Node
        if self.cortex:
            self.cortex.add_entity(
                id=file_id,
                type_slug="code_file",
                name=filepath.name,
                desc=f"Source file at: {rel_path.as_posix()}",
                save_to_disk=True
            )

        # 2. Deep Content Analysis (Polyglot Regex + AST)
        if filepath.suffix == '.py':
            self._analyze_python_ast(filepath, file_id)
        elif filepath.suffix in ['.js', '.jsx', '.ts', '.tsx', '.cpp', '.cc', '.h', '.hpp', '.c']:
            self._analyze_polyglot_structure(filepath, file_id)
        elif filepath.suffix == '.md':
            self._analyze_markdown_structure(filepath, file_id)
        elif filepath.suffix in ['.json', '.yaml', '.yml']:
            self._analyze_config_structure(filepath, file_id)

    def _strip_version(self, name: str) -> str:
        """Phase V: Strip version numbers to ensure pure entity IDs."""
        # e.g., _v1.0.0, -v5.5.0, _v0.19
        return re.sub(r'(?:^|[_-])v[0-9]+(?:[._][0-9]+)*(?:[a-z0-9-]*)$', '', name, flags=re.IGNORECASE)

    def _analyze_config_structure(self, filepath, file_id):
        """Phase IV: Universal Digestion. Extracts deterministic properties from JSON/YAML configurations."""
        if not self.cortex: return
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            data = None
            if filepath.suffix == '.json':
                data = json.loads(content)
            elif filepath.suffix in ['.yaml', '.yml']:
                # Zero-dependency Stack-based YAML parser for multi-level dicts/lists
                data = {}
                stack = [(-1, data, None)] # (indent, current_obj, current_key)

                for line in content.splitlines():
                    if not line.strip() or line.strip().startswith('#'):
                        continue

                    indent = len(line) - len(line.lstrip())
                    clean_line = line.strip()

                    # Pop stack until we find parent
                    while stack and stack[-1][0] >= indent:
                        stack.pop()

                    parent_obj = stack[-1][1] if stack else data

                    # Handle list item
                    if clean_line.startswith('- '):
                        val = clean_line[2:].strip()
                        if isinstance(parent_obj, list):
                            parent_obj.append(val)
                        else:
                            # Edge case: key followed by list
                            key = stack[-1][2]
                            if key and stack[-2][1].get(key) is None:
                                stack[-2][1][key] = [val]
                                stack.pop()
                                stack.append((indent, stack[-1][1][key], None))
                    # Handle key-value or key-dict
                    elif ':' in clean_line:
                        key, val = [part.strip() for part in clean_line.split(':', 1)]
                        # Clean quotes
                        if val and val[0] in ('"', "'") and val[-1] == val[0]:
                            val = val[1:-1]

                        if not val:
                            new_dict = {}
                            if isinstance(parent_obj, dict):
                                parent_obj[key] = new_dict
                            stack.append((indent, new_dict, key))
                        else:
                            if isinstance(parent_obj, dict):
                                parent_obj[key] = val

            def _extract_props(obj, parent_key=""):
                if isinstance(obj, dict):
                    for k, v in obj.items():
                        new_key = f"{parent_key}.{k}" if parent_key else k
                        _extract_props(v, new_key)
                elif isinstance(obj, list):
                    for idx, v in enumerate(obj):
                        new_key = f"{parent_key}[{idx}]"
                        _extract_props(v, new_key)
                elif isinstance(obj, (str, int, float, bool)):
                    # Phase V: Flattening and namespacing config properties correctly
                    # Removing the duplicate prop creation, it should be namespaced with file_id.
                    prop_id = self._strip_version(f"{file_id}_prop_" + parent_key.replace(".", "_").replace("[", "_").replace("]", ""))
                    desc = str(obj)[:100]
                    self.cortex.add_entity(prop_id, "config_property", parent_key, desc, save_to_disk=True)
                    self.cortex.connect_entities(file_id, "defines", prop_id, save_to_disk=True)

            if isinstance(data, dict):
                _extract_props(data)
        except Exception as e:
            print(f"      [Config Error | 配置错误] {filepath.name}: {e}")

    def _analyze_polyglot_structure(self, filepath, file_id):
        """Phase V: Brutalist C++/TS/JS parser via Regex State Machine."""
        if not self.cortex: return
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            entities = self._analyze_javascript_regex_ast(content, file_id)
            for ent in entities:
                self.cortex.add_entity(ent["id"], ent["type"], ent["name"], f"Component in {filepath.name}", save_to_disk=True)
                self.cortex.connect_entities(ent["parent"], "defines", ent["id"], save_to_disk=True)

        except Exception as e:
            print(f"      [Polyglot File Error | 多语种解析错误] {filepath.name}: {e}")

    def _analyze_javascript_regex_ast(self, content: str, file_id: str) -> list[dict[str, str]]:
        """Phase V: Deterministic Polyglot Regex State Machine for JS/TS/C++."""
        extracted_entities: list[dict[str, str]] = []
        try:
            from typing import List, Dict
            # Brutalist structural regex targeting multi-language keywords
            pattern = re.compile(r'(?i)\b(class|interface|struct|function|const|let)\s+([A-Za-z0-9_]+)')
            for match in pattern.finditer(content):
                e_type, e_name = match.groups()

                # Strip version
                e_name = self._strip_version(e_name)

                # Namespace generation to prevent global ID collisions
                true_id = self._strip_version(f"{file_id}__polyglot_{e_type.lower()}_{e_name}")
                extracted_entities.append({
                    "id": true_id,
                    "type": "code_component",
                    "name": e_name,
                    "parent": file_id
                })
            return extracted_entities
        except Exception as e:
            print(f"[Scholar Error | 学者错误] Regex AST parsing halted: {str(e)} / 正则 AST 解析中断: {str(e)}")
            return []

    def _analyze_python_ast(self, filepath, file_id):
        """Use Python's native AST to understand code structure."""
        if not self.cortex: return
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            tree = ast.parse(content)

            local_classes = {
                self._strip_version(node.name)
                for node in ast.walk(tree)
                if isinstance(node, ast.ClassDef)
            }
            for node in ast.walk(tree):
                # Classes
                if isinstance(node, ast.ClassDef):
                    class_name = self._strip_version(node.name)
                    class_id = self._strip_version(f"{file_id}__class_{class_name}")
                    desc = ast.get_docstring(node) or "Python Class"
                    self.cortex.add_entity(class_id, "code_class", class_name, desc[:100], save_to_disk=True)
                    self.cortex.connect_entities(file_id, "defines", class_id, save_to_disk=True)
                    # Inheritance
                    for base in node.bases:
                        if (
                            isinstance(base, ast.Name)
                            and self._strip_version(base.id) in local_classes
                        ):
                            base_name = self._strip_version(base.id)
                            target = self._strip_version(
                                f"{file_id}__class_{base_name}"
                            )
                            self.cortex.connect_entities(class_id, "inherits_from", target, save_to_disk=True)

                # Functions
                elif isinstance(node, ast.FunctionDef):
                    func_name = self._strip_version(node.name)
                    func_id = self._strip_version(f"{file_id}__func_{func_name}")
                    desc = ast.get_docstring(node) or "Python Function"
                    self.cortex.add_entity(func_id, "code_function", func_name, desc[:100], save_to_disk=True)
                    self.cortex.connect_entities(file_id, "defines", func_id, save_to_disk=True)
        except Exception:
            pass

    def _analyze_markdown_structure(self, filepath, file_id):
        """Extract headers as knowledge nodes."""
        if not self.cortex: return
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                for line in f:
                    match = re.match(r'^(#{1,3})\s+(.*)', line)
                    if match:
                        title = match.group(2).strip()
                        safe_title = "".join([c for c in title if c.isalnum() or c == ' ']).strip().replace(' ', '_').lower()
                        safe_title = self._strip_version(safe_title)
                        if safe_title:
                            concept_id = self._strip_version(f"{file_id}__concept_{safe_title}")
                            self.cortex.add_entity(concept_id, "concept", title, f"Section in {filepath.name}", save_to_disk=True)
                            self.cortex.connect_entities(file_id, "documents", concept_id, save_to_disk=True)
        except Exception:
            pass

    def learn(self, input_file):
        """Legacy single file learning (kept for compatibility)"""
        input_path = Path(input_file)
        if not input_path.exists(): return None
        project_root = self.brain_path.parent.parent
        try:
            self._digest_file(project_root, input_path)
            return f"Ingested {input_path.name} into Graph."
        except Exception as e:
            return f"Error: {e}"
