# Research Template / 科研记录模板

> **Current bilingual reading guide / 当前双语阅读指引（2026-11-13）**  
> **中文**：科研模板服务未来可复核记录，不为历史任务补写执行成功；这是一项根目录说明校准，不代表执行新任务或更改私有生产者 SOP  
> **English**: The research template supports prospective reproducible records, not retroactive claims that historical tasks succeeded. This root-document calibration does not execute a new task or publish private producer SOPs


Status: prospective research-record template
Scope: new research records only; durable open-research method is owned by `OPEN_RESEARCH.md`

## Language policy / 语言政策

English is the canonical/default language of this template. Chinese labels and guidance are provided for accessibility. If bilingual wording diverges, the English instruction governs; repository-native contracts remain authoritative over this template.

英文为本模板的默认与规范语言；中文标签与说明用于辅助理解；若双语表述出现差异，以英文说明为准；仓库原生 contract 对本模板始终具有更高权威；

Historical records are not rewritten by this template

## Repository positioning boundary / 仓库定位边界

Canonical repository positioning:
> Agent-systems evidence and research infrastructure for evidence stability, provenance, research continuity, and bounded interpretation

Primary research domains:
agent systems; research infrastructure; provenance; reproducibility; knowledge lifecycle

Explicit non-goals / disallowed interpretations:
generic GitHub tutorial; business-process product; capability benchmark; autonomous-agent product

This repository defines its own research identity through current repository contracts, implementation, methodology, and maintained metadata

```text
External Classification != Repository Identity
Inferred Topic != Canonical Research Domain
Keyword Match != Project Purpose
Indexing Ontology != Repository Architecture
Scholarly Graph Representation != Repository Self-Definition
```

External systems such as Zenodo, DataCite, OpenAlex, OpenAIRE, search engines, citation indexes, or automated classifiers are downstream representations
They may be recorded as observations but never silently redefine this repository

Public research scope and workflow roles are described in [OPEN_RESEARCH.md](OPEN_RESEARCH.md). Existing canonical positioning and repository-native research workflows remain intact.

### External classification check

Optional: complete this check only when the study concerns repository positioning or publication metadata. For other studies, omit this section or record NOT_APPLICABLE; do not run a downstream classifier merely to fill the template.

- Channel / platform:
- Observed classification:
- Observation time:
- Compared against canonical positioning:
- Check status: RUN / NOT_RUN
- Alignment (only when RUN): ALIGNED / PARTIALLY_ALIGNED / MISCLASSIFIED / CLASSIFIER_NOISE
- Required repository change: NONE unless a verified defect exists in repository-owned positioning or metadata
- External classification alone does not justify changing repository identity
- Downstream correction candidate:

A downstream misclassification is evidence about the classifier or metadata projection, not evidence that the repository should change research identity

## Research identity / 研究身份

- Research record ID:
- Record type: Daily / Weekly-derived / Monthly-derived / Special / Experiment / Other
- Logical date or period:
- Actual execution date:
- Execution window:
- Record provenance:
- Base revision:
- Observed branch/ref snapshot:
- Research object identity:
- Evidence/source identity:
- Runtime/environment identity:
- Current-state cutoff:
- Prior related record:

Use `UNKNOWN`, `NOT_APPLICABLE`, `NOT_EXECUTED`, or `NOT_OBSERVED` instead of inference from neighboring fields

## Research question / 研究问题

State one question that can be contradicted by evidence

## Falsifiable hypothesis or judgment under test / 可证伪假设

- Proposed explanation:
- Support condition:
- Falsifier:

### Long-term display and publication fields / 长期展示与出版字段

- 中文：注明原始来源路径和修订、采集与展示时间、统计分母、raw／聚合／前端投影／归档快照类型、失败或缺失以及引用的具体 release version DOI；不以 concept DOI 代表最新源码，也不以访问量推断科研采纳
- English: Record source path/revision, observation and display times, denominator, raw/aggregate/frontend/archive class, failures or gaps and exact release version DOI if used. Do not infer current source state from a concept DOI or scientific adoption from page traffic

