# Tavo 1.15.0 MCP 公开发现

2026-11-27（UTC+08:00）同机直连 HTTP JSON-RPC。`initialize` 返回 `tavo` / `1.15.0`，两个 App 版本工具返回 `1.15.0` / `1150`。请求和协商协议均为 `2025-06-18`。初始化通知返回 HTTP 202，服务端未发放会话 ID。发现清单包含 112 个工具、21 项资源、8 个资源模板和 0 个 prompts。19 项公开正文读取成功。[1.12.0 对照证据](39-tavo-1120-mcp-evidence.md)

- 工具名称没有增删。`tavo_theme_create` 和 `tavo_theme_update` 中 `customJs`、`customCss` 的描述扩充，字段和类型保留。
- 变化的正文为 `tavo://docs/tools`、`tavo://docs/tavojs`、`tavo://docs/tool-calling`、`tavo://docs/plugins` 和 `tavo://schemas/chat-theme`。清单描述符与另外 14 项正文一致，包括插件兼容性表和 lorebook-entry schema。由实际能力的 `since` 确定 `minAppVersion`。
- 主题脚本声明扩充了 `tavo.theme.on` / `tavo.theme.emit`、`.thm` 中与 `theme.json` 同级的 `custom.js` / `custom.css`、以及脚本消息 iframe 的公开样式选择器。[主题开发](https://docs.tavoai.dev/cn/guides/theme-development/)
- TavoJS `tavo.mcp.list()` / `.get(id)` 可访问 App 已启用的外部服务。按稳定连接 ID 定位服务，用原始工具名调用，并检查脚本权限与用户确认。入站服务器仍暴露自己的工具目录。原生模型工具通过 `tavo.tool` 检查可用性，对外部服务使用模型可见的 `mcp_…` 别名。[TavoJS](https://docs.tavoai.dev/cn/guides/javascript-api/) · [原生 Tool Calling](https://docs.tavoai.dev/cn/guides/tool-calling/)
- TavoJS 文档还描述了各提供方的 `isAvailable()` 探测和前台脚本使用 `tavo.utils.openUrl()` 打开应用页面。[应用导航 URI](https://docs.tavoai.dev/cn/guides/navigation-uri/)

本次证据覆盖公开声明、发现与版本回读。宿主业务数据读写、主题渲染、插件安装、外部 MCP 执行、提供方调用和持久化均未实测。
