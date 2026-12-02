# MoonshotAI/kimi-code · docs/en/customization/mcp.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [MoonshotAI/kimi-code](https://github.com/MoonshotAI/kimi-code) |
| 来源文件 | [docs/en/customization/mcp.md](https://github.com/MoonshotAI/kimi-code/blob/b3747d026d16f0708f2dd2008d864272b4c4f4bd/docs/en/customization/mcp.md) |
| 来源版本 | `b3747d026d16f0708f2dd2008d864272b4c4f4bd` |
| 来源目录 Tree | `2b962a0f40aa081a944641a6a47ed91002baee02` |
| 来源内容 Blob | `d9d01c3ceb93d01267682b0fce9d42cf2199016f` |
| 摄取时间 | `2026-12-01T10:26:14.757532+00:00` |
| 归属层 | `complex-agent-systems` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_moonshotai_kimi_code_docs_en_customization_mcp_md` |

## 本次变化

- 新增行数 `122`.
- 删除行数 `83`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- Model Context Protocol
- Connection methods
- Configuration
- Authentication and OAuth
- Workspace trust
- Connection, timeouts, and reconnection
- Running stdio servers in a remote environment
- Environment variables for remote stdio servers
- Loading tools on demand
- Changing how tools load
- Tool schema updates
- Tool naming and permissions
- Tool results and attachments
- Text and structured data
- Media and file attachments
- Oversized output and errors
- Security
- Next steps

<details>
<summary>展开完整外部原文</summary>

# Model Context Protocol

[Model Context Protocol (MCP)](https://modelcontextprotocol.io/) is an open protocol that lets models safely call external tools, such as reading GitHub issues, querying databases, or operating the local file system. Kimi Code CLI acts as an MCP client to connect these servers and makes their tools available to the agent alongside built-in tools.

To connect an MCP server, choose a connection method and add it to `mcp.json`, or run `/mcp-config` in the TUI. Tools load on demand by default to save context; session startup waits at most 2 seconds for initial tool discovery while slower servers keep connecting in the background.

## Connection methods

Choose a connection method based on how the server runs; prefer HTTP or stdio for new setups:

- **stdio**: The CLI starts the server as a child process and communicates over standard input/output, suitable for local command-line tools. It runs locally by default; set [`environment_id`](#running-stdio-servers-in-a-remote-environment) to start it in a [remote environment](../guides/remote-environment.md).
- **HTTP**: The CLI connects to a running HTTP endpoint, suitable for remote services or persistent processes.
- **SSE**: Connects to a legacy HTTP+SSE endpoint (Server-Sent Events). Set `transport: "sse"` explicitly only when a service still exposes SSE alone.

## Configuration

Configuration has two levels, and a project-level entry overrides a user-level entry with the same name:

- **User level**: `~/.kimi-code/mcp.json`, shared across projects, or `$KIMI_CODE_HOME/mcp.json` when `KIMI_CODE_HOME` is set.
- **Project level**: `.kimi-code/mcp.json` at the repository root, effective only for that repository. Starting in a subdirectory still reads the repository-root file, and each worktree reads its own.

Run `/mcp-config` in the TUI to add, edit, or remove servers interactively, and `/mcp` to check connection status. Merging and lifecycle rules:

- **Partial overrides**: A project-level entry without connection fields such as `command`, `url`, or `transport` may set only `enabled`, `deferred`, `enabledTools`, or `disabledTools` to reuse a same-named user-level server's connection settings and adjust it per project; for example, `{ "enabled": false }` disables that server for the current project. Adding credential fields such as `env` or `headers` to a partial entry is also rejected as invalid configuration.
- **Connection sharing**: Disabled servers and lower-priority servers shadowed by a same-named higher-priority entry never start a process or connect. Sessions in the same project share underlying MCP connections, and a shared connection closes only after the last session using it exits.
- **Editing `mcp.json` or installing a new plugin**: applies only to sessions created later.

- **Editing `mcp.json` or installing a new plugin**: applies only to sessions created later.
- **Deleting a server**: does not interrupt open sessions; its tools stay visible but calls fail with a removal notice, `/mcp` shows `removed`, and new sessions do not register it.
- **Managing in `/plugins`**: disabling or removing a server makes calls in open sessions fail immediately; adding or enabling one connects it to open sessions right away.

Example `mcp.json`:

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/tmp"]
    },
    "linear": {
      "url": "https://mcp.linear.app/mcp"
    },
    "legacy-events": {
      "transport": "sse",
      "url": "https://mcp.example.com/sse"
    }
  }
}
```

Entries with `command` are stdio servers; entries with `url` and no `transport` are HTTP servers; SSE servers require `transport: "sse"`.

Optional fields:

| Field | Type | Applies to | Description |
| --- | --- | --- | --- |
| `env` | `Record<string, string>` | stdio | Environment variables injected into the child process |
| `environment_id` | `string` | stdio | Id of the [remote environment](../guides/remote-environment.md) that starts the server; defaults to `local` |
| `cwd` | `string` | stdio | Working directory for the child process |
| `headers` | `Record<string, string>` | HTTP, SSE | Static request headers appended to every request |
| `bearerTokenEnvVar` | `string` | HTTP, SSE | Name of an environment variable containing a bearer token |
| `enabled` | `boolean` | All | Set to `false` to disable this server |
| `deferred` | `boolean` | All | Set to `false` to put tools directly into the top-level list; defaults to global `default_deferred` (load on demand). See [Loading tools on demand](#loading-tools-on-demand) |
| `startupTimeoutMs` | `number` | All | Connection timeout from `1` to `2147483647` ms; default `30000` |
| `toolTimeoutMs` | `number` | All | Single tool-call timeout from `1` to `2147483647` ms |
| `enabledTools` | `string[]` | All | Tool allowlist |
| `disabledTools` | `string[]` | All | Tool blocklist |

Plugins can also declare MCP servers in their manifest, enabled by default. See [Plugins](./plugins.md#mcp-servers-in-plugins).

::: warning Note
stdio entries in a project-level `.kimi-code/mcp.json` execute commands when a session starts. Only enable them in repositories you trust.
:::

### Authentication and OAuth

Pass static credentials with `headers` or `bearerTokenEnvVar`. For OAuth, run `/mcp-config login <server-name>` to authorize in the browser.

After you approve an MCP authentication tool call in chat, you still need to confirm access on the provider's website: the desktop app opens your system browser, and the web UI shows an **Open authorization page** button in the chat card. If the browser does not open or you close the tab, click the same button to continue without resending the message.

## Workspace trust

Because a project-level `mcp.json` can run local commands, Kimi Code enables it only in trusted workspaces:

- **Interactive sessions**: When Kimi Code finds MCP servers in an untrusted project, the terminal lists each server's transport and launch target. Review the command, arguments, or remote URL and choose `Trust and continue` to enable them, or `Exit` to quit without enabling them.
- **Headless runs**: Commands such as `kimi -p` in CI cannot show a prompt, so project-level servers stay disabled in untrusted workspaces. Set [`KIMI_CODE_TRUST_WORKSPACE`](../configuration/env-vars.md#runtime-switches) to `1` to trust the current process, or set [`[workspace] require_trust = false`](../configuration/config-files.md#workspace-trust) in `config.toml` to disable the check globally only when every workspace is trusted.

## Connection, timeouts, and reconnection

Slow startups and temporary drops do not block conversation: initial discovery has a wait cap, and dropped connections retry automatically. Adjust runtime settings in `config.toml` or environment variables:

| Behavior | `[mcp]` field / environment variable | Default |
| --- | --- | --- |
| Initial discovery wait cap | `startup_wait_ms` / `KIMI_MCP_STARTUP_WAIT_MS` | `2000` ms; `0` skips waiting |
| Connection timeout | `startup_timeout_ms` / `KIMI_MCP_STARTUP_TIMEOUT_MS` | `30000` ms |
| Single tool-call timeout | `tool_timeout_ms` / `KIMI_MCP_TOOL_TIMEOUT_MS` | Per-server `toolTimeoutMs` |
| First reconnect delay | `reconnect_initial_delay_ms` / `KIMI_MCP_RECONNECT_INITIAL_DELAY_MS` | `5000` ms |
| Maximum reconnect delay | `reconnect_max_delay_ms` / `KIMI_MCP_RECONNECT_MAX_DELAY_MS` | `300000` ms |

Timeout precedence is: server field > environment variable > `config.toml` > built-in default. See [Configuration files](../configuration/config-files.md#mcp).

**Startup waiting**: When the wait cap is reached, the session freezes its tool baseline with the tools already available and starts the conversation. Servers still starting keep connecting in the background up to their `startupTimeoutMs` before timing out. Once a slow server connects, its tools are announced in a reminder: models with dynamic tool loading can load and call them in subsequent steps, while models without dynamic tool loading do not receive them in the top-level tool list for the current session. Increase `[mcp] startup_wait_ms` if those models need a slow server's tools from the first request.

**Automatic reconnection**: HTTP and SSE servers that fail at startup, as well as any server whose established connection drops unexpectedly, reconnect with exponential backoff up to the maximum delay. A stdio server that fails its initial startup stays `failed` because each attempt spawns a new child process; fix the issue and reconnect it manually from `/mcp`. Permanent failures such as an unknown command, invalid configuration, or rejected static credentials are never retried.

## Running stdio servers in a remote environment

stdio servers run locally by default, even when the session is bound to a remote environment. Setting `environment_id` on a server entry starts it inside the named [remote environment](../guides/remote-environment.md), so its process, working directory, and file access all live on the target machine.

First declare the environment in `config.toml`:

```toml
[environments.dev-box]
type = "ssh"
host = "dev-box"
defaultCwd = "/srv/work"
```

Then reference its id in `mcp.json`:

```json
{
  "mcpServers": {
    "remote-fs": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/srv/data"],
      "environment_id": "dev-box"
    }
  }
}
```

`environment_id` defaults to `local` and does not follow the session's environment binding; servers without this field still run locally. A cold environment connects on demand when the server starts. See [Declare Docker and custom-command environments](../guides/remote-environment.md#declare-docker-and-custom-command-environments).

### Environment variables for remote stdio servers

A remote server inherits `PATH`, `HOME`, and other base variables from the target environment, so local paths never leak into the remote process. The CLI sends only the literal key-value pairs in `env`, and the target resolves everything else:

```json
{
  "mcpServers": {
    "remote-db": {
      "command": "db-mcp-server",
      "environment_id": "dev-box",
      "env": { "LOG_LEVEL": "debug" }
    }
  }
}
```

## Loading tools on demand

To save context, every MCP server's tools load on demand by default: the model sees tool names first and loads full schemas through the built-in `select_tools` tool only when needed.

- **Prerequisite**: The current model must declare the `dynamically_loaded_tools` capability. Official models declare it automatically; for other models, add it to `capabilities` in `config.toml` — see [Configuration files](../configuration/config-files.md#models).
- **Tool disclosure**: Models with dynamic loading receive initially deferred tool names in a reminder, and tools from servers that finish connecting after startup as well as later additions and removals are announced as deltas. Duplicate declarations prefer the top-level list.
- **Frozen baseline**: Models without dynamic loading freeze their top-level tool list when initial discovery ends and receive all baseline MCP tools as ordinary inline declarations. Tools discovered after the baseline freezes, whether from a server that connects after `startup_wait_ms` or from a `tools/list_changed` notification on a connected server, are only announced in a reminder and are not added to the top-level list so the prompt cache prefix stays intact. Start a new session or increase `[mcp] startup_wait_ms` to call them directly on these models.

### Changing how tools load

To keep tools in the top-level list, disable deferred loading per server or globally:

- **Single server**: Set `"deferred": false` in `mcp.json`.
- **Global default**: Set `default_deferred = false` under `[mcp]` in `config.toml` — see [Configuration files](../configuration/config-files.md#mcp).

The server field always overrides the global default, and authentication tools exposed before OAuth completes follow the same field. The setting is captured when a server connects, so reconnect the server or restart the process after changing it.

```json
{
  "mcpServers": {
    "github": {
      "url": "https://mcp.example.com/mcp",
      "deferred": false
    }
  }
}
```

### Tool schema updates

When a deferred tool's schema changes under the same name, one announcement removes the old version and adds the new one. The model must call `select_tools` again to load the current schema before calling that tool; earlier calls are rejected with guidance to reselect. Requests send the old declaration, an unload message, and the new declaration in order so duplicate declarations do not fail. Top-level inline tools with the same name stay pinned to their original schema for the current session and do not trigger a reload.

## Tool naming and permissions

MCP tools are named `mcp__<server>__<tool>`, for example `mcp__github__create_issue`. Permission rules match tool names and support `*` and `**` wildcards, so `mcp__github__*` matches every tool on that server; tool arguments are not matched.

Calls that match no permission rule trigger an approval request; choosing "Approve for this session" allows later calls of the same kind in that session. You can also pre-configure permanent rules in `[[permission.rules]]` in `config.toml`:

```toml
[[permission.rules]]
decision = "allow"
pattern = "mcp__github__*"

[[permission.rules]]
decision = "deny"
pattern = "mcp__filesystem__write_file"
```

For the full syntax, see [Configuration files](../configuration/config-files.md#permission).

## Tool results and attachments

MCP tool results follow three rules: **text and structured data** go directly to the model, **media and file attachments** keep their originals for on-demand reading, and **oversized output and errors** use file offloading and explicit error reporting so nothing is silently lost.

### Text and structured data

- **Full delivery**: Both text `content` and structured `structuredContent` are provided to the agent.
- **Automatic deduplication**: The structured copy is omitted only when a text block already contains the exact same complete JSON value; text summaries and media never replace structured records.

### Media and file attachments

- **Originals preserved**: Attachments that cannot be delivered directly due to format or size limits are saved to the session's media storage. Embedded image, audio, and video originals are kept even when delivered unchanged, so later provider conversion or history reduction cannot lose them, and they are not evicted by the image cache.
- **How they are read**: Originals have absolute paths and stable `kimi-file://` references. The agent passes a reference as `path` to `Read` or `ReadMediaFile` without needing workspace filesystem access, and pagination and forked sessions keep the reference valid.
- **Format handling**: Text attachments such as CSV, HTML, JSON, and plain SVG use readable extensions; for binary formats `Read` cannot open, the error includes a server-local path when available for external converters that can access that filesystem.
- **Image reuse**: For providers that support image uploads and file references, later model requests reuse a newly returned MCP image after its first upload.

### Oversized output and errors

- **Large lists offloaded to files**: Attachment paths and compression notes count toward the tool-output budget. Very long lists are saved to a text file, and a `kimi-file://` pointer remains visible for `Read` pagination even when the accompanying text is truncated.
- **Cancellation and failures**: Canceling a tool call stops further attachment processing and signals active writes to stop; if decoding or saving fails, the result states clearly that the original could not be preserved while keeping other usable output.
- **Resource links**: Returned remote resource links are not downloaded automatically.

## Security

- Only connect servers from trusted sources.
- Check that tool names and arguments look reasonable in approval requests.
- Keep manual approval for high-risk tools such as file writes and command execution; avoid allowing all tools with `mcp__*`.

::: warning Note
In [Ask When Needed mode](../guides/interaction.md#the-three-permission-modes), MCP tool calls are automatically approved. Only use this mode when you fully trust the connected MCP servers.
:::

## Next steps

- [Plugins](./plugins.md) — Declare MCP servers in a plugin manifest to package and distribute them together
- [Configuration files](../configuration/config-files.md#permission) — Full field reference for permission rules

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ d9d01c3ceb93d01267682b0fce9d42cf2199016f

@@ -1,43 +1,35 @@

 # Model Context Protocol
 
-[Model Context Protocol (MCP)](https://modelcontextprotocol.io/) is an open protocol that lets models safely call tools exposed by external processes or services: reading GitHub issues, querying databases, or operating the local file system. Kimi Code CLI acts as an MCP client to connect these external tools and exposes them to the Agent alongside built-in tools (`Read`, `Bash`, `Grep`, etc.) with no behavioral difference.
-
-MCP tool results can include text (`content`) and structured data (`structuredContent`). Kimi Code CLI makes both available to the agent and omits the structured copy only when it can confirm that a text block already contains the same complete JSON value. Text summaries and media do not replace structured records.
-
-Kimi Code CLI preserves embedded MCP attachments that cannot be delivered directly because of format or size limits. Embedded images, audio, and video are saved even when they can be delivered unchanged, because provider conversion or later history reduction may omit them. Session-attachment readers remain available without workspace filesystem access when the model supports the corresponding content. Originals are retained in the session's media storage instead of an evictable image cache. Saved originals, including images preserved during compression, have absolute paths and stable `kimi-file://` references. Pass a reference as the `path` to `Read` or `ReadMediaFile`; bytes are read from the current session's storage even when the workspace environment cannot access it. Pagination keeps the reference, including after a fork. For binary formats that `Read` cannot open, its error includes a server-local path when available; an external converter must have access to that filesystem. Text attachments such as CSV, HTML, JSON, and plain SVG use readable extensions.
-
-For providers that support image uploads and file references, later model requests can reuse a new MCP tool image after its first upload.
-
-Attachment paths and compression details share the tool-output budget. Large lists are saved to a text file, with a short pointer that remains visible when accompanying text is shortened; the agent can pass the list’s `kimi-file://` reference to `Read` and page through it. Canceling the tool stops subsequent attachment processing and signals active writes. If decoding or saving fails, the result explicitly reports that the original could not be preserved while retaining other usable output. Resource links are not automatically downloaded.
-
-## Connection Methods
-
-Kimi Code CLI supports three MCP server connection methods:
-
-- **stdio**: The CLI starts the MCP server as a child process and communicates via standard input/output. Suitable for command-line tools. By default the server runs on the machine running Kimi Code; setting [`environment_id`](#running-stdio-servers-in-a-remote-environment) starts it inside a [remote environment](../guides/remote-environment.md) instead.
-- **HTTP**: The CLI connects to an already-running HTTP endpoint. Suitable for remote services or processes that need to run persistently.
-- **SSE**: The CLI connects to a legacy HTTP+SSE endpoint (Server-Sent Events, a streaming HTTP mechanism). Prefer HTTP for new MCP servers, but use `transport: "sse"` when a service still exposes only the older SSE transport.
+[Model Context Protocol (MCP)](https://modelcontextprotocol.io/) is an open protocol that lets models safely call external tools, such as reading GitHub issues, querying databases, or operating the local file system. Kimi Code CLI acts as an MCP client to connect these servers and makes their tools available to the agent alongside built-in tools.
+
+To connect an MCP server, choose a connection method and add it to `mcp.json`, or run `/mcp-config` in the TUI. Tools load on demand by default to save context; session startup waits at most 2 seconds for initial tool discovery while slower servers keep connecting in the background.
+
+## Connection methods
+
+Choose a connection method based on how the server runs; prefer HTTP or stdio for new setups:
+
+- **stdio**: The CLI starts the server as a child process and communicates over standard input/output, suitable for local command-line tools. It runs locally by default; set [`environment_id`](#running-stdio-servers-in-a-remote-environment) to start it in a [remote environment](../guides/remote-environment.md).
+- **HTTP**: The CLI connects to a running HTTP endpoint, suitable for remote services or persistent processes.
+- **SSE**: Connects to a legacy HTTP+SSE endpoint (Server-Sent Events). Set `transport: "sse"` explicitly only when a service still exposes SSE alone.
 
 ## Configuration
 
-MCP server configuration is written in `mcp.json`, at two levels:
-
-- **User level**: `~/.kimi-code/mcp.json` (or `$KIMI_CODE_HOME/mcp.json`), shared across projects
-- **Project level**: `.kimi-code/mcp.json` at the project root, effective only for the current repository. In a subdirectory of a Git repository this is the file at the repository root, and each worktree uses its own
-
-Entries with the same name: the project-level entry takes precedence and overrides the user-level entry. A project-level entry without `transport` may set only `enabled`, `deferred`, `enabledTools`, or `disabledTools` to adjust or disable a same-named user-level server without repeating its connection settings; for example, `{ "enabled": false }` disables that server for the current project. Including any connection or credential field (such as `command`, `url`, `env`, or `headers`) in such a partial entry is rejected as invalid configuration.
-
-Disabled servers and lower-priority servers shadowed by a same-named higher-priority entry never start a process or connect. Sessions in the same project share underlying MCP connections, and a shared connection closes only after the last session using it exits.
-
-Run `/mcp-config` in the TUI to interactively add, edit, or delete servers without manually editing the JSON file. Run `/mcp` to view the connection status of all current servers.
-
-Deleting a server from the configuration does not interrupt open sessions: the server stays listed in `/mcp` as `removed`, its tools remain visible there, and calls to them fail with a removal notice, while new sessions do not register the tools at all. Conversely, a server added mid-session by editing `mcp.json` or installing a plugin is not registered in already-open sessions; it only joins sessions created later.
-
-When Kimi Code finds project-level MCP servers in an untrusted project, it shows each server's transport and launch target in the trust prompt. Review the listed command and arguments or remote URL, then choose `Trust and continue` to enable them, or `Exit` to quit without enabling them.
-
-Headless runs (for example `kimi -p` in CI) cannot show the trust prompt, so project-level MCP servers stay disabled there unless the workspace is already trusted. Set [`KIMI_CODE_TRUST_WORKSPACE`](../configuration/env-vars.md#runtime-switches) to `1` to trust the workspace for that process. To disable workspace trust globally and load project-level MCP servers without confirmation, set [`[workspace] require_trust = false`](../configuration/config-files.md#workspace-trust) in `config.toml`; use that setting only when every workspace is already trusted.
-
-Structure of `mcp.json`:
+Configuration has two levels, and a project-level entry overrides a user-level entry with the same name:
+
+- **User level**: `~/.kimi-code/mcp.json`, shared across projects, or `$KIMI_CODE_HOME/mcp.json` when `KIMI_CODE_HOME` is set.
+- **Project level**: `.kimi-code/mcp.json` at the repository root, effective only for that repository. Starting in a subdirectory still reads the repository-root file, and each worktree reads its own.
+
+Run `/mcp-config` in the TUI to add, edit, or remove servers interactively, and `/mcp` to check connection status. Merging and lifecycle rules:
+
+- **Partial overrides**: A project-level entry without connection fields such as `command`, `url`, or `transport` may set only `enabled`, `deferred`, `enabledTools`, or `disabledTools` to reuse a same-named user-level server's connection settings and adjust it per project; for example, `{ "enabled": false }` disables that server for the current project. Adding credential fields such as `env` or `headers` to a partial entry is also rejected as invalid configuration.
+- **Connection sharing**: Disabled servers and lower-priority servers shadowed by a same-named higher-priority entry never start a process or connect. Sessions in the same project share underlying MCP connections, and a shared connection closes only after the last session using it exits.
+- **Editing `mcp.json` or installing a new plugin**: applies only to sessions created later.
+
+- **Editing `mcp.json` or installing a new plugin**: applies only to sessions created later.
+- **Deleting a server**: does not interrupt open sessions; its tools stay visible but calls fail with a removal notice, `/mcp` shows `removed`, and new sessions do not register it.
+- **Managing in `/plugins`**: disabling or removing a server makes calls in open sessions fail immediately; adding or enabling one connects it to open sessions right away.
+
+Example `mcp.json`:
 
 ```json
 {
@@ -57,7 +49,7 @@

 }
 ```
 
-Entries with a `command` field are stdio servers; entries with a `url` field and no `transport` are HTTP servers. For legacy SSE servers, set `transport` to `"sse"` explicitly.
+Entries with `command` are stdio servers; entries with `url` and no `transport` are HTTP servers; SSE servers require `transport: "sse"`.
 
 Optional fields:
 
@@ -67,42 +59,66 @@

 | `environment_id` | `string` | stdio | Id of the [remote environment](../guides/remote-environment.md) that starts the server; defaults to `local` |
 | `cwd` | `string` | stdio | Working directory for the child process |
 | `headers` | `Record<string, string>` | HTTP, SSE | Static request headers appended to every request |
-| `bearerTokenEnvVar` | `string` | HTTP, SSE | Name of an environment variable that contains a bearer token |
+| `bearerTokenEnvVar` | `string` | HTTP, SSE | Name of an environment variable containing a bearer token |
 | `enabled` | `boolean` | All | Set to `false` to disable this server |
-| `deferred` | `boolean` | All | Set to `false` to put this server's tools directly into the model's top-level tool list. Defaults to the global `default_deferred` value (`true` when unset, i.e. load on demand). Prerequisites and behavior: [Loading tools on demand](#loading-tools-on-demand) |
-| `startupTimeoutMs` | `number` | All | Connection timeout from `1` to `2147483647` milliseconds; default `30000` |
-| `toolTimeoutMs` | `number` | All | Timeout from `1` to `2147483647` milliseconds for a single tool call |
+| `deferred` | `boolean` | All | Set to `false` to put tools directly into the top-level list; defaults to global `default_deferred` (load on demand). See [Loading tools on demand](#loading-tools-on-demand) |
+| `startupTimeoutMs` | `number` | All | Connection timeout from `1` to `2147483647` ms; default `30000` |
+| `toolTimeoutMs` | `number` | All | Single tool-call timeout from `1` to `2147483647` ms |
 | `enabledTools` | `string[]` | All | Tool allowlist |
 | `disabledTools` | `string[]` | All | Tool blocklist |
 
-You do not have to set the connection timeout or the single tool-call timeout per server: `[mcp] startup_timeout_ms` / `[mcp] tool_timeout_ms` in `config.toml` or the `KIMI_MCP_STARTUP_TIMEOUT_MS` / `KIMI_MCP_TOOL_TIMEOUT_MS` environment variables change the global defaults. Precedence is: per-server field > environment variable > `config.toml` > built-in default. See [Configuration files](../configuration/config-files.md#mcp).
-
-Session initialization waits at most `[mcp] startup_wait_ms` (default `2000` milliseconds, adjustable via `config.toml` or `KIMI_MCP_STARTUP_WAIT_MS`; `0` skips waiting) for initial MCP discovery, then freezes the session's tool baseline with the tools already available. Servers still starting keep connecting in the background up to their `startupTimeoutMs` (default 30 seconds) without being terminated at the 2-second mark. Once a slow server connects, its tools are announced to the model: models that support dynamic tool loading can load and call them in subsequent steps, while models without dynamic tool loading do not receive them in the top-level tool list for the current session. Increase `[mcp] startup_wait_ms` if those models need a slow server's tools from the first request.
-
-HTTP and SSE servers that fail to connect at startup, as well as any server whose established connection drops unexpectedly, reconnect automatically with exponential backoff (the wait between attempts doubles each time): the first retry happens after `[mcp] reconnect_initial_delay_ms` (default `5000`) and the wait never exceeds `[mcp] reconnect_max_delay_ms` (default `300000`), adjustable via `config.toml` or the `KIMI_MCP_RECONNECT_INITIAL_DELAY_MS` / `KIMI_MCP_RECONNECT_MAX_DELAY_MS` environment variables. A stdio server that fails its initial startup (including timing out) stays `failed` without background retries because each attempt starts a fresh child process; reconnect it manually from `/mcp` once the underlying issue is resolved. Permanent failures — an unknown command, an invalid configuration, or rejected static credentials — are never retried automatically.
-
-HTTP and SSE servers support providing static credentials via `headers` or `bearerTokenEnvVar`. When OAuth is needed, run `/mcp-config login <server-name>` to complete browser-based authorization.
-
-In a local chat, approving an MCP authentication tool lets the tool run; you still need to authorize access on the provider's website. The desktop app tries to open your browser. In the web UI, choose **Open authorization page** in the chat. If the browser does not open or you close the tab, use the same button to continue without sending another message.
-
-Plugins can also declare MCP servers in their manifest. Servers declared by a plugin are enabled by default and can be disabled or re-enabled in `/plugins`: disabling or removing one makes calls from open sessions fail with a removal notice, and adding or enabling a server connects it in open sessions right away. See [Plugins](./plugins.md#mcp-servers-in-plugins) for details.
+Plugins can also declare MCP servers in their manifest, enabled by default. See [Plugins](./plugins.md#mcp-servers-in-plugins).
 
 ::: warning Note
-stdio entries in a project-level `.kimi-code/mcp.json` execute commands when a session starts. Only enable these in repositories you trust.
+stdio entries in a project-level `.kimi-code/mcp.json` execute commands when a session starts. Only enable them in repositories you trust.
 :::
 
+### Authentication and OAuth
+
+Pass static credentials with `headers` or `bearerTokenEnvVar`. For OAuth, run `/mcp-config login <server-name>` to authorize in the browser.
+
+After you approve an MCP authentication tool call in chat, you still need to confirm access on the provider's website: the desktop app opens your system browser, and the web UI shows an **Open authorization page** button in the chat card. If the browser does not open or you close the tab, click the same button to continue without resending the message.
+
+## Workspace trust
+
+Because a project-level `mcp.json` can run local commands, Kimi Code enables it only in trusted workspaces:
+
+- **Interactive sessions**: When Kimi Code finds MCP servers in an untrusted project, the terminal lists each server's transport and launch target. Review the command, arguments, or remote URL and choose `Trust and continue` to enable them, or `Exit` to quit without enabling them.
+- **Headless runs**: Commands such as `kimi -p` in CI cannot show a prompt, so project-level servers stay disabled in untrusted workspaces. Set [`KIMI_CODE_TRUST_WORKSPACE`](../configuration/env-vars.md#runtime-switches) to `1` to trust the current process, or set [`[workspace] require_trust = false`](../configuration/config-files.md#workspace-trust) in `config.toml` to disable the check globally only when every workspace is trusted.
+
+## Connection, timeouts, and reconnection
+
+Slow startups and temporary drops do not block conversation: initial discovery has a wait cap, and dropped connections retry automatically. Adjust runtime settings in `config.toml` or environment variables:
+
+| Behavior | `[mcp]` field / environment variable | Default |
+| --- | --- | --- |
+| Initial discovery wait cap | `startup_wait_ms` / `KIMI_MCP_STARTUP_WAIT_MS` | `2000` ms; `0` skips waiting |
+| Connection timeout | `startup_timeout_ms` / `KIMI_MCP_STARTUP_TIMEOUT_MS` | `30000` ms |
+| Single tool-call timeout | `tool_timeout_ms` / `KIMI_MCP_TOOL_TIMEOUT_MS` | Per-server `toolTimeoutMs` |
+| First reconnect delay | `reconnect_initial_delay_ms` / `KIMI_MCP_RECONNECT_INITIAL_DELAY_MS` | `5000` ms |
+| Maximum reconnect delay | `reconnect_max_delay_ms` / `KIMI_MCP_RECONNECT_MAX_DELAY_MS` | `300000` ms |
+
+Timeout precedence is: server field > environment variable > `config.toml` > built-in default. See [Configuration files](../configuration/config-files.md#mcp).
+
+**Startup waiting**: When the wait cap is reached, the session freezes its tool baseline with the tools already available and starts the conversation. Servers still starting keep connecting in the background up to their `startupTimeoutMs` before timing out. Once a slow server connects, its tools are announced in a reminder: models with dynamic tool loading can load and call them in subsequent steps, while models without dynamic tool loading do not receive them in the top-level tool list for the current session. Increase `[mcp] startup_wait_ms` if those models need a slow server's tools from the first request.
+
+**Automatic reconnection**: HTTP and SSE servers that fail at startup, as well as any server whose established connection drops unexpectedly, reconnect with exponential backoff up to the maximum delay. A stdio server that fails its initial startup stays `failed` because each attempt spawns a new child process; fix the issue and reconnect it manually from `/mcp`. Permanent failures such as an unknown command, invalid configuration, or rejected static credentials are never retried.
+
 ## Running stdio servers in a remote environment
 
-A stdio server normally runs on the machine running Kimi Code, even for sessions bound to a remote environment. Setting `environment_id` on the server entry changes that: the CLI starts the server inside the named [remote environment](../guides/remote-environment.md), so the process, its working directory, and everything it touches live on the target.
+stdio servers run locally by default, even when the session is bound to a remote environment. Setting `environment_id` on a server entry starts it inside the named [remote environment](../guides/remote-environment.md), so its process, working directory, and file access all live on the target machine.
+
+First declare the environment in `config.toml`:
 
 ```toml
-# config.toml
 [environments.dev-box]
 type = "ssh"
 host = "dev-box"
 defaultCwd = "/srv/work"
 ```
 
+Then reference its id in `mcp.json`:
+
 ```json
 {
   "mcpServers": {
@@ -115,11 +131,11 @@

 }
 ```
 
-`environment_id` references an environment declared in `[environments]` in `config.toml` (see [Declare Docker and custom-command environments](../guides/remote-environment.md#declare-docker-and-custom-command-environments)). The field defaults to `local` and never follows the session's own environment binding: a session bound to `dev-box` still runs stdio servers without `environment_id` locally. A cold environment connects on demand when the server starts.
+`environment_id` defaults to `local` and does not follow the session's environment binding; servers without this field still run locally. A cold environment connects on demand when the server starts. See [Declare Docker and custom-command environments](../guides/remote-environment.md#declare-docker-and-custom-command-environments).
 
 ### Environment variables for remote stdio servers
 
-A remote stdio server inherits `PATH`, `HOME`, and the rest of its base environment from the target — not from your machine — so local paths never leak into a remote process. The CLI sends only the `env` overlay as literal values, and the target resolves everything else.
+A remote server inherits `PATH`, `HOME`, and other base variables from the target environment, so local paths never leak into the remote process. The CLI sends only the literal key-value pairs in `env`, and the target resolves everything else:
 
 ```json
 {
@@ -133,17 +149,22 @@

 }
 ```
 
-In this example the server receives `LOG_LEVEL=debug` from `env`; every other variable is resolved from the target's own environment.
-
 ## Loading tools on demand
 
-By default, every MCP server's tools are deferred: on models that support dynamic loading, their names are announced without occupying the top-level tool list until the model loads them. Marking a server as deferred controls how its schemas are disclosed. With dynamic loading, the ToolSelect resolver removes deferred entries from the resolved top-level tool list and turns the baseline deferred names into an initial reminder; later additions and removals — including tools from servers that finish connecting after session startup — are announced as deltas. The built-in `select_tools` tool loads selected schemas into system messages. Models without dynamic loading ignore the `deferred` distinction for the frozen session baseline and receive its MCP tools as ordinary inline declarations. Tools discovered after the baseline is frozen — whether from a server that finishes connecting after `startup_wait_ms` or from a `tools/list_changed` notification — are only announced in a reminder and are not added to the top-level tool list, so the prompt cache prefix stays intact; start a new session (or increase `[mcp] startup_wait_ms`) to call them directly on these models. The final encoder does not independently drop tools solely because of this flag; duplicate declarations prefer the top-level list.
-
-When a deferred tool is replaced by a newer schema with the same name, one announcement marks the old version as removed and the new version as added. The model must call `select_tools` again to load the current schema before calling that tool; calls made before this reload are rejected with guidance to reselect it. Kimi Chat Completions sends the old declaration, an unload message, and the new declaration in order so the backend does not receive an unresolved duplicate declaration. Same-name updates to inline tools remain pinned to the original schema for the current session and do not enter this reload flow.
-
-Loading tools on demand takes effect when the current model declares the `dynamically_loaded_tools` capability: official models declare it automatically; for other models, add it to `capabilities` in `config.toml` — see [Configuration files](../configuration/config-files.md#models).
-
-To put a specific server's tools directly into the top-level tool list (including tools discovered during initial session startup), set `deferred: false` on the server entry in `mcp.json`:
+To save context, every MCP server's tools load on demand by default: the model sees tool names first and loads full schemas through the built-in `select_tools` tool only when needed.
+
+- **Prerequisite**: The current model must declare the `dynamically_loaded_tools` capability. Official models declare it automatically; for other models, add it to `capabilities` in `config.toml` — see [Configuration files](../configuration/config-files.md#models).
+- **Tool disclosure**: Models with dynamic loading receive initially deferred tool names in a reminder, and tools from servers that finish connecting after startup as well as later additions and removals are announced as deltas. Duplicate declarations prefer the top-level list.
+- **Frozen baseline**: Models without dynamic loading freeze their top-level tool list when initial discovery ends and receive all baseline MCP tools as ordinary inline declarations. Tools discovered after the baseline freezes, whether from a server that connects after `startup_wait_ms` or from a `tools/list_changed` notification on a connected server, are only announced in a reminder and are not added to the top-level list so the prompt cache prefix stays intact. Start a new session or increase `[mcp] startup_wait_ms` to call them directly on these models.
+
+### Changing how tools load
+
+To keep tools in the top-level list, disable deferred loading per server or globally:
+
+- **Single server**: Set `"deferred": false` in `mcp.json`.
+- **Global default**: Set `default_deferred = false` under `[mcp]` in `config.toml` — see [Configuration files](../configuration/config-files.md#mcp).
+
+The server field always overrides the global default, and authentication tools exposed before OAuth completes follow the same field. The setting is captured when a server connects, so reconnect the server or restart the process after changing it.
 
 ```json
 {
@@ -156,17 +177,15 @@

 }
 ```
 
-Servers without `deferred` take the global default (`true` unless changed). The authentication tool exposed by an OAuth server before authorization completes follows the same field.
-
-To disable deferred loading globally and restore top-level inline tools for every server, set `default_deferred = false` under `[mcp]` in `config.toml` — see [Configuration files](../configuration/config-files.md#mcp). The per-server field always wins over the global default. The value is captured when a server connects, so changing it later does not reshape tools in a running session — reconnect the server or restart the process to apply it.
-
-## Tool Naming and Permissions
-
-MCP tools are named in the format `mcp__<server>__<tool>`, for example `mcp__github__create_issue`. Permission rules support `*` and `**` wildcards, for example `mcp__github__*` matches all tools under that server. MCP tool parameters are not included in permission matching.
-
-Calls that do not match any permission rule trigger an approval request. Selecting "Approve for this session" in the approval dialog automatically allows subsequent calls of the same kind within the current session.
-
-You can also pre-configure permanent rules in `[[permission.rules]]` in `config.toml`:
+### Tool schema updates
+
+When a deferred tool's schema changes under the same name, one announcement removes the old version and adds the new one. The model must call `select_tools` again to load the current schema before calling that tool; earlier calls are rejected with guidance to reselect. Requests send the old declaration, an unload message, and the new declaration in order so duplicate declarations do not fail. Top-level inline tools with the same name stay pinned to their original schema for the current session and do not trigger a reload.
+
+## Tool naming and permissions
+
+MCP tools are named `mcp__<server>__<tool>`, for example `mcp__github__create_issue`. Permission rules match tool names and support `*` and `**` wildcards, so `mcp__github__*` matches every tool on that server; tool arguments are not matched.
+
+Calls that match no permission rule trigger an approval request; choosing "Approve for this session" allows later calls of the same kind in that session. You can also pre-configure permanent rules in `[[permission.rules]]` in `config.toml`:
 
 ```toml
 [[permission.rules]]
@@ -178,18 +197,38 @@

 pattern = "mcp__filesystem__write_file"
 ```
 
-For the full permission rule syntax, see [Configuration files](../configuration/config-files.md#permission).
+For the full syntax, see [Configuration files](../configuration/config-files.md#permission).
+
+## Tool results and attachments
+
+MCP tool results follow three rules: **text and structured data** go directly to the model, **media and file attachments** keep their originals for on-demand reading, and **oversized output and errors** use file offloading and explicit error reporting so nothing is silently lost.
+
+### Text and structured data
+
+- **Full delivery**: Both text `content` and structured `structuredContent` are provided to the agent.
+- **Automatic deduplication**: The structured copy is omitted only when a text block already contains the exact same complete JSON value; text summaries and media never replace structured records.
+
+### Media and file attachments
+
+- **Originals preserved**: Attachments that cannot be delivered directly due to format or size limits are saved to the session's media storage. Embedded image, audio, and video originals are kept even when delivered unchanged, so later provider conversion or history reduction cannot lose them, and they are not evicted by the image cache.
+- **How they are read**: Originals have absolute paths and stable `kimi-file://` references. The agent passes a reference as `path` to `Read` or `ReadMediaFile` without needing workspace filesystem access, and pagination and forked sessions keep the reference valid.
+- **Format handling**: Text attachments such as CSV, HTML, JSON, and plain SVG use readable extensions; for binary formats `Read` cannot open, the error includes a server-local path when available for external converters that can access that filesystem.
+- **Image reuse**: For providers that support image uploads and file references, later model requests reuse a newly returned MCP image after its first upload.
+
+### Oversized output and errors
+
+- **Large lists offloaded to files**: Attachment paths and compression notes count toward the tool-output budget. Very long lists are saved to a text file, and a `kimi-file://` pointer remains visible for `Read` pagination even when the accompanying text is truncated.
+- **Cancellation and failures**: Canceling a tool call stops further attachment processing and signals active writes to stop; if decoding or saving fails, the result states clearly that the original could not be preserved while keeping other usable output.
+- **Resource links**: Returned remote resource links are not downloaded automatically.
 
 ## Security
 
-When connecting to external MCP servers, be aware of:
-
-- Only connect to servers from trusted sources
-- Verify that tool names and parameters look reasonable in approval requests
-- Keep manual approval for high-risk tools (file writes, command execution, etc.); avoid using `mcp__*` wildcards to allow all tools at once
+- Only connect servers from trusted sources.
+- Check that tool names and arguments look reasonable in approval requests.
+- Keep manual approval for high-risk tools such as file writes and command execution; avoid allowing all tools with `mcp__*`.
 
 ::: warning Note
-In [Ask When Needed mode](../guides/interaction.md#the-three-permission-modes), MCP tool calls are automatically approved. Only use this mode when you fully trust the MCP servers you have connected.
+In [Ask When Needed mode](../guides/interaction.md#the-three-permission-modes), MCP tool calls are automatically approved. Only use this mode when you fully trust the connected MCP servers.
 :::
 
 ## Next steps
```

</details>
