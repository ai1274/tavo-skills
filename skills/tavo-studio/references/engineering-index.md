# Tavo 工程按需索引

选任务所需行；平台字段从 [官方技术文档来源](../../tavo-skill/references/00-source-of-truth.md) 取得，特定连接的 schema 以同会话发现为准，项目实现、命令和生成边界以当前 owner 为准。

| 子任务 | 最小参考 |
| --- | --- |
| TPG v2 manifest、entry、贡献项、配置、打包 | [插件开发](https://docs.tavoai.dev/cn/guides/plugin-development/) / [开发指南](https://docs.tavoai.dev/cn/guides/plugin-development-guide/)；从[留存的 1.11.0 兼容证据](../../tavo-1-0-beta-skill/references/38-tavo-1110-mcp-evidence.md)查表单差异；需要目标版本时重新查兼容资源。 |
| App 右侧边栏打开 WebView、插件内技能应用、自动配置、重复应用与失败重试 | [侧栏技能应用与自动配置](sidebar-skill-application.md)，只在实现或修复该链路时读取。 |
| TavoJS 入口、变量、generation hooks | [TavoJS](https://docs.tavoai.dev/cn/guides/javascript-api/)，查具体上下文和写入/恢复边界。 |
| TavoJS 调用外部 MCP 或打开 App 设置 | [TavoJS](https://docs.tavoai.dev/cn/guides/javascript-api/)中的 `tavo.mcp`、`tavo.tool` 和 `tavo.utils.openUrl`。核对连接 ID、工具名、授权和前台要求。[应用导航 URI](https://docs.tavoai.dev/cn/guides/navigation-uri/) |
| 角色脚本或插件的 `tavo.decision.evaluate` | 从宿主 JavaScript 调用，核对默认决策连接。插件须声明 `generate` 权限。[决策 API](https://docs.tavoai.dev/cn/guides/decision-api/) |
| 插件自定义事件 `tavo.plugin.on` / `tavo.plugin.emit` | 同一聊天、同一插件内的入口脚本与 `/chat` HTML 异步通信，数据按 JSON 复制。启用高级渲染。[插件开发](https://docs.tavoai.dev/cn/guides/plugin-development/) |
| 主题脚本 / 高级渲染 / WebView | [主题开发](https://docs.tavoai.dev/cn/guides/theme-development/)、[主题开发指南](https://docs.tavoai.dev/cn/guides/theme-development-guide/)或[高级渲染](https://docs.tavoai.dev/cn/guides/advanced-rendering/)；针对声明的宿主/UI 容器验证。 |
| 新建或维护插件时完善功能、补齐缺口和优化性能，或专项性能诊断 | [插件优化流程](plugin-performance.md)，按实际功能入口和运行链路验证。 |
| EJS、宏、正则 | [EJS](https://docs.tavoai.dev/cn/guides/ejs-template/)、[宏](https://docs.tavoai.dev/cn/guides/supported-macros/)、[正则](https://docs.tavoai.dev/cn/guides/regular/)；按实际执行层验证。 |
| 包结构、产物导入/导出、卡 PNG | [产物核验](artifact-validation-playbook.md)，PNG 补读 [封装工具](png-embedding.md)。 |
| 确认仓库或工程 owner | [本地项目结构](../../tavo-memory-steward-clean-workflow/references/project-architecture.md)，以目标项目合同和实际命令为准。 |

官网声明、MCP 发现和旧工程快照的出处与核验日期见[来源索引](official-sources.md)。
