# NVIDIA-NeMo/Nemotron · docs/nemotron/rerank/index.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [NVIDIA-NeMo/Nemotron](https://github.com/NVIDIA-NeMo/Nemotron) |
| 来源文件 | [docs/nemotron/rerank/index.md](https://github.com/NVIDIA-NeMo/Nemotron/blob/3342218a79430894f687601c25fabe2796feda78/docs/nemotron/rerank/index.md) |
| 来源版本 | `3342218a79430894f687601c25fabe2796feda78` |
| 来源目录 Tree | `06c1c6a8fb5281974c1c09c6cbce33c9c03df524` |
| 来源内容 Blob | `d83f929bd56142e98e7187d2ee1c757eca3212d1` |
| 摄取时间 | `2026-12-28T08:55:49.584565+00:00` |
| 归属层 | `model-engineering` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/nvidia_nemo_nemotron/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@d645695673349e3947e8e5ae42332d0ac3164cd7` |
| 记忆实体 | `external_doc_nvidia_nemo_nemotron_docs_nemotron_rerank_index_md` |

## 本次变化

- 新增行数 `49`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Nemotron Reranking Fine-Tuning
- Choose Your Workflow
- Plan and Verify a Run

<details>
<summary>展开完整外部原文</summary>

# Nemotron Reranking Fine-Tuning

Adapt a reranker to order the documents returned by a first-stage retriever.
Use this workflow when relevant documents reach the candidate set but rank
below less relevant results. If candidate recall is low, start with
[Nemotron Embedding Fine-Tuning](../embed/index.md).

## Choose Your Workflow

The two profiles use different data preparation and deployment paths:

| Model | Profile | Input | Start Here |
| --- | --- | --- | --- |
| Nemotron 3.5 Rerank 1B (default) or [8B](multimodal.md#fine-tune-rerank-8b) | `nemotron-3.5` | Text-only, image-only, or paired documents prepared by the embedding recipe | [Nemotron 3.5 workflow](multimodal.md) |
| Llama Nemotron Rerank 1B v2 | `default` | Text | [Fine-tune rerankers on text data](text.md) |

For Nemotron 3.5, prepare data with the embedding workflow, then run reranker
training, evaluation, and deployment explicitly. Use a separate reranker
`artifact_root` and pass the prepared data paths. The consolidated checkpoint
deploys through vLLM without Stage 4 export.

The default Llama workflow includes text generation, preparation, training,
evaluation, ONNX/TensorRT export, and NIM deployment.

## Plan and Verify a Run

For the text QA workflow, start with the [quick start](text.md#quick-start),
then inspect [evaluation metrics](text.md#evaluation-metrics) and
[served-model accuracy](text.md#verify-nim-accuracy).

For the Nemotron 3.5 workflow, use these task guides:

- [Plan checkpoint resources](multimodal.md#checkpoint-resources) before full
  1B fine-tuning.
- [Prepare multimodal data](multimodal.md#1-prepare-training-data), retaining
  the complete source bundle and corpus references.
- [Evaluate base and fine-tuned checkpoints](multimodal.md#3-evaluate-both-checkpoints)
  on a fixed candidate set.
- Deploy [Rerank 1B](multimodal.md#serve-rerank-1b) or [Rerank 8B](multimodal.md#serve-rerank-8b)
  and compare served scores on the saved candidates.
- [Inspect shared data contracts](../embed/data-reference.md) and
  [configure multimodal generation](../embed/sdg-reference.md).

```{toctree}
:hidden:

Multimodal Workflow <multimodal>
Text Data Workflow <text>
```

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ d83f929bd56142e98e7187d2ee1c757eca3212d1

@@ -0,0 +1,49 @@

+# Nemotron Reranking Fine-Tuning
+
+Adapt a reranker to order the documents returned by a first-stage retriever.
+Use this workflow when relevant documents reach the candidate set but rank
+below less relevant results. If candidate recall is low, start with
+[Nemotron Embedding Fine-Tuning](../embed/index.md).
+
+## Choose Your Workflow
+
+The two profiles use different data preparation and deployment paths:
+
+| Model | Profile | Input | Start Here |
+| --- | --- | --- | --- |
+| Nemotron 3.5 Rerank 1B (default) or [8B](multimodal.md#fine-tune-rerank-8b) | `nemotron-3.5` | Text-only, image-only, or paired documents prepared by the embedding recipe | [Nemotron 3.5 workflow](multimodal.md) |
+| Llama Nemotron Rerank 1B v2 | `default` | Text | [Fine-tune rerankers on text data](text.md) |
+
+For Nemotron 3.5, prepare data with the embedding workflow, then run reranker
+training, evaluation, and deployment explicitly. Use a separate reranker
+`artifact_root` and pass the prepared data paths. The consolidated checkpoint
+deploys through vLLM without Stage 4 export.
+
+The default Llama workflow includes text generation, preparation, training,
+evaluation, ONNX/TensorRT export, and NIM deployment.
+
+## Plan and Verify a Run
+
+For the text QA workflow, start with the [quick start](text.md#quick-start),
+then inspect [evaluation metrics](text.md#evaluation-metrics) and
+[served-model accuracy](text.md#verify-nim-accuracy).
+
+For the Nemotron 3.5 workflow, use these task guides:
+
+- [Plan checkpoint resources](multimodal.md#checkpoint-resources) before full
+  1B fine-tuning.
+- [Prepare multimodal data](multimodal.md#1-prepare-training-data), retaining
+  the complete source bundle and corpus references.
+- [Evaluate base and fine-tuned checkpoints](multimodal.md#3-evaluate-both-checkpoints)
+  on a fixed candidate set.
+- Deploy [Rerank 1B](multimodal.md#serve-rerank-1b) or [Rerank 8B](multimodal.md#serve-rerank-8b)
+  and compare served scores on the saved candidates.
+- [Inspect shared data contracts](../embed/data-reference.md) and
+  [configure multimodal generation](../embed/sdg-reference.md).
+
+```{toctree}
+:hidden:
+
+Multimodal Workflow <multimodal>
+Text Data Workflow <text>
+```
```

</details>
