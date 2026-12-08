# MoonshotAI/kimi-code · docs/en/release-notes/changelog.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [MoonshotAI/kimi-code](https://github.com/MoonshotAI/kimi-code) |
| 来源文件 | [docs/en/release-notes/changelog.md](https://github.com/MoonshotAI/kimi-code/blob/173c0c051f31d02d7164bd071ebfe0ec830cb0a5/docs/en/release-notes/changelog.md) |
| 来源版本 | `173c0c051f31d02d7164bd071ebfe0ec830cb0a5` |
| 来源目录 Tree | `bf49fcaffa1c5a4e1f02ad8276854234859806f9` |
| 来源内容 Blob | `cf6f540e797e845f42a35bc0a6d9ae6bfb240660` |
| 摄取时间 | `2026-12-08T07:26:17.981419+00:00` |
| 归属层 | `complex-agent-systems` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_moonshotai_kimi_code_docs_en_release_notes_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `066f2ead1eb9f4ca876ae8dca70a94396259a2fa90d04c3decc2b7e790e8c91b` |
| 原文字节数 | `130882` |
| 原文行数 | `2092` |

## 本次变化

- 新增行数 `8`.
- 删除行数 `0`.
- 完整 Diff 字节数 `840`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
- 2.9.1 (2026-12-07)
- Bug Fixes
- 2.9.0 (2026-12-03)
- Features
- Bug Fixes
- 2.8.1 (2026-11-26)
- Bug Fixes
- 2.8.0 (2026-11-25)
- Polish
- Bug Fixes
- 2.7.3 (2026-11-24)
- Bug Fixes
- 2.7.2 (2026-11-20)
- Bug Fixes
- 2.7.1 (2026-11-20)
- Bug Fixes
- 2.7.0 (2026-11-19)
- Features
- Bug Fixes
- 2.6.3 (2026-11-17)
- Bug Fixes
- 2.6.2 (2026-11-14)
- Features

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/MoonshotAI/kimi-code/blob/173c0c051f31d02d7164bd071ebfe0ec830cb0a5/docs/en/release-notes/changelog.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ cf6f540e797e845f42a35bc0a6d9ae6bfb240660

@@ -5,6 +5,14 @@

 # Changelog
 
 This page documents the changes in each Kimi Code CLI release.
+
+## 2.9.1 (2026-12-07)
+
+### Bug Fixes
+
+- Show invalid tool call arguments as a failed tool result so the agent can correct the call instead of ending the turn with a provider error. Invalid calls are no longer retried transparently in the background: the failed tool call, the assistant text before it, and its token usage are now kept visible in the conversation.
+- Preserve custom extension fields returned by OpenAI-compatible third-party providers, fixing HTTP 400 errors on follow-up requests after tool calls.
+- Fix model requests failing with HTTP 400 when an MCP server or user-registered tool provides an empty or untyped parameter schema.
 
 ## 2.9.0 (2026-12-03)
```

</details>
