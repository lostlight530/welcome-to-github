# bytedance/deer-flow · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) |
| 来源文件 | [CHANGELOG.md](https://github.com/bytedance/deer-flow/blob/e177b94d4b92ca93d1eacf888e4396b19f66a376/CHANGELOG.md) |
| 来源版本 | `e177b94d4b92ca93d1eacf888e4396b19f66a376` |
| 来源目录 Tree | `0990731d4ffe2ed1202e98903219658f518d7057` |
| 来源内容 Blob | `9785878ff4d94408bc4ac9ff5d378aae7dc7cd6c` |
| 摄取时间 | `2026-12-06T03:00:02.767314+00:00` |
| 归属层 | `complex-agent-systems` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_bytedance_deer_flow_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `8206136505593999e9ba88520600f4c5d57b4305f73aa96e0167eeb62dbebfe8` |
| 原文字节数 | `1338825` |
| 原文行数 | `20765` |

## 本次变化

- 新增行数 `11`.
- 删除行数 `0`.
- 完整 Diff 字节数 `1447`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
- [Unreleased]
- Added
- Changed
- Fixed
- Security
- Documentation
- Internal
- [2.2.0] — 2026-10-29
- Added
- Scheduler
- Agents & runtime
- Memory
- Knowledge & retrieval
- Skills
- Models & integrations
- Channels
- Auth & guardrails
- Extensions & plugins
- Persistence
- Frontend
- Changed
- Fixed
- Security

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/bytedance/deer-flow/blob/e177b94d4b92ca93d1eacf888e4396b19f66a376/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 9785878ff4d94408bc4ac9ff5d378aae7dc7cd6c

@@ -2797,6 +2797,16 @@

   phrase (`"重"*`) matching tokens that start with it. Existing index rows rebuild on the first
   search after the upgrade.
   ([#8022])
+
+- **memory:** `memory_search` no longer reports a broken retrieval index as
+  "no matching memories". The FTS5 index is a derived store whose file
+  persists across upgrades, so a locked, unreadable, or outdated one raised
+  `OperationalError` that the search swallowed into an empty list; callers
+  could not tell an index outage from a genuine miss. An index failure is now
+  logged once and falls back to canonical Markdown substring search, while a
+  schema that drifted away from the code reports the missing column so the
+  index can be rebuilt. Malformed FTS5 query syntax still degrades to the
+  tokenized retry. ([#8027])
 
 - **gateway:** Deleting a thread no longer reports success while its
   conversation stays readable. When the checkpoint store failed during
@@ -20415,6 +20425,7 @@

 [#8020]: https://github.com/bytedance/deer-flow/pull/8020
 [#8022]: https://github.com/bytedance/deer-flow/pull/8022
 [#8025]: https://github.com/bytedance/deer-flow/pull/8025
+[#8027]: https://github.com/bytedance/deer-flow/pull/8027
 [#8029]: https://github.com/bytedance/deer-flow/pull/8029
 [#8031]: https://github.com/bytedance/deer-flow/pull/8031
 [#8032]: https://github.com/bytedance/deer-flow/pull/8032
```

</details>
