# MoonshotAI/kimi-code · docs/en/guides/migration.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [MoonshotAI/kimi-code](https://github.com/MoonshotAI/kimi-code) |
| 来源文件 | [docs/en/guides/migration.md](https://github.com/MoonshotAI/kimi-code/blob/fb475a228d6f83b333fd29678214f2ecd5136bb2/docs/en/guides/migration.md) |
| 来源版本 | `fb475a228d6f83b333fd29678214f2ecd5136bb2` |
| 来源目录 Tree | `8187e3bf2e422f5d03de82859c74f5f84eb24701` |
| 来源内容 Blob | `a02b1efe848bbff488f5f48ae7e27f6561f15f5a` |
| 摄取时间 | `2026-12-28T01:57:44.453828+00:00` |
| 归属层 | `complex-agent-systems` |
| 科研内容核验 | `NOT_ASSESSED` |
| 记忆实体 | `external_doc_moonshotai_kimi_code_docs_en_guides_migration_md` |

## 本次变化

- 新增行数 `14`.
- 删除行数 `2`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Migrating from kimi-cli
- What's new
- How to migrate
- What happens during migration

<details>
<summary>展开完整外部原文</summary>

# Migrating from kimi-cli

::: info
Kimi Code CLI has gone through a major version upgrade — moving from Python/uv to Node.js, bringing a simpler install experience, faster startup, and a redesigned terminal UI. The legacy version will gradually be phased out, so we recommend upgrading as soon as possible.
:::

If you are migrating from the legacy version, follow the steps below — a single command migrates your config, MCP servers, and session history to the new version.

## What's new

- **No more Python / uv**: Rebuilt on Node.js — no Python environment needed, simpler to install
- **Native binary, works out of the box**: Faster startup, lighter footprint
- **Redesigned terminal UI**: Smoother, more responsive experience
- **Full data migration**: Config, MCP servers, and session history all carry over seamlessly

## How to migrate

If `kimi --version` still shows the Python version after installing with npm, [repair the npm command](./getting-started.md#check-the-npm-command) first. Switching launchers leaves your configuration and sessions in place. There are two ways to migrate the data.

::: warning
**Before importing sessions again**, copy your [session directory](../configuration/data-locations.md) (by default, `~/.kimi-code/sessions/`) to a separate location. If a session’s state file (`state.json`) is missing, damaged, or unreadable, versions 2.11.0 and 2.11.1 can overwrite messages added after the first import and still report success.

To skip chat sessions, choose **Config only**.
:::

The **first time you run `kimi`** after installing kimi-code, it automatically checks whether kimi-cli data exists under `~/.kimi/`. If it finds any, a migration prompt appears, and you can choose to migrate now, do it later, or never be asked again.

You can also start migration manually.

```sh
kimi migrate
```

You can choose whether to migrate chat sessions as well. If you don't need the history yet, pick **Config only**; otherwise pick **Config + N sessions** to bring everything across in one go. A summary is printed at the end.

## What happens during migration

**What gets migrated**: configuration (`config.toml`), MCP server configuration, input history, and whichever chat sessions you chose to migrate.

**What does not get migrated**: OAuth login credentials and MCP service authorizations are not copied, so you will need to run `/login` again and re-authorize MCP servers after migrating. Legacy [`[experimental]`](../configuration/config-files.md#experimental) flags in `config.toml` and kimi-cli plugins are also not migrated; configure current experimental features in `~/.kimi-code/config.toml` or with `/lab` after migrating.

::: tip
Migration **never modifies or deletes** any of the old data under `~/.kimi/`. Keeping the launcher does not restore features disabled in the retired Python CLI. Kimi Code skips sessions it can identify as already imported.
:::

If the CLI skips a session because the destination is occupied, it keeps the existing session. Messages you added in Kimi Code after the first import are absent from the Python copy. **Keep the existing folder.**

Open the latest CLI migration report (by default, `~/.kimi-code/migration-report.json`). Under `summary.sessions.sessionsConflicts`, find the session’s `targetPath` and back up that entire folder. Check file permissions. If `state.json` is missing or damaged, restore it from a backup of the same session if available. Run `kimi migrate` again once you have resolved the conflict.

**If migration reports success but newer messages are missing**, stop reimporting and check the full session backup you made before the reimport. Restoring `state.json` alone cannot recover overwritten messages.

After migration, sessions imported from kimi-cli are tagged with `[imported]` in the session picker so you can tell them apart from new ones.

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ a02b1efe848bbff488f5f48ae7e27f6561f15f5a

@@ -17,9 +17,15 @@

 
 If `kimi --version` still shows the Python version after installing with npm, [repair the npm command](./getting-started.md#check-the-npm-command) first. Switching launchers leaves your configuration and sessions in place. There are two ways to migrate the data.
 
+::: warning
+**Before importing sessions again**, copy your [session directory](../configuration/data-locations.md) (by default, `~/.kimi-code/sessions/`) to a separate location. If a session’s state file (`state.json`) is missing, damaged, or unreadable, versions 2.11.0 and 2.11.1 can overwrite messages added after the first import and still report success.
+
+To skip chat sessions, choose **Config only**.
+:::
+
 The **first time you run `kimi`** after installing kimi-code, it automatically checks whether kimi-cli data exists under `~/.kimi/`. If it finds any, a migration prompt appears, and you can choose to migrate now, do it later, or never be asked again.
 
-You can also **run it manually at any time**:
+You can also start migration manually.
 
 ```sh
 kimi migrate
@@ -34,7 +40,13 @@

 **What does not get migrated**: OAuth login credentials and MCP service authorizations are not copied, so you will need to run `/login` again and re-authorize MCP servers after migrating. Legacy [`[experimental]`](../configuration/config-files.md#experimental) flags in `config.toml` and kimi-cli plugins are also not migrated; configure current experimental features in `~/.kimi-code/config.toml` or with `/lab` after migrating.
 
 ::: tip
-Migration **never modifies or deletes** any of the old data under `~/.kimi/`. Keeping the launcher does not restore features disabled in the retired Python CLI. Migration can also be run repeatedly — sessions that have already been migrated are not imported again.
+Migration **never modifies or deletes** any of the old data under `~/.kimi/`. Keeping the launcher does not restore features disabled in the retired Python CLI. Kimi Code skips sessions it can identify as already imported.
 :::
 
+If the CLI skips a session because the destination is occupied, it keeps the existing session. Messages you added in Kimi Code after the first import are absent from the Python copy. **Keep the existing folder.**
+
+Open the latest CLI migration report (by default, `~/.kimi-code/migration-report.json`). Under `summary.sessions.sessionsConflicts`, find the session’s `targetPath` and back up that entire folder. Check file permissions. If `state.json` is missing or damaged, restore it from a backup of the same session if available. Run `kimi migrate` again once you have resolved the conflict.
+
+**If migration reports success but newer messages are missing**, stop reimporting and check the full session backup you made before the reimport. Restoring `state.json` alone cannot recover overwritten messages.
+
 After migration, sessions imported from kimi-cli are tagged with `[imported]` in the session picker so you can tell them apart from new ones.
```

</details>
