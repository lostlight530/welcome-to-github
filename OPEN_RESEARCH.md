# Open Research / 开放科研

> **Current bilingual reading guide / 当前双语阅读指引（2026-11-13）**  
> **中文**：研究判断必须附来源、日期和验证边界，公开门户显示不等于后端执行；这是一项根目录说明校准，不代表执行新任务或更改私有生产者 SOP  
> **English**: Research conclusions need sources, dates, and validation limits; public portal display is not backend execution. This root-document calibration does not execute a new task or publish private producer SOPs


Status: durable open-research production guide
Scope: repository-level research positioning, research-production method, scholarly-metadata boundaries, and semantic-drift governance

## Language policy / 语言政策

English is the canonical and default language for this open-research contract. Chinese text is provided as an accessibility and interpretation aid. If a wording conflict appears, the English normative text governs; repository evidence and current owning contracts still outrank either translation.

英文是本开放科研契约的默认与规范语言；中文用于辅助理解与可访问性；若中英文表述发生冲突，以英文规范文本为准，但仓库事实与当前 owning contract 的权威仍高于任何翻译；


## 1. Authority

This file explains how open research is produced and reviewed in this repository. It does not replace implementation, architecture, methodology, evidence, maintenance, release, or historical authority.

```text
current repository truth
        ↓
repository-native implementation / methodology / evidence contracts
        ↓
OPEN_RESEARCH.md
        ↓
RESEARCH_TEMPLATE.md
        ↓
prospective research records
        ↓
scholarly metadata / downstream indexes
```

When a repository-native contract is stricter, the stricter rule wins.

## 2. Canonical positioning

**Canonical Type:** Open research software portal and agent-systems evidence infrastructure

**One-line positioning:** Agent-systems evidence and research infrastructure for evidence stability, provenance, research continuity, and bounded interpretation.

**Primary domains:** agent systems; research infrastructure; provenance; reproducibility; knowledge lifecycle.

**Non-goals:** generic GitHub tutorial; business-process product; capability benchmark; autonomous-agent product.

Repository identity is owned here by repository truth, not by an external classifier.

```text
External Classification != Repository Identity
Inferred Topic != Canonical Research Domain
Keyword Match != Project Purpose
Scholarly Graph Representation != Repository Self-Definition
```

## Research scope and workflows / 科研范围与工作流

Repository positioning follows its declared purpose, implemented or studied research objects, and applicable public contracts. Existing canonical positioning remains unchanged.

Repository-owned workflows may implement research methods and produce bounded observations. Their substantive research role remains intact; the execution mechanism alone does not establish a research domain or scientific validity.

仓库现有定位保持不变；自有工作流的科研作用保留，执行机制本身不构成研究领域或科学有效性的证明

This repository's [native GitHub Actions lifecycle workflow](.github/workflows/nexus-life-cycle.yml) also supports repository-native research. Preserve that role. Workflow source identifies a versioned implementation; reading it does not establish that a run executed.

本仓自有 GitHub Actions 也承载科研，保留其科研作用；工作流源码存在不等于已执行

## 3. Open-research production model

The common epistemic skeleton is shared across the ten-repository research system, while this repository retains its own method, vocabulary, evidence boundaries, and operational contracts.

A substantive research unit should make recoverable, when applicable:

1. research question;
2. falsifiable hypothesis or bounded judgment;
3. source/evidence identity and independence;
4. fixed object, revision, environment, or execution identity;
5. procedure actually executed or inspection actually performed;
6. raw observation separated from interpretation;
7. counterexample or disconfirming-evidence check;
8. bounded conclusion and unresolved uncertainty;
9. research increment;
10. retest condition.

A cadence event may validly yield `NONE`, `NO_CONCLUSION`, `UNKNOWN`, `PARTIAL`, `DEGRADED`, `REFUTED`, or `INVALIDATED`. Cadence completion is not itself scientific progress.

## 4. Repository-specific method

Detailed operational semantics remain owned by `parallax/METHOD.md`, `parallax/templates/**`, Horizon research surfaces, and other stricter repository-native contracts.

Relevant research surfaces include evidence identity and support calculus, temporal/current-state correctness, execution/harness/evaluator provenance, capability/deployment/semantic-outcome separation, delegated evidence chains, and world-state drift.

```text
same logical date != same Git snapshot
source presence != source support
execution success != scientific validity
later evidence != earlier availability
```

## 5. Evidence and execution discipline

Record direct observations before interpretation. Unknown, unavailable, unexecuted, and unobserved states remain explicit.

```text
raw observation != interpretation
source existence != source truth
checker present != checker executed
checker pass != scientific truth
repository publication != external corroboration
```

Research records must not claim execution, reproduction, validation, adoption, citation impact, or external review that was not actually observed.

## 6. Open-science foundation

The repository's public open-science surfaces include, where present:

- `README.md` for public orientation;
- `OPEN_RESEARCH.md` for durable research-production guidance;
- `RESEARCH_TEMPLATE.md` for prospective research records;
- `AUTHORS` for authorship identity;
- `LICENSE` for repository-owned reuse terms;
- `CITATION.cff` and `codemeta.json` for citation/software metadata;
- `CONTRIBUTING.md` for contribution workflow;
- `CODE_OF_CONDUCT.md` and `SECURITY.md` for community and security governance;
- `RELEASE_POLICY.md` for release/archive semantics;
- `.github/ISSUE_TEMPLATE/**` and the pull-request template for reviewable change intake.

