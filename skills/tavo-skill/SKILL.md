---
name: tavo-skill
description: "回答 Tavo 能力、配置、TavoJS/主题/Tool Calling 边界，或设计独立预设、世界书、正则和 EJS。查看 MCP 实时 schema、制作角色卡套件或实现插件另有专项。"
---

# Tavo 平台文档与内容编写

先辨别用户需要的是**官方声明**、**目标版本实际暴露的 schema**、**宿主行为**，还是**创作建议**。用[全局来源说明](references/00-source-of-truth.md)区分证据。问“最新”时查官网/发行渠道或本次授权连接，说明证据覆盖；不要把离线快照当成实时版本或可靠性测试。

已知页面直接读；找不到相关章节或需跨页比较时，用[离线章节检索](references/01-official-url-map.md#search-the-official-snapshots-offline)，再读命中原文。它只搜 `official-current` 本地快照，不覆盖历史实测或实时 MCP schema。

| 主题 | 直接读所需页面 |
| --- | --- |
| 预设、世界书、正则 | [预设](https://docs.tavoai.dev/cn/guides/preset/)、[世界书](https://docs.tavoai.dev/cn/guides/lore-book/)、[正则](https://docs.tavoai.dev/cn/guides/regular/)。分别核对注入位置、扫描/触发和显示/发送时机，不用其它宿主的字段猜 Tavo。 |
| 宏、EJS | [宏](https://docs.tavoai.dev/cn/guides/supported-macros/)、[EJS](https://docs.tavoai.dev/cn/guides/ejs-template/)；只在相应提示字段上下文下讨论执行和回退。 |
| TavoJS、主题、高级渲染 | [TavoJS](https://docs.tavoai.dev/cn/guides/javascript-api/)、[主题开发](https://docs.tavoai.dev/cn/guides/theme-development/)、[高级渲染](https://docs.tavoai.dev/cn/guides/advanced-rendering/)。`tavo.theme.on`/`.emit` 在主题上下文。2026-11-23 官网声明：`.thm` 根目录使用 `custom.css`、`custom.js`，MCP/API 的 `customCss`、`customJs` 是源码字符串；旧清单字段的回退规则不同，按目标宿主验证。 |
| 决策 API、插件自定义事件 | `tavo.decision.evaluate` 属于角色脚本和插件的 TavoJS API。高级渲染下的插件自定义事件作用于当前聊天、同一插件的 `entry` 与 `/chat` 片段。[决策开发指南](https://docs.tavoai.dev/cn/guides/decision-api/) · [插件开发](https://docs.tavoai.dev/cn/guides/plugin-development/) |
| 长记忆、向量 | [长记忆](https://docs.tavoai.dev/cn/guides/long-memory/)、[向量管理](https://docs.tavoai.dev/cn/guides/vector-memory/)。`tavo.memory.getShortTermLength()` 是全局历史消息数量上限，`0` 不限制。1.15.0 的世界书条目 schema 仍将 `vectorized` 标为尚不会激活。 |
| 脚本访问 MCP、原生 Tool Calling、入站 MCP | [TavoJS](https://docs.tavoai.dev/cn/guides/javascript-api/)、[原生 Tool Calling](https://docs.tavoai.dev/cn/guides/tool-calling/)、[MCP Server](https://docs.tavoai.dev/cn/guides/mcp-server/)。脚本通过 `tavo.mcp` 调用已启用的服务，使用原始工具名。脚本通过 `tavo.tool` 查询模型工具，使用模型可见名称。外部客户端直连 Tavo Server 时读取该服务器的公开目录。 |
| 提供方可用性、应用导航 | [TavoJS](https://docs.tavoai.dev/cn/guides/javascript-api/)中的 `isAvailable()` 和 `tavo.utils.openUrl()`，以及[应用导航 URI](https://docs.tavoai.dev/cn/guides/navigation-uri/)。 |
| 角色/聊天/媒体、提供方设置、其他功能 | 查[官方 URL 与全局资料索引](references/01-official-url-map.md)的对应官方页；旧 UI/历史实测只能作为待复核线索。 |

编写时先定消费端、作用域、数据形状与可见效果。独立世界书检查正/负触发、扫描范围和定位；正则拿真实格式的合成样本测空值、多行、规则顺序与显示/发送差异；预设/EJS 核查注入顺序、变量缺失和错误回退。局部测试只证明对应断言，不证明真实导入或模型遵从。

仅遇到真实连接/schema 才打开 [MCP 分支](../tavo-1-0-beta-skill/SKILL.md)；角色卡套件走[角色卡](../tavo-character-card/SKILL.md)，可运行插件/主题/WebView 则走[工程分支](../tavo-studio/SKILL.md)。
