# MoonshotAI/kimi-code · docs/en/release-notes/changelog.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [MoonshotAI/kimi-code](https://github.com/MoonshotAI/kimi-code) |
| 来源文件 | [docs/en/release-notes/changelog.md](https://github.com/MoonshotAI/kimi-code/blob/af185099019e8995adaf286ec0dfcc67fbba70c5/docs/en/release-notes/changelog.md) |
| 来源版本 | `af185099019e8995adaf286ec0dfcc67fbba70c5` |
| 来源目录 Tree | `97c179357eb45272ded8a22e918033557b8e3253` |
| 来源内容 Blob | `ccb3d658b1686044ab3bff35115f93d39701ff71` |
| 摄取时间 | `2026-12-03T21:21:59.809472+00:00` |
| 归属层 | `complex-agent-systems` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_moonshotai_kimi_code_docs_en_release_notes_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `2c9445990e6f5028fe517b66ed5da639aefb486175d17fe965da336ef906148b` |
| 原文字节数 | `130233` |
| 原文行数 | `2084` |

## 本次变化

- 新增行数 `20`.
- 删除行数 `0`.
- 完整 Diff 字节数 `1336`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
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
- Polish
- Bug Fixes

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/MoonshotAI/kimi-code/blob/af185099019e8995adaf286ec0dfcc67fbba70c5/docs/en/release-notes/changelog.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ ccb3d658b1686044ab3bff35115f93d39701ff71

@@ -5,6 +5,26 @@

 # Changelog
 
 This page documents the changes in each Kimi Code CLI release.
+
+## 2.9.0 (2026-12-03)
+
+### Features
+
+- Add Git worktree support: run `kimi -w` to start a session in an isolated worktree, or use `/worktree` to list, create, switch, and delete worktrees.
+- Add the `/workspace` slash command to switch between personal and business workspaces.
+- The terminal UI now starts in fullscreen mode by default; switch back to Regular in `/settings` → `TUI mode`.
+- Search conversations in fullscreen mode with `Ctrl+F` or `/find`.
+- Mouse-wheel scrolling in fullscreen mode now defaults to `auto` speed; adjust Scroll speed in `/settings`.
+- MCP tools now load on demand by default.
+- Rename the Lab command to `/lab` and refine its options and interactions.
+
+### Bug Fixes
+
+- Fix known issues with external Hooks.
+- Fix automatic compaction being discarded and turns ending as cancelled when `loop_control.compaction_trigger_ratio` is set below `0.85`.
+- Fix undone or follow-up prompts being duplicated, misassigned, or reappearing, and `/undo` failing right after a turn, when reopening or forking older sessions.
+- Fix known issues with ACP editors.
+- Make various refinements and fix known issues.
 
 ## 2.8.1 (2026-11-26)
```

</details>
