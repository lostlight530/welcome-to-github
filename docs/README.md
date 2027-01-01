# Documentation Navigation

This directory contains distinct long-lived documentation surfaces, including current research architecture and preserved historical evidence. Use the repository [README](../README.md) as the current public project entry point.

## Architecture and disciplinary lineage

- [Architecture and lineage](architecture/README.md) — current navigation to the original five-repository disciplinary lineage and the dated ten-repository CS architecture commemoration. These are interpretive documents, not runtime certification.

## Current knowledge and lifecycle documentation

- [Brain documentation](brain/README.md) — repository-native knowledge lifecycle, ledger/index separation, schema, and operational entry points. Treat current implementation and workflow files as the authority for executable behavior.

- [Historical system-state report](../AGI/observation-history/phase-01/history/observations/system-state.md) — a preserved July 2026 report, not a current runtime status, trust measurement or live evidence.
- [Historical graph snapshot](../AGI/observation-history/phase-01/history/knowledge/snapshot.json) — contains the recorded timestamp `2026-02-23T03:24:01.075869` (Git Blob `7eeef5752c09bdf64d5bfbde5eb2bb5013d0ca8a` at the reviewed main); not the current canonical JSONL ledger or reconstructed SQLite index.

## Public Pages presentation evidence

- [Current public-surface maintenance guide](public-surface/README.md) — two distinct maintained routes: [research portal source](../index.html) is built as the Pages root, while [Yearbook source](../public/yearbook/index.html) is built at `/welcome-to-github/yearbook/`
- [Public Pages workflow](../.github/workflows/verify-welcome-pages.yml) builds the configured base path and runs the [artifact route checker](../tools/verify-welcome-public-surface.mjs) against both built pages; its offline validation does not establish live HTTP reachability or browser behavior. The dated review below remains historical presentation evidence
- [Welcome new/old public-page navigation reconciliation (2026-11-13)](public-surface/2026-11-13-welcome-navigation-evidence.md) — dated links, source boundaries, validation method and explicit unverified online behavior.

## Preserved project history

- [ChatGPT fourth-anniversary reflection](../CHATGPT_4TH_ANNIVERSARY.md) — one-time dated commemorative research, not a current task
- [Historical workflow lineage](../AGI/workflows/README.md) — historical source custody, not current runtime instructions
- [Digital archaeology index](archaeology/ARCHAEOLOGY_INDEX.md) — a living navigation index over preserved project history, phases, milestone records, corrections, and legacy traces.

The archaeology index is a navigation layer, not a replacement for historical source files. Its entries retain their original time boundaries; a later correction or current implementation must not be backdated into an earlier record.

## Reading boundary

- Current project identity and public portfolio context: repository root README
- Current knowledge-lifecycle documentation: brain/
- Preserved project history: archaeology/
- Current code, machine-readable contracts, tests, and workflows determine implemented behavior; documentation navigation does not certify execution or semantic correctness.

## Directory ownership and navigation / 目录职责与例外

- [AGI 历史入口](../AGI/README.md) · [原生实现](brain/README.md) · [历史审计](../historical-audits/INDEX.md) · [测试入口](../tests/README.md) · [GitHub 配置](../.github/README.md)
- [实际输入]( brain/inputs/README.md)、知识账本和报告的叶级机器分区不重复写 README；特别是 current 的递归 Markdown 数量属于生命周期检查对象
- Phase 01 的固定 MANIFEST 库存、工作流 backups 与 revisions/snapshots 保留原件和既定目录，不进入子层新增说明；真实历史导航由对应 [Phase 01](../AGI/observation-history/phase-01/README.md) 、[工作流](../AGI/workflows/README.md) 及备份与修订入口承载
- [公开展示维护](public-surface/README.md) 管理实际部署资源，public/yearbook 及其 JS/CSS/翻译资源保持页面原样和部署路径，不把新 README 复制到站点
- 旧 brain/intelligence 仅占位、archaeology/legacy_traces 属历史永久保管，见 [Brain](brain/README.md) 和 [archaeology](archaeology/ARCHAEOLOGY_INDEX.md)

本轮新增目录说明均为维护导航，不计作新的科研执行或历史证据