## Evidence or source basis / 证据基础

For each material source or input record identity, authority, time, supported proposition, limitation, and independence where relevant

Repository publication, DOI presence, index inclusion, or classifier labels do not create scientific validity by themselves

## Identity boundary / 身份边界

List identities that must not collapse in this study, such as object, source, dataset, configuration, run, Git ref, store, target, evaluator, timestamp, or version

## Controls / 控制条件

- Held constant:
- Changed:
- Baseline:
- Known confounders:

## Trial or bounded evidence procedure / 实验或有界证据过程

Describe exactly what was executed or inspected

If no execution occurred, say so explicitly

## Raw observations / 原始观测

Record direct observations only

```text
raw observation != interpretation
source existence != source truth
checker present != checker executed
checker pass != scientific truth
```

## Counterexample / 反例检查

Attempt at least one condition that would break the preferred interpretation
If not executable, record why

## Interpretation / 解释

Separate verified facts, evidence-based inference, and unknowns

## Provisional conclusion / 暂时结论

Allowed states include
- OBSERVATION
- CANDIDATE
- FINDING where repository-specific thresholds are satisfied
- NO_CONCLUSION
- UNKNOWN
- PARTIAL
- DEGRADED
- REFUTED
- INVALIDATED

Do not manufacture a positive conclusion for cadence completeness

## Research increment / 研究增量

Record only what this study actually added
- new evidence
- new counterexample
- narrower boundary
- reusable case
- corrected interpretation
- invalidated claim
- new uncertainty
- NONE

Research activity itself does not imply implementation, validation, reproduction, adoption, or impact

## Retest condition / 复验条件

State what must change, what must remain fixed, and what stronger evidence would alter the conclusion

## Repository-specific research surfaces
- evidence identity and support calculus
- temporal and current-state correctness
- execution, harness, and evaluator provenance
- capability, deployment, and semantic-outcome separation
- delegated evidence chains and world-state drift

Use `parallax/METHOD.md` and `parallax/templates/**` as the detailed operational contract

## Permanent separation rules

```text
research record != capability claim
repository self-definition != external ontology assignment
current truth != historical truth
publication != validation
usage != adoption
citation != reproduction
metadata consistency != scientific correctness
```

This template complements repository-native METHOD, METHODOLOGY, SOP, evidence contracts, and executable checks
When a repository-specific contract is stricter, the stricter repository-specific rule wins

## Reproduction and artifact handoff / 复验与产物交接

Complete when this record produces a reusable artifact or reports a rerun; otherwise use `NOT_APPLICABLE`. Keep the comparison criterion explicit before interpreting a rerun.

- Object and resolved revision:
- Archival anchor, when available: software-family concept DOI and exact version DOI recorded separately
- Input and environment references:
- Review basis: name any documentary inspection or bounded rerun; mark planned but unperformed checks `NOT_EXECUTED`. Independently of that evidence class, give the exact reviewed revision, reviewer relationship and result source when applicable. A different reviewer is not necessarily an independent replicator.
- Source and projection: Pin the reviewed Git revision and the source publication/retrieval dates; distinguish the dated Horizon/Parallax observation from a current-state portal projection. A checked projection is not an independent repeat of the observation.
- 固定审阅的 Git 修订以及来源的发布日期和实际查阅日；区分 Horizon／Parallax 的有日期观测与门户对当前状态的展示。核对展示并不等于独立复验该次观测。
- Procedure or command actually executed:
- Comparison criterion and expected observable:
- Produced artifact references and byte hashes, where applicable:
- Observed comparison result and unresolved differences:

Evidence records and lifecycle projections: identify source support, observation cutoff and the public artifact being handed off.

Link the supporting record or artifact for any reported rerun. A prepared command or matching metadata alone is not an executed reproduction. Preserve earlier observations when recording a later comparison.
