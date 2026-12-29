# Architecture and Disciplinary Lineage

This is the current navigation home for two pre-existing public interpretive documents; relocating them here does not revise their scientific or implementation claims.

- [Disciplinary Lineage of the Five-Repository Core](DISCIPLINARY_LINEAGE.md) — original five-core research ancestry; a distinct author contribution
- [Ten-Repository CS Architecture Commemoration, 2026-10-28](TEN_REPOSITORY_CS_ARCHITECTURE_COMMEMORATION_2026-10-28.md) — historical ten-repository synthesis, dated 2026-10-28

## Location and provenance

Both documents formerly lived at the repository root. Their original Git blobs are preserved byte-for-byte at the new paths. The 2026-10-28 commemoration described its location at the root and said that original documents were not moved **during that memorial delivery**. That statement remains a time-scoped historical assertion, not a claim about the later 2026-11-13 directory organization.

Earlier root-path links in dated historical records describe their original evidence location. For their original locations at the pre-migration `main` revision see:

- [Original disciplinary lineage](https://github.com/lostlight530/welcome-to-github/blob/f464c34bf2e499a796d951d8ef59649c6aaa1eb6/DISCIPLINARY_LINEAGE.md)
- [Original ten-repository synthesis](https://github.com/lostlight530/welcome-to-github/blob/f464c34bf2e499a796d951d8ef59649c6aaa1eb6/TEN_REPOSITORY_CS_ARCHITECTURE_COMMEMORATION_2026-10-28.md)

These texts are not active GPT Native task prompts, operational SOPs, implementation guarantees, or evidence of a new run.

## Current source reading bridge / 当前源码阅读桥（2026-12-30）

The historical disciplinary lineage names research traditions and intended architectural roles. At [this fixed Welcome revision](https://github.com/lostlight530/welcome-to-github/tree/39e83d703fe2a37122b587d88ab73667db82af4e), there are separately checkable implementation and test surfaces for specific mechanisms, not a general certification of the five repositories as a deployed system.

| Research role | Native evidence location | What the code and tests can establish |
| --- | --- | --- |
| Source observation and revision identity | [Harvester](../brain/harvester.py), [observation declaration](../brain/observation_contract.py), [Harvester tests](../../tests/test_harvester.py) | Harvester tests explicitly specify pinned commit/tree/blob and preservation of semantic changes despite equal legacy normalized hashes; `ObservationDeclaration` serializes declared fields and fingerprints them without I/O or runtime integration, not a deployed gate, source truth or authority |
| Memory representation and reconstruction | [Cortex](../brain/cortex.py), [Nexus](../brain/nexus.py), [runtime contracts](../../tests/test_nexus_runtime_contract.py) | `read_rebuild_ledger` validates active entities and relations before cache replacement; the repository test definitions cover invalid ledger preservation and literal keyword prefix search, not an independent memory source |
| Logical-cycle identity and acceptance boundary | [Lifecycle guard](../brain/lifecycle_guard.py), [guard tests](../../tests/test_lifecycle_guard.py) | The named test definitions cover nominal slot, same-input manifest equality, world-line conflict no-apply and a `VALIDATED_ONLY` receipt; none establishes an actual workflow write |
| Preserved older cognitive material | [Phase 01 observation archive](../../AGI/observation-history/phase-01/README.md), [archive custody tests](../../tests/test_nexus_archive_custody.py) | The archive test iterates manifest entries with `archive_path` and checks their exact Git bytes; entries marked `native_retained` are handled separately. The pending-phase fixture rejects old source state and makes no harvest call, not a guarantee for every later configuration or historical capability |

The source references and test definitions describe bounded implementation predicates. This review reads tests and source; it does not claim the named tests were re-executed against this candidate. They do not by themselves establish a fresh production run or independent cross-repository acceptance.

历史学科谱系描述研究来源与架构意图，不能据此宣称各仓已运行在同一部署环境；当前实现以源码和实际结果为准，原始纪念文本与归档证据保留原时点

- 输入身份以固定 Git 对象和来源状态为依据，规范化摘要相同不自动证明源内容相同
- JSONL 账本、可重建 SQLite 索引、历史归档三者职责不同，不以索引重建时间替代原始知识产生时间
- 调度时隙、真实执行时间、验证结果、状态应用与交付结果需要独立核验，不以绿色回执推断已发生写入
- 归档保真属于证据保管问题，不等于历史算法已复现或系统能力获得外部认证

This bridge leaves the original lineage and commemoration texts unchanged; the live repository, dated interpretive documents, and archived material retain distinct authority.