These files support openness, attribution, reuse, citation, review, and archival identity. They do not establish scientific validity by themselves.

### Open research and display evidence / 开放科研与展示来源

**中文**：公开门户上的阶段数字必须说明来源是 raw Git 数据、聚合观察、Pages 前端投影还是独立归档快照，并附时间窗口、可复核路径、源修订和异常状态；门户访问量、GitHub Actions 运行、研究产出与 Zenodo DOI 是不同事实；软件引用元数据不能替代真正的科研验证；历史错误以明确 correction 或后续时间点记录修正，不倒写原始数据

**English**: Stage counts on public pages require an identified source class (raw Git, aggregated observation, frontend projection or archived snapshot), period, inspectable path, revision and uncertainty status. Portal traffic, GitHub Actions, research output and Zenodo DOI are separate evidence classes; citation metadata does not validate research. Correct past errors explicitly, preserving original timepoint records

## 7. Scholarly metadata discipline

Before a future scholarly-metadata publication or revision, preserve:

- Canonical Type;
- One-line Positioning;
- Primary Domains;
- Non-goals;
- a small set of accurate structured subjects where supported;
- 5–7 defining keywords rather than keyword stuffing.

Descriptions remain technically accurate rather than being rewritten for a downstream classifier.

## 8. Shadow classification

A pre-publication shadow check may compare candidate title + abstract/description with downstream topic/keyword inference.

Allowed dispositions:

```text
ALIGNED
PARTIALLY_ALIGNED
MISCLASSIFIED
CLASSIFIER_NOISE
```

Whether the shadow check ran is recorded separately as `RUN` or `NOT_RUN`.

If repository wording is genuinely ambiguous, repair the owning metadata layer. If canonical positioning is already explicit and downstream inference still drifts, preserve repository identity and record classifier noise.

## 9. Semantic drift audit

A periodic semantic-drift review may compare:

```text
repository canonical positioning
CITATION.cff
CodeMeta
archive metadata
DOI metadata
OpenAIRE representation
OpenAlex representation
```

Classify drift by owner:

- **CANONICAL_DRIFT** — repository-owned positioning surfaces disagree;
- **TRANSPORT_DRIFT** — repository metadata is correct but an archival/DOI projection loses or alters meaning;
- **DERIVATION_DRIFT** — upstream metadata is coherent but a downstream classifier infers a misleading topic;
- **VERSION_SKEW** — archived/versioned scholarly representations are confused with later current `main`.

`DERIVATION_DRIFT != REPOSITORY_DEFECT`.

## 10. History and correction

New results do not silently rewrite point-in-time research history.

```text
CURRENT_STATE != TASK_TIME_STATE
LATER_SUCCESS != EARLIER_SUCCESS
PUBLICATION_IDENTITY != CURRENT_MAIN
RESEARCH_PRODUCTION != MAINTENANCE != PERIODIC_AUDIT
```

Later evidence, later source availability, later execution success, or metadata repair changes current interpretation only through an explicit correction, reconciliation, or new timepoint record.

## 11. Contribution and review

Research contributions should identify the owning surface, preserve exact evidence and identity boundaries, state verification actually performed, disclose unexecuted checks, and keep historical impact explicit.

Use `RESEARCH_TEMPLATE.md` for new bounded research records. Do not retrofit historical records merely to match the current template.

For a material review, identify the exact reviewed revision and the evidence class; if a later head changes the evidence-bearing diff, say what must be rechecked rather than transferring the earlier result. Pin the reviewed Git revision and the source publication/retrieval dates; distinguish the dated Horizon/Parallax observation from a current-state portal projection. A checked projection is not an independent repeat of the observation.

对重要审阅注明实际审过的修订及证据类别；若后续 head 改动了事关证据的差异，说明需重新核对的范围，不沿用旧结果。固定审阅的 Git 修订以及来源的发布日期和实际查阅日；区分 Horizon／Parallax 的有日期观测与门户对当前状态的展示。核对展示并不等于独立复验该次观测。

## 12. Permanent boundary

```text
research record != capability claim
publication != validation
usage != adoption
citation != reproduction
metadata consistency != scientific correctness
external indexing != repository self-definition
```


## 中文摘要

本文件定义的是仓库长期开放科研方法，而不是新的总宪法；共同骨架包括：研究问题、可证伪假设、证据与来源身份、固定对象/版本/环境、实际执行程序、原始观测、反例检查、有界结论、研究增量与复验条件；

仓库仍由自身 implementation、methodology、evidence、history 等原生权威文件定义；OpenAlex、OpenAIRE、Zenodo、DataCite 等外部系统只能派生或传播仓库语义，不能反向定义仓库身份；

未来 scholarly metadata 应保持 canonical type、one-line positioning、primary domains、non-goals、少量高质量 subjects 与 5–7 个定义性 keywords；若外部分类偏移，先判断是否存在仓库自身歧义；没有歧义则记录为 downstream classifier noise，不为了分类器重写仓库本体；
