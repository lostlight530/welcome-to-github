# NVIDIA-NeMo/Nemotron · docs/nemotron/parse/index.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [NVIDIA-NeMo/Nemotron](https://github.com/NVIDIA-NeMo/Nemotron) |
| 来源文件 | [docs/nemotron/parse/index.md](https://github.com/NVIDIA-NeMo/Nemotron/blob/3342218a79430894f687601c25fabe2796feda78/docs/nemotron/parse/index.md) |
| 来源版本 | `3342218a79430894f687601c25fabe2796feda78` |
| 来源目录 Tree | `06c1c6a8fb5281974c1c09c6cbce33c9c03df524` |
| 来源内容 Blob | `265fae933b4e796c68014204b096dd0a08be6826` |
| 摄取时间 | `2026-12-28T08:55:49.274275+00:00` |
| 归属层 | `model-engineering` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/nvidia_nemo_nemotron/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@d645695673349e3947e8e5ae42332d0ac3164cd7` |
| 记忆实体 | `external_doc_nvidia_nemo_nemotron_docs_nemotron_parse_index_md` |

## 本次变化

- 新增行数 `54`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Nemotron Parse Model Adaptation and Evaluation
- Run the Reference Workflow
- Adapt the Recipe to Your Domain

<details>
<summary>展开完整外部原文</summary>

# Nemotron Parse Model Adaptation and Evaluation

Adapt Nemotron 3.5 Parse to document extraction tasks with supervised fine-tuning
(SFT), reinforcement learning with verifiable rewards (RLVR), and checkpoint
evaluation. The recipe provides these stages through the Nemotron CLI, with
explicit data and model artifacts, local uv environments, and prebuilt containers.
Default evaluation follows the training artifacts to compare the configured base
model, SFT checkpoint and RLVR checkpoint on the same held-out pages, and reports
the uplift at each stage.

Dental forms provide reference implementations for data preparation, monitoring,
rewards and evaluation. Customers should develop each of these for their own
use cases, including the correctness criteria used for rewards and evaluation.
The shared SFT and RLVR modules handle Parse model integration and training; a
configurable task adapter supplies the domain-specific behavior.

## Run the Reference Workflow

1. [Set up local or container execution](runtime.md) on Linux with your GPU visible.
2. [Run data preparation, SFT, RLVR and evaluation](workflow.md#run-the-dental-worked-example).
3. [Compare the base, SFT and RLVR models](workflow.md#evaluation-and-dental-example-results)
   on the same held-out pages and inspect the saved answers and uplift report.

The workflow guide covers the [page manifest contract](workflow.md#data-preparation-example),
[training settings and artifact handoffs](workflow.md#sft-rlvr-and-artifact-flow),
and the dental reward and evaluation definitions.

The dental reference run used one H200 per stage, with SFT batch size 4 and 2,852
optimizer updates followed by 128 RLVR updates. See the
[results and evaluation protocol](workflow.md#evaluation-and-dental-example-results).
Additional domain examples and other GPU profiles remain future extensions.

## Adapt the Recipe to Your Domain

Follow the [domain adaptation guide](adaptation.md) to prepare your own dataset,
define correctness criteria and implement the [training task hooks](adaptation.md#task-contract).
The executable defaults include dental generation, monitoring, rewards and
evaluation. Configure your own task for SFT/RLVR and adapt the reference data
and standalone evaluation stages for another domain.

Use the optional [document evaluation and reward building blocks](rewards.md)
for transcription, layout, tables, charts and completion. Choose matching rules,
thresholds and reward composition for your own use case.

```{toctree}
:hidden:

Execution Setup <runtime>
Environment Reference <environments>
Training and Evaluation Workflow <workflow>
Domain Adaptation <adaptation>
Evaluation and Reward Building Blocks <rewards>
Third-Party Attribution <attribution>
```

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 265fae933b4e796c68014204b096dd0a08be6826

@@ -0,0 +1,54 @@

+# Nemotron Parse Model Adaptation and Evaluation
+
+Adapt Nemotron 3.5 Parse to document extraction tasks with supervised fine-tuning
+(SFT), reinforcement learning with verifiable rewards (RLVR), and checkpoint
+evaluation. The recipe provides these stages through the Nemotron CLI, with
+explicit data and model artifacts, local uv environments, and prebuilt containers.
+Default evaluation follows the training artifacts to compare the configured base
+model, SFT checkpoint and RLVR checkpoint on the same held-out pages, and reports
+the uplift at each stage.
+
+Dental forms provide reference implementations for data preparation, monitoring,
+rewards and evaluation. Customers should develop each of these for their own
+use cases, including the correctness criteria used for rewards and evaluation.
+The shared SFT and RLVR modules handle Parse model integration and training; a
+configurable task adapter supplies the domain-specific behavior.
+
+## Run the Reference Workflow
+
+1. [Set up local or container execution](runtime.md) on Linux with your GPU visible.
+2. [Run data preparation, SFT, RLVR and evaluation](workflow.md#run-the-dental-worked-example).
+3. [Compare the base, SFT and RLVR models](workflow.md#evaluation-and-dental-example-results)
+   on the same held-out pages and inspect the saved answers and uplift report.
+
+The workflow guide covers the [page manifest contract](workflow.md#data-preparation-example),
+[training settings and artifact handoffs](workflow.md#sft-rlvr-and-artifact-flow),
+and the dental reward and evaluation definitions.
+
+The dental reference run used one H200 per stage, with SFT batch size 4 and 2,852
+optimizer updates followed by 128 RLVR updates. See the
+[results and evaluation protocol](workflow.md#evaluation-and-dental-example-results).
+Additional domain examples and other GPU profiles remain future extensions.
+
+## Adapt the Recipe to Your Domain
+
+Follow the [domain adaptation guide](adaptation.md) to prepare your own dataset,
+define correctness criteria and implement the [training task hooks](adaptation.md#task-contract).
+The executable defaults include dental generation, monitoring, rewards and
+evaluation. Configure your own task for SFT/RLVR and adapt the reference data
+and standalone evaluation stages for another domain.
+
+Use the optional [document evaluation and reward building blocks](rewards.md)
+for transcription, layout, tables, charts and completion. Choose matching rules,
+thresholds and reward composition for your own use case.
+
+```{toctree}
+:hidden:
+
+Execution Setup <runtime>
+Environment Reference <environments>
+Training and Evaluation Workflow <workflow>
+Domain Adaptation <adaptation>
+Evaluation and Reward Building Blocks <rewards>
+Third-Party Attribution <attribution>
+```
```

</details>
