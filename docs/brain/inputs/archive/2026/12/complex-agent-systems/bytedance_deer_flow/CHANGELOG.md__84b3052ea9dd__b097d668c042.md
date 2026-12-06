# bytedance/deer-flow · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) |
| 来源文件 | [CHANGELOG.md](https://github.com/bytedance/deer-flow/blob/b097d668c0426eb3ab7af83eed97d1f66bc92e3f/CHANGELOG.md) |
| 来源版本 | `b097d668c0426eb3ab7af83eed97d1f66bc92e3f` |
| 来源目录 Tree | `c72371e8ed78312716c568add6b04556c4ea9974` |
| 来源内容 Blob | `84b3052ea9dd6a5c1cbb09d308d295536b61cb5f` |
| 摄取时间 | `2026-12-03T21:21:50.568999+00:00` |
| 归属层 | `complex-agent-systems` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_bytedance_deer_flow_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `320747c2c23502fa82cf78d06a1348227def1645d6c4c57607ccaddedcfe742c` |
| 原文字节数 | `1338135` |
| 原文行数 | `20754` |

## 本次变化

- 新增行数 `1034`.
- 删除行数 `0`.
- 完整 Diff 字节数 `83531`.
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

- [按固定源提交读取完整原文](https://github.com/bytedance/deer-flow/blob/b097d668c0426eb3ab7af83eed97d1f66bc92e3f/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 84b3052ea9dd6a5c1cbb09d308d295536b61cb5f

@@ -11,6 +11,266 @@

 ([2.3.0](https://github.com/bytedance/deer-flow/milestone/4)).
 
 ### Added
+- **video-generation:** The bundled skill gains a commercial short-form ad and multi-shot
+  stitching workflow. A stdlib-only `scripts/preflight.py` deterministically validates 6-section
+  beat-synced plain-text prompts before rendering: contiguous timecodes, `@Image` mapping against
+  the reference list, caption and speech budgets enforced per type (English words matched with
+  NFC-normalized Unicode, Chinese characters counted separately, inline parenthetical performance
+  directions and `【caption】`/`<SFX>` spans transparent to the counts, an explicit `(music: ...)`
+  cue required per shot, and banned terms rejected). A POSIX `scripts/stitch.sh` concatenates two
+  or more generated clips: the default normalize mode inspects each input with ffprobe and
+  re-encodes through FFmpeg's concat filter to unify resolution, sample aspect ratio, frame rate,
+  pixel format and 48 kHz stereo audio (synthesizing trimmed silence for silent clips) while
+  preserving anamorphic display aspect ratio, and `--mode copy` keeps a lossless concat demuxer
+  pass; output replacement is atomic, so an existing file survives a failure. A new
+  `templates/commercial-short-ad.md` describes Track A (a single-pass 15s 9:16 ad) and Track B
+  (multi-shot 15-30s assembly from parallel `generate.py` calls plus `stitch.sh`), including
+  per-clip duration pass-through via `BYTEPLUS_AGENTPLAN_VIDEO_DURATION`/`MINIMAX_VIDEO_DURATION`
+  and provider-specific reference-image limits (MiniMax forwards only the first image as
+  `first_frame_image`, so at most one `@Image`). `SKILL.md` points to the template and lists the
+  new helpers, and offline unit tests cover both scripts. ([#8762])
+
+- **frontend:** The landing page is rebuilt around DeerFlow's original editorial design
+  system: a Warm Alabaster canvas with Deep Forest Pine as the single accent via
+  `--df-*` tokens in `globals.css` (full dark-mode variants, CTA buttons pinned to
+  `--df-cta` for WCAG AA contrast), self-hosted Newsreader, DM Sans and JetBrains Mono
+  webfonts with OFL notices, and a subtle dot-matrix background. The hero presents the
+  agent harness as an interactive three-tier architecture blueprint — entry and
+  triggers, the thread-isolated DeerFlow runtime, the plug-in execution plane — with
+  selectable workflow walkthroughs (research, sandbox, IM bot) that highlight the
+  modules each flow uses, in English and Chinese. The header, two-tier editorial
+  footer, mobile navigation, language switch and theme toggle form a shared landing
+  shell that the docs and blog surfaces reuse with synchronized `lang` attributes;
+  content sections (sandbox, skills, case study, community, what's new) are restyled
+  on the same tokens, an announcement banner joins the header, the GitHub-stars route
+  validates and caches the counts it renders, and landing E2E and unit tests cover the
+  new shell, hero and sections.
+  ([#8688])
+
+- **projects:** Proposed project-rule changes become an owner-reviewed queue instead of applying
+  directly. In Projects → Instructions → Project memory, **Track as rule** marks a fact for
+  management, and when extraction links a later change to that tracked rule and the Gateway can
+  verify the original user message, a **Changes to review** panel shows the current rule and the
+  proposed wording side by side while the old rule keeps applying. Owners choose **Replace rule**
+  with an exact excerpt of the quoted decision, **Withdraw only** when there is no successor, or
+  **Ignore suggestion**; an uncertain effective date or replacement is left for the owner to fill
+  in, and a hidden or deleted source cannot confirm a suggestion. The memory API returns
+  source-verified `pending_rule_changes` alongside `retained_rules` (paginated with
+  `next_proposals_offset`), confirming includes the card's `proposal_id` with its quoted message
+  and sequence on the lifecycle route, and
+  `DELETE /api/projects/{project_id}/memory/rule-proposals/{proposal_id}` ignores one
+  persistently — later suggestions do not undo that choice when the same source is reprocessed.
+  Extraction now holds paraphrases of the same decision for review, keeps unrelated facts in
+  ordinary memory between repeated rule excerpts, lets an independent extraction support a fact
+  across passes including case differences, and receives the ID and text of each active rule
+  verified for the originating turn even after the ordinary memory list trims it; review decisions
+  survive working-set limits. ([#8862])
+
+- **search:** DuckDuckGo `web_search` supports deployment-level `include_domains` and
+  `exclude_domains` tool options that post-filter returned results by URL host and subdomain
+  without rewriting the query with `site:` operators. Filtering only removes rows — inclusion can
+  return zero results, exclusion wins over inclusion, there are no refill requests, and
+  `max_results` stays an upstream count rather than a new local slice — while a fully filtered
+  page returns a successful empty envelope and omitted or empty lists keep the existing behavior;
+  the model-facing arguments and DDG image search are unchanged. Each list accepts at most 10
+  domains, normalized through IDNA2008 with UTS #46 mapping
+  (`deerflow.community.search_filters.normalize_domain`) and matched on exact host or subdomain
+  match while rejecting IP literals, credentials and operators; the shared module now also backs
+  Serper's existing filters, which keep the same key names. ([#8867])
+
+- **web-fetch:** Tier 1 `web_fetch` detects dynamic-page blind spots on the already-downloaded
+  HTML instead of silently returning a JS-shell stub. A stdlib-only
+  `deerflow.community.fetch_signals` parser inspects the raw document and extracted Markdown in a
+  few milliseconds, without launching a browser, for `js_required_shell`, `spa_empty_root`,
+  `low_text_heavy_script`, `interactive_chart_or_canvas` and `embedded_iframes`, filtering
+  tracking/ad/hidden iframes and inert `<template>`/`<noscript>` subtrees so static articles do
+  not escalate. The Jina `web_fetch_tool` appends a concise escalation note and structured
+  `deerflow_fetch_signals` artifact metadata to the ToolMessage when signals fire. The tool also
+  gains a configurable `max_chars` output cap (default 4096, invalid values fall back) sharing
+  `coerce_max_chars` and `truncate_markdown` with crawl4ai, so both providers coerce Unicode
+  digits and truncate with identical notices. `skills/public/deep-research/SKILL.md` documents
+  the tiered escalation protocol: keep broad discovery on parallel `web_search`/`web_fetch` and
+  escalate to an interactive browser or computer-use tool only when a signal fires and the
+  question depends on the JS-rendered content, or a truncation hides the target data.
+  ([#8788])
+
+- **projects:** Project owners can preserve confirmed versions of project-memory rules. New
+  `PUT /api/projects/{project_id}/memory/{fact_id}/lifecycle` accepts `operation: track` to keep
+  an admitted rule addressable after the working set trims it (with optional `effective_on`), and
+  `operation: retire` to withdraw or replace it with an effective date, a source thread, message
+  sequence and an exact quote from that user message, plus `successor_fact_id` or an exact
+  `successor_text` excerpt for a full replacement (both omitted means a plain withdrawal). The
+  Gateway stores approved versions and their sources alongside the working set, lets a later
+  decision attach a successor to a withdrawal while preserving the interval when the old rule was
+  unavailable, and answers as-of questions — "as of YYYY-MM-DD", "截至 YYYY-MM-DD",
+  "YYYY-MM-DD 当时" — by looking up that date, with current queries using the current UTC day.
+  `GET /api/projects/{project_id}/memory` reports `retained_rules` — active, withdrawn and
+  superseded versions with dates and recorded successor IDs, active first, text null when its
... [DIFF_PREVIEW_TRUNCATED]
```

</details>
