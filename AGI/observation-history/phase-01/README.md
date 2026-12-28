# 第一代观测研究与科研积累 / Phase 01 observation history

## 范围与边界

2026 年 2 月至 12 月 28 日为项目第一代历史范围，本仓真实可见起点为 2 月中旬，封存截止于最后已接受的 12 月 28 日观测，基线为 `14718f2e99c0b40ae035a23899d5eb74aad54589`

研究对象：完整复杂 AI 系统如何演进，及其技术信息如何成为可追溯的知识积累

## 历史演进 / Observation evolution

| 时期 | 当期观测对象 | 文件与位置 |
| --- | --- | --- |
| 2 月中旬 | 模型、推理、开发工具技术信息；早期配置存在未形成现存快照的目标 | Release 说明及有日期的外部材料，原活动 inputs 的 legacy 文件 |
| 3 月 | 完整 Agent 应用、模型工具、开发框架与文档工具，逐步从通用技术向复杂系统收敛 | 发布信息与技术说明包装件；实际保存在 early／legacy 输入层 |
| 4 月至 7 月 11 日前 | 知识图谱关联下的动态技术观察；固定来源与动态来源并存 | 按来源、月份保存 Release 或 scan；并非全仓源码或全事件流 |
| 7 月 11 日至 12 月 28 日 | complex-agent-systems；初始 15 个 Profile，11 月增加后续来源，最后 16 个登记源 | README、架构、概念、设计、内部实现、决策、ADR、RFC、规范、CHANGELOG、迁移和升级文档及基础、工作流示例等限定文本路径 |

7 月 11 日是原有历史分界，旧材料现统一位于 [history/sources/legacy](history/sources/legacy/)，之后被替换的版本位于 [history/sources/versioned](history/sources/versioned/)，最终有效快照位于 [history/sources/final-snapshots](history/sources/final-snapshots/)

晚期文件有原文、版本、来源 Blob、变化摘要及有限内容引用等不同表现形式；只观察到被准入并实际改变的文档，不将未采集对象视为无变化，也不以文件数量推断科研价值

### Early retained source paths / 早期实际归档位置

| Legacy 分类与来源目录 | 文件对象 |
| --- | ---: |
| `01-protocols/modelcontextprotocol_python-sdk` | 2 |
| `01-protocols/modelcontextprotocol_servers` | 1 |
| `02-agent-runtime/microsoft_semantic-kernel` | 2 |
| `04-complex-agent-systems/iflytek_astron-agent` | 12 |
| `04-complex-agent-systems/langgenius_dify` | 13 |
| `04-complex-agent-systems/modelengine-group_nexent` | 14 |
| `05-provider-sdk-gateway/google_genai` | 1 |
| `05-provider-sdk-gateway/googleapis_python-genai` | 28 |
| `06-serving-inference/vllm-project` | 20 |
| `07-model-and-training/huggingface_transformers` | 23 |
| `07-model-and-training/mindspore-ai_mindspore` | 1 |
| `08-tooling-reference/google-ai-edge_mediapipe` | 7 |
| `08-tooling-reference/microsoft_markitdown` | 7 |
| `index.json` | 1 |

这些是现存目录身份和数量，不是上游事件计数；历史目录统一位于 history/sources/legacy，原始路径由映射清单保留。7 月以后按 history/sources/versioned/2026/月/技术层/来源命名空间 保存已替换快照，最终快照位于 history/sources/final-snapshots/技术层/来源命名空间。原文件的版本后缀保留，避免将不同 Blob 合并为同一来源。

## 最后一代来源分类 / Final roster

### complex-agent-systems (16)

`NousResearch/hermes-agent`, `OpenHands/OpenHands`, `crewAIInc/crewAI`, `browser-use/browser-use`, `ollama/ollama`, `ogx-ai/ogx`, `BerriAI/litellm`, `iflytek/astron-agent`, `ModelEngine-Group/nexent`, `bytedance/deer-flow`, `coze-dev/coze-studio`, `jd-opensource/joyagent-jdgenie`, `baidubce/app-builder`, `agentuniverse-ai/agentUniverse`, `MoonshotAI/kimi-cli`, `MoonshotAI/kimi-code`

Welcome 的最后一个后继来源采用专用的中英文 README、agents、MCP、skills、migration、tools、ACP 与 release notes 路径；具体每个 Profile 的完整路径集合及历史别名保留在原始配置中

[最终来源配置](history/configuration/source-profiles.json) · [最终来源状态](history/configuration/harvester-state.json)

## 最终成果 / Consolidated results

| 成果 | 范围 |
| --- | --- |
| 来源历史 | 610 个旧 archive 文件对象，32 份最终有效快照 |
| 知识账本 | 10 份最后的规范实体与关系 JSONL，原始字节、关系身份完整保留 |
| 记忆成果 | 255 份原有文件，日期记录按实际类型汇编，当前任务及累计账本按原始身份保留 |
| 历史知识 | 7 月原始封存账本、清单及旧快照保留在历史知识区域 |

[最终知识账本](results/knowledge/) · [记忆汇编](results/memory/) · [历史知识](history/knowledge/) · [完整映射清单](MANIFEST.json)

按日期汇编后的原始记录仍具有独立身份，每条原始记录的 byte_offset、byte_length、SHA-256 与原 Git Blob 位于 MANIFEST，可从汇编逐字节重建；未汇编的材料直接保留原始字节

## 阶段承接 / Phase transition

第一代历史停止参与活动摄取与知识投影，既有原生内部知识仍是后续积累的基础，新的观测来源须独立准入，不使用旧来源名称推断新的科研范围，不将旧的指标与第二代新增内容混计

This archive records the observed evolution of source objects, selected document paths and accumulated research outputs, not a claim that every registered source was observed in every period. Original historical bytes are reversible from the manifest, and the final ledger remains a distinct cumulative research artifact. Phase 02 observations require independently approved sources.
