# Tavo MCP 直连运行手册

本手册适用于公开发现。[官网 MCP Server](https://docs.tavoai.dev/cn/guides/mcp-server/) · [2026-12-13 本机 1.16.0 公开发现](41-tavo-1160-mcp-evidence.md)。MCP 运行时证据仅说明被连实例当时可见的公开界面。

1. 向已授权 endpoint `POST` JSON-RPC。设置 `Content-Type: application/json` 与 `Accept: application/json, text/event-stream`；需要认证时仅向该 endpoint 发送 `Authorization: Bearer <token>`，不要把值放在 URL、CLI 参数、输出或持久配置。不要自动跨源跟重定向。
2. `initialize` 提交支持的 `protocolVersion`、`capabilities`、`clientInfo`。解析匹配请求 ID 的 JSON-RPC 响应。SSE 从 `data` 中取对应的响应。记录实际协商值和 `serverInfo`，保留后续请求所需的 `Mcp-Session-Id`（若有），会话和授权值仅在进程内使用。
3. 后续 HTTP 请求带 `MCP-Protocol-Version`（协商值）并延用 session header（若有）。先发 `notifications/initialized`，通知无 `id`，不以空的成功响应体为错误。再按需使用 `tools/list`、`resources/list`、`resources/templates/list` 或 `prompts/list`；跟随 `nextCursor` 直至所需列表完整。连接失败先区分 HTTP、JSON-RPC、session 与业务工具错误。
4. `resources/read` 只读任务限定的 URI。比如 `tavo://capabilities`、`tavo://docs/plugins/compatibility` 或任务对应 `tavo://schemas/*`，先确认目标服务器列出或声明该项。默认不读当前用户内容、私有运行元数据或 `tavo_status`。调用 App 工具必须经 `tools/call`，不要把工具名发作 RPC 方法；留意工具结果 `isError`。
5. 只保存去敏的版本、计数、资源标识和必要公开 schema。单独记录无法完成的层。工具和资源列表不是宿主写入/渲染/持久化证明，也不是原生聊天工具目录。

从本技能目录运行 `python -B scripts/dump_mcp_surface.py --strict-public --output <artifact-dir>`。在当次授权进程设置 `TAVO_MCP_URL` 和 `TAVO_MCP_AUTH`。公开模式列出描述符，并读取服务器实际声明的 capabilities、docs 和 schemas，结果写到 `mcp_surface.json`。只查 App 版本时可用 `python -B scripts/tavo_mcp_client.py --tool tavo_app_version`。凭据仅随请求发往本次授权地址；不得写入技能、命令行参数、报告或提交文件。历史 `--strict` 为宿主诊断，会额外读取 runtime 并调用 `tavo_status`，需要对应授权。

### 联网检索

按需检查当前 MCP 会话的工具列表。1.16.0 文档说明 `tavo_web_search` 只在用户配置了自己的 Web Search API 且原生传输可用时出现，`tavo_web_fetch` 用于 HTTP(S) 页面读取；不把它们写成每台设备的默认能力。缺少时使用当前获准的网页搜索能力，或明确说明无法实时验证。查询前说明必要的外发范围，不发送插件源码、用户数据、隐私内容或凭据；对易变的版本/接口声明日期和来源。只有 `initialize`、`tools/list`、`resources/list` 或公开文档读取成功，才报告为相应层的已验证。

## 插件开发校验

真实验证直连用户为当前任务提供的 Tavo MCP 地址。可从进程环境的 `TAVO_MCP_AUTH` 读取当前地址的完整 Authorization 值（格式 `Bearer <token>`）。没有地址时记录待测条件。凭据仅随请求发往授权地址。

1. 在同一会话核对版本、`tavo://docs/plugins/compatibility` 和下述工具的实际 schema。没有对应工具时记录缺口，不拿旧 schema 猜调用。
2. 修改 manifest 后，经 `tools/call` 调用 `tavo_plugin_validate_manifest`，按 schema 传入 `{ "manifest": ... }`。检查工具返回的业务诊断和最低版本提示，不把 HTTP 成功或单独的 `isError: false` 当作校验通过；改错后重复验证。清单可推导的最低版本不覆盖 `entry` 或 HTML 实际调用的 TavoJS 能力。
3. 改动 catalog 或运行时代码时，打包前按 schema 调用 `tavo_plugin_audit`。传入当前授权且服务端可读的插件源目录 `sourcePath`，或传 `files`（相关插件源码，不含凭据、用户数据；两者二选一）。检查诊断，修正后复验；不能据此推断已经打包、安装或运行。不要为了校验自动调用打包写入、安装、启用或 provider。
