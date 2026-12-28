# NVIDIA-NeMo/Nemotron · docs/nemotron/embed/index.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [NVIDIA-NeMo/Nemotron](https://github.com/NVIDIA-NeMo/Nemotron) |
| 来源文件 | [docs/nemotron/embed/index.md](https://github.com/NVIDIA-NeMo/Nemotron/blob/3342218a79430894f687601c25fabe2796feda78/docs/nemotron/embed/index.md) |
| 来源版本 | `3342218a79430894f687601c25fabe2796feda78` |
| 来源目录 Tree | `06c1c6a8fb5281974c1c09c6cbce33c9c03df524` |
| 来源内容 Blob | `87b5d0e76b9e12d1798bd4f11299d6e4c79e9f0c` |
| 摄取时间 | `2026-12-28T08:55:47.048681+00:00` |
| 归属层 | `model-engineering` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/nvidia_nemo_nemotron/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@d645695673349e3947e8e5ae42332d0ac3164cd7` |
| 记忆实体 | `external_doc_nvidia_nemo_nemotron_docs_nemotron_embed_index_md` |

## 本次变化

- 新增行数 `59`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Nemotron Embedding Fine-Tuning
- Choose Your Workflow
- Prepare Data and Configure Generation
- Evaluate and Use the Result

<details>
<summary>展开完整外部原文</summary>

# Nemotron Embedding Fine-Tuning

Adapt an embedding model to retrieve relevant documents from your domain.
Choose a model below, prepare its training data, and compare the base and
fine-tuned checkpoints on a fixed evaluation set.

Start here when relevant documents are missing from the candidate set. If
candidate recall is already acceptable but the top results are ordered poorly,
refer to [Nemotron Reranking Fine-Tuning](../rerank/index.md).

## Choose Your Workflow

The profile determines the data format, training environment, and deployment path.

| Model | Profile | Input | Start Here |
| --- | --- | --- | --- |
| Nemotron 3.5 Embed 1B (default) or [8B](multimodal.md#fine-tune-embed-8b) | `nemotron-3.5` | Text-only, image-only, or paired documents | [Nemotron 3.5 workflow](multimodal.md) |
| Nemotron 3 Embed 1B | `nemotron-3` | Text | [Fine-tune embeddings on text data](text.md) |
| Llama Nemotron Embed 1B v2 | `llama` | Text | [Llama profile selection](text.md#choose-a-model-profile) |

Keep the selected profile and `artifact_root` consistent across stages.
Nemotron 3.5 preparation, training, and checkpoint evaluation run locally.
Its consolidated checkpoint deploys directly through vLLM; it has no Stage 4
export profile. The text guide documents its profiles' execution and export paths.

## Prepare Data and Configure Generation

Use these references when you need to change the walkthrough's inputs or defaults:

- [Data contracts](data-reference.md): directory input, explicit source records,
  retrieval views, portable bundles, and artifact handoffs.
- [Multimodal synthetic data generation](sdg-reference.md): generator and judge
  models, credentials, context planning, and execution limits.

## Evaluate and Use the Result

Complete the base-versus-fine-tuned comparison before serving a checkpoint.
Synthetic holdout labels measure the generated task; independently authored
queries and labels support broader quality claims.

For the text QA workflow, refer to [evaluation metrics](text.md#evaluation-metrics),
[deployment commands](text.md#cli-commands), and [troubleshooting](text.md#troubleshooting).

For the Nemotron 3.5 workflow, use these task guides:

- [Evaluate independent data](multimodal.md#evaluate-independent-data).
- Serve a [1B checkpoint](multimodal.md#serve-embed-1b) or [8B checkpoint](multimodal.md#serve-embed-8b).
- [Verify the workflow](multimodal.md#run-a-basic-verification) with a small fixture.
- [Troubleshoot a multimodal run](multimodal.md#troubleshoot-a-run).
- [Train a reranker from prepared embedding data](../rerank/multimodal.md).

```{toctree}
:hidden:

Multimodal Workflow <multimodal>
Text Data Workflow <text>
Data Reference <data-reference>
SDG Reference <sdg-reference>
```

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 87b5d0e76b9e12d1798bd4f11299d6e4c79e9f0c

@@ -0,0 +1,59 @@

+# Nemotron Embedding Fine-Tuning
+
+Adapt an embedding model to retrieve relevant documents from your domain.
+Choose a model below, prepare its training data, and compare the base and
+fine-tuned checkpoints on a fixed evaluation set.
+
+Start here when relevant documents are missing from the candidate set. If
+candidate recall is already acceptable but the top results are ordered poorly,
+refer to [Nemotron Reranking Fine-Tuning](../rerank/index.md).
+
+## Choose Your Workflow
+
+The profile determines the data format, training environment, and deployment path.
+
+| Model | Profile | Input | Start Here |
+| --- | --- | --- | --- |
+| Nemotron 3.5 Embed 1B (default) or [8B](multimodal.md#fine-tune-embed-8b) | `nemotron-3.5` | Text-only, image-only, or paired documents | [Nemotron 3.5 workflow](multimodal.md) |
+| Nemotron 3 Embed 1B | `nemotron-3` | Text | [Fine-tune embeddings on text data](text.md) |
+| Llama Nemotron Embed 1B v2 | `llama` | Text | [Llama profile selection](text.md#choose-a-model-profile) |
+
+Keep the selected profile and `artifact_root` consistent across stages.
+Nemotron 3.5 preparation, training, and checkpoint evaluation run locally.
+Its consolidated checkpoint deploys directly through vLLM; it has no Stage 4
+export profile. The text guide documents its profiles' execution and export paths.
+
+## Prepare Data and Configure Generation
+
+Use these references when you need to change the walkthrough's inputs or defaults:
+
+- [Data contracts](data-reference.md): directory input, explicit source records,
+  retrieval views, portable bundles, and artifact handoffs.
+- [Multimodal synthetic data generation](sdg-reference.md): generator and judge
+  models, credentials, context planning, and execution limits.
+
+## Evaluate and Use the Result
+
+Complete the base-versus-fine-tuned comparison before serving a checkpoint.
+Synthetic holdout labels measure the generated task; independently authored
+queries and labels support broader quality claims.
+
+For the text QA workflow, refer to [evaluation metrics](text.md#evaluation-metrics),
+[deployment commands](text.md#cli-commands), and [troubleshooting](text.md#troubleshooting).
+
+For the Nemotron 3.5 workflow, use these task guides:
+
+- [Evaluate independent data](multimodal.md#evaluate-independent-data).
+- Serve a [1B checkpoint](multimodal.md#serve-embed-1b) or [8B checkpoint](multimodal.md#serve-embed-8b).
+- [Verify the workflow](multimodal.md#run-a-basic-verification) with a small fixture.
+- [Troubleshoot a multimodal run](multimodal.md#troubleshoot-a-run).
+- [Train a reranker from prepared embedding data](../rerank/multimodal.md).
+
+```{toctree}
+:hidden:
+
+Multimodal Workflow <multimodal>
+Text Data Workflow <text>
+Data Reference <data-reference>
+SDG Reference <sdg-reference>
+```
```

</details>
