import datetime
import sys
import traceback
import os
import argparse
import shutil
import json
from pathlib import Path

# Lazy Imports
try:
    from cortex import Cortex
    from harvester import Harvester
    from evolution import Evolver
    from scholar import Scholar
    from reason import ReasoningEngine # <--- The Frontal Lobe
    from factory import KnowledgeFactory
except ImportError:
    pass

def _brain_root(module_file):
    return Path(module_file).resolve().parent


BRAIN_ROOT = _brain_root(__file__)
DB_PATH = BRAIN_ROOT / "cortex.db"

def cleanup_brain_sqlite_index(db_path: Path) -> list[str]:
    """Remove only the closed, rebuildable NEXUS SQLite index and its sidecars.

    Never traverse inputs/, knowledge/, memories/, or independent research trees.
    Fail before deleting anything when a target is a symlink or non-file.
    """
    db_path = Path(db_path)
    if db_path.name != "cortex.db":
        raise ValueError("refusing cleanup of a non-NEXUS database")
    targets = [db_path.with_name(db_path.name + suffix)
               for suffix in ("", "-journal", "-wal", "-shm")]
    for target in targets:
        if target.is_symlink() or (target.exists() and not target.is_file()):
            raise ValueError(f"unsafe NEXUS cache target: {target}")
    removed = []
    for target in targets:
        if target.is_file():
            target.unlink()
            removed.append(target.name)
    return removed

def _ledger_rows(directory: Path):
    """Read active JSONL rows and retain their source location for failures."""
    from document_hygiene import _active_jsonl_files

    for path in _active_jsonl_files(directory):
        with path.open("rb") as source:
            for number, raw in enumerate(source, 1):
                if not raw.strip():
                    continue
                try:
                    item = json.loads(raw.decode("utf-8"))
                except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                    raise ValueError(f"{path}:{number}: invalid JSONL: {exc}") from exc
                if not isinstance(item, dict):
                    raise ValueError(f"{path}:{number}: expected a JSON object")
                yield path, number, item


def _required_strings(path: Path, number: int, item: dict, fields: tuple[str, ...]):
    for field in fields:
        value = item.get(field)
        if not isinstance(value, str) or (field != "desc" and not value.strip()):
            raise ValueError(f"{path}:{number}: invalid or missing {field}")
    return tuple(item[field] for field in fields)


def read_rebuild_ledger(brain_root: Path):
    """Validate the complete active input before replacing the derived SQLite index."""
    knowledge = brain_root / "knowledge"
    entities = []
    entity_ids = set()
    for path, number, item in _ledger_rows(knowledge / "entities"):
        entity = _required_strings(path, number, item, ("id", "type", "name", "desc"))
        if entity[0] in entity_ids:
            raise ValueError(f"{path}:{number}: duplicate entity id {entity[0]!r}")
        entity_ids.add(entity[0])
        entities.append(entity)

    relations = []
    relation_keys = set()
    for path, number, item in _ledger_rows(knowledge / "relations"):
        normalized = {
            "src": item.get("src"),
            "relation": item.get("relation") or item.get("rel"),
            "dst": item.get("dst"),
            "desc": item.get("desc", item.get("context", "")),
        }
        relation = _required_strings(path, number, normalized, ("src", "relation", "dst", "desc"))
        key = relation[:3]
        if key in relation_keys:
            raise ValueError(f"{path}:{number}: duplicate relation {key!r}")
        if relation[0] not in entity_ids or relation[2] not in entity_ids:
            raise ValueError(f"{path}:{number}: dangling relation endpoint in {key!r}")
        relation_keys.add(key)
        relations.append(relation)
    return entities, relations


