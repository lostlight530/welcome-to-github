# bytedance/deer-flow · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) |
| 来源文件 | [CHANGELOG.md](https://github.com/bytedance/deer-flow/blob/5f513a64ace8da64278fc3f6592024cfce7f960e/CHANGELOG.md) |
| 来源版本 | `5f513a64ace8da64278fc3f6592024cfce7f960e` |
| 来源目录 Tree | `0ea63c59febd0748931b4e866b58ab27a3f2add5` |
| 来源内容 Blob | `86626d411db77bb9a122af4385a145a0919e2e5c` |
| 摄取时间 | `2026-11-30T03:09:50.014472+00:00` |
| 归属层 | `complex-agent-systems` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_bytedance_deer_flow_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `2ef59810c3b928b58b2a8c6737537e85c37af46b19ba58879cde31933379b3f0` |
| 原文字节数 | `1259548` |
| 原文行数 | `19720` |

## 本次变化

- 新增行数 `3271`.
- 删除行数 `25`.
- 完整 Diff 字节数 `236678`.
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

- [按固定源提交读取完整原文](https://github.com/bytedance/deer-flow/blob/5f513a64ace8da64278fc3f6592024cfce7f960e/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 86626d411db77bb9a122af4385a145a0919e2e5c

@@ -11,18 +11,382 @@

 ([2.3.0](https://github.com/bytedance/deer-flow/milestone/4)).
 
 ### Added
+- **sandbox:** OpenSandbox accepts `overflow_policy: reject`, turning `replicas` into a
+  process-local hard cap. The default `wait` keeps the legacy soft cap, which can exceed a
+  namespace ResourceQuota because multi-process discovery is not implemented; with `reject` the
+  provider counts active sandboxes, the warm pool and in-flight create reservations, and a full
+  pool with no warm sandbox to evict raises `SandboxCapacityExceededError` before calling the SDK,
+  with a 30-second retry hint. Failed creates release their reservations. `burst` remains E2B-only:
+  OpenSandbox logs a warning and keeps the soft cap. Protect a quota only when one Gateway process
+  owns the provider and `replicas` fits its capacity.
+  ([#8639])
+
+- **sandbox:** The AIO Kubernetes provisioner sizes each new sandbox Pod's container from
+  configurable resources instead of the hard-coded `cpu` 100m/1000m, `memory` 256Mi/1Gi and
+  `ephemeral-storage` 500Mi/500Mi. Set `provisioner.sandboxResources` in Helm values (unknown
+  resource names are rejected at chart render time) or the `SANDBOX_CPU_REQUEST`/`SANDBOX_CPU_LIMIT`,
+  `SANDBOX_MEMORY_REQUEST`/`SANDBOX_MEMORY_LIMIT` and
+  `SANDBOX_EPHEMERAL_STORAGE_REQUEST`/`SANDBOX_EPHEMERAL_STORAGE_LIMIT` environment variables on a
+  standalone provisioner; startup validates each quantity and rejects a request above its limit.
+  The separate `provisioner.resources` Helm value continues to size the provisioner container
+  itself. ([#8575])
+
+- **coordination:** Coordinator tasks decompose atomically. Creating a task with
+  `"coordinator": true` starts a planning run on the default model with two tools — `inspect_task`
+  reads the root and recent child statuses, `submit_task_decision` commits up to eight child tasks
+  in dependency order — applies the configured PII redaction to user text before each model call,
+  and retries a planning step once after a transient provider error or malformed tool call. The
+  Gateway binds an accepted decision to the planner's run, the root revision and the covered input
+  sequence under the same tree lock cancellation uses, records the child IDs and worker assignments
+  together (a retry reuses them, a changed decision conflicts), admits a queued child when its
+  prerequisites succeed, freezes the visible prerequisite reply text into the dependent worker's
+  input, and settles the dependents of an unsuccessful prerequisite as failed. Planned children
+  inherit the root's saved run settings and share its revocable authorization; after a restart the
+  Gateway continues from the saved decision or retries a planner interrupted before it committed
+  (migration 0061). ([#8558])
+
+- **vefaas-sandbox:** Opt-in lifecycle controls: boot from a base `snapshot_id`, pause idle
+  sandboxes (`pause_on_idle`, `auto_pause`) with automatic resume discovery, create and restore
+  thread-scoped snapshots on idle (`snapshot_on_idle`, `snapshot_type`, `snapshot_retention_days`,
+  `max_snapshots_per_sandbox`) with retention pruning, and asynchronous image precache
+  (`precache_images`, `precache_on_startup`). Speculative prewarm (`sandbox.prewarm: true`) now also
+  applies to the veFaaS provider, overlapping sandbox creation with the first model turn. Restoring
+  a snapshot preserves its workspace and outputs while refreshing `/mnt/skills` and host `uploads/`.
+  ([#8513])
+
+- **mcp:** `mcp_agent_auth` bindings can declare `grants: runtime`: `config.yaml` keeps only the
+  server, agent and OAuth client, and an administrator maintains the owners and approved definition
+  digests through `/api/mcp/agent-auth`, stored with the `agent_storage` backend
+  (`mcp_agent_grants`, migration 0062). Changes apply without a Gateway restart: run admission reads
+  the current grant and every protected call rechecks the owners, so removing an owner denies the
+  next call and removing a digest stops new runs while admitted runs keep their definition. A grant
+  records the agent, server, destination and OAuth client it was approved for and reports `approval`
+  as `current`, `stale`, `none`, `config` or `retired`; a grant that no longer matches admits nobody
+  and keeps its owners reserved until it is replaced or deleted, and a runtime binding without a
+  grant admits nobody. `grants: config` (the default) behaves as before. ([#8512])
+
 - **crawl4ai:** `web_fetch` accepts an optional `max_chars` output cap (default
   4096). A page cut at the cap ends with a note giving the kept and total
-  length. ([#8553](https://github.com/bytedance/deer-flow/pull/8553))
+  length. ([#8553])
+
+- **coordination:** Worker task creation accepts an optional `run` object with `recursion_limit`,
+  `thinking_enabled` and `is_plan_mode`, persisted on the task (migration 0060,
+  `coord_tasks.run_settings`) and applied to every admitted run, including follow-ups, approval
+  responses and restart recovery, instead of the fixed `subagent_enabled: true` context. Each
+  admission caps a requested recursion limit at the Gateway's current `max_recursion_limit`; the
+  task view shows the settings in `task.run_settings`, and reusing a create request ID with changed
+  settings returns HTTP 409. ([#8540])
+
+- **sandbox:** New BytePlus veFaaS cloud sandbox provider. Each thread sandbox runs on
+  BytePlus Function Service Cloud Sandbox: the OpenAPI v4 control plane is signed with
+  SigV4 directly over `httpx` (no cloud SDK dependency) and the data plane reuses
+  `AioSandbox` over the Sandbox App's unified access domain. The provider advertises
+  per-agent skill isolation with staged `tar.gz` skill projections, supports optional
+  scope-scoped TOS mounts or automatic output mirroring on release, and verifies
+  bootstrap before adopting a recycled instance so a teardown still in progress is
+  never handed out. Configure under `sandbox.vefaas`; see the provider README.
+  ([#8449])
+
+- **subagents:** New read-only operator script `backend/scripts/subagent_history_inventory.py`
+  inventories a parent thread's child `task()` checkpoint histories in the file-backed SQLite
+  database: per `checkpoint_ns` execution and parent run identity plus checkpoint and write row
+  counts, read in one SQLite snapshot so a concurrent WAL commit cannot split it and without loading
+  payloads. Documented in the subagents guide under "Inspect one thread's child history".
+  ([#8520])
+
+- **auth:** Personal access tokens gain `agents:read`/`agents:write` on `/api/agents`, PAT-only
+  `schedules:read`/`schedules:write` on the `/api/scheduled-tasks` subtree, and
+  `subagents:read`/`subagents:write` on `/api/subagents`, so a deploy pipeline can manage agent,
+  schedule and managed-subagent configuration without a password session. `GET /api/v1/auth/me`
+  admits any PAT so automation can confirm its account. Scheduled-task routes keep their
+  `threads:*`/`runs:create` checks, and managed-subagent writes admit only an admin's token holding
+  `subagents:write`; every other admin route stays PAT-denied. ([#8514])
+
+- **task-continuity:** `history_search` accepts `order: "latest"` to search newest
+  first: active messages from newest to oldest, then archived sources from the newest
+  reachable batches in checkpoint order. The default relevance ranking could bury a
+  recent correction behind older drafts and push it past the eight-result limit;
+  `order` defaults to `"relevance"` and existing calls are unchanged. ([#8506])
+
+- **coordination:** Managed tasks recover across Gateway restarts and authorization changes. Dispatch
+  saves a task-scoped Worker grant (expiring after 24 hours) that the Gateway revalidates against the
+  owner's account, session and permissions on each host operation, and can mint a grant for an
+  authenticated IM adapter from the sender's channel connection. On startup and periodically the
+  Gateway reconciles open tasks: it observes live Runs, records results from committed terminal
... [DIFF_PREVIEW_TRUNCATED]
```

</details>