def main() -> None:
    cortex = None
    factory = None
    try:
        parser = argparse.ArgumentParser(description="NEXUS CORTEX: The Sovereign Intelligence")
        subparsers = parser.add_subparsers(dest='command', help='Available commands')

        # --- Life Cycle ---
        subparsers.add_parser('evolve', help='Run Daily Cycle (Harvest -> Dream -> Plan)')
        subparsers.add_parser('harvest', help='Run Sensory Harvester (External)')
        subparsers.add_parser('project', help='Project current external evidence into the graph')
        subparsers.add_parser('ingest', help='Deep Scan Codebase (Internal)') # <--- Omniscience
        subparsers.add_parser('ponder', help='Run Deep Inference (Cognition)') # <--- Reasoning
        subparsers.add_parser('rebuild', help='Rebuild DB from Text (Restoration)')
        subparsers.add_parser('clean', help='Cleanup environment')

        # --- Data Entry ---
        add_parser = subparsers.add_parser('add', help='Add a new knowledge entity')
        add_parser.add_argument('category', type=str, help='Category (e.g., concepts, tech_stack)')
        add_parser.add_argument('id', type=str, help='Unique ID (e.g., semantic_kernel)')
        add_parser.add_argument('type', type=str, help='Entity Type')
        add_parser.add_argument('name', type=str, help='Human readable name')
        add_parser.add_argument('desc', type=str, help='Short description')

        connect_parser = subparsers.add_parser('connect', help='Connect two entities')
        connect_parser.add_argument('src', type=str)
        connect_parser.add_argument('rel', type=str)
        connect_parser.add_argument('dst', type=str)
        connect_parser.add_argument('--desc', type=str, default="", help='Context for the relation')

        # --- Retrieval ---
        search_parser = subparsers.add_parser('search', help='Search Knowledge Graph')
        search_parser.add_argument('query', type=str, help='Keyword to search')

        subparsers.add_parser('status', help='View Brain Entropy & Stats')

        args = parser.parse_args()

        if not args.command:
            parser.print_help()
            sys.exit(1)

        if args.command == 'rebuild':
            rebuild_entities, rebuild_relations = read_rebuild_ledger(BRAIN_ROOT)

        cortex = Cortex(DB_PATH)

        if args.command == 'evolve':
            from evolution import Evolver
            evolver = Evolver(BRAIN_ROOT)
            evolver.run_daily_cycle()

        elif args.command == 'harvest':
            from harvester import Harvester
            h = Harvester(BRAIN_ROOT)
            h.fetch_github_data()

        elif args.command == 'project':
            from document_hygiene import project_current_snapshots
            print(project_current_snapshots(BRAIN_ROOT / "inputs", BRAIN_ROOT / "knowledge"))

        elif args.command == 'ingest':
            from scholar import Scholar
            s = Scholar(BRAIN_ROOT)
            s.ingest_repository(BRAIN_ROOT.parent.parent)

        elif args.command == 'ponder':
            from reason import ReasoningEngine
            r = ReasoningEngine(BRAIN_ROOT)
            insights = r.ponder()
            print("\\n[NEXUS] 🧠 Deep Inference Results:")
            for insight in insights:
                print(f"  - {insight}")

        elif args.command == 'rebuild':
            cortex.conn.close()
            cortex = None
            cleanup_brain_sqlite_index(DB_PATH)
            cortex = Cortex(DB_PATH)

            print("Rebuilding entities... / 正在重建实体...")
            for entity in rebuild_entities:
                cortex.add_entity(*entity, save_to_disk=False)

            print("Rebuilding relations... / 正在重建关系...")
            for relation in rebuild_relations:
                cortex.connect_entities(*relation, save_to_disk=False)

            print("Database rebuilt from schemas and JSONL fragments. / 数据库已从 Schema 和 JSONL 碎片重建。")

        elif args.command == 'clean':
            cortex.conn.close()
            cortex = None
            # Closed SQLite index only; source state and evidence are immutable here.
            removed = cleanup_brain_sqlite_index(DB_PATH)
            print(f"NEXUS SQLite cache files removed: {removed}. / 已清理可重建 SQLite 临时文件。")

        elif args.command == 'add':
            factory = KnowledgeFactory(str(BRAIN_ROOT))
            data = {"id": args.id, "type": args.type, "name": args.name, "desc": args.desc, "updated_at": datetime.datetime.now().isoformat(), "tags": []}
            factory.add_entity(args.category, data)

        elif args.command == 'connect':
            factory = KnowledgeFactory(str(BRAIN_ROOT))
            data = {"src": args.src, "rel": args.rel, "dst": args.dst, "context": args.desc, "created_at": datetime.datetime.now().isoformat()}
            factory.add_relation(data)

        elif args.command == 'search':
            results = cortex.search(args.query)
            for res in results:
                print(f"[{res['distance']}] {res['name']} ({res['id']}): {res['desc'][:50]}...")

        elif args.command == 'status':
            stats = cortex.get_stats()
            print("🧠 NEXUS CORTEX STATUS / 状态报告")
            print(f"Entities : {stats['entities']}")
            print(f"Relations: {stats['relations']}")
            print(f"Density  : {stats['density']:.4f}")

    except Exception as e:
        traceback.print_exc()
        print(f"[Nexus Error | Nexus 错误] Execution failed / 执行失败: {e}")
        sys.exit(1)
    finally:
        if cortex is not None:
            cortex.conn.close()
        if factory is not None:
            factory.cortex.conn.close()

if __name__ == "__main__":
    main()
