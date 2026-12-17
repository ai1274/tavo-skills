---
name: tavo
description: "Tavo 通用入口。用于 Tavo 平台问答、Tavo MCP 查阅与测试、TavoJS 和 TPG v2 插件开发、评审、图标与封面、WebView、主题、角色卡、世界书、预设和正则。涵盖插件通过 Tavo 出站 MCP 选择后端、调用工具和联调。只需最小改动计划、仓库流程或工具排障时，由模型直接选择对应专项。非 Tavo 工作仅在显式调用时进入配套流程。"
---

# Tavo

先确认任务对象、项目规则和交付物。只要求咨询、评审、排查或计划时保持只读，按影响列出证据和建议。要求修改时，在授权范围内实施并复验。用户限定文件或交付范围时，默认优化、补图和版本更新也受该限制，冲突时说明影响。

已选中能完成交付的专项时直接使用。用户调用 `$tavo`、任务跨专项或需要判断分支时，按下表选主分支，按阶段加载配套技能。显式用作通用入口时遵循当前项目流程。

命中时直接读取表中路径的全局 `SKILL.md`，已加载的直接复用。相对链接以本文件目录为基准，表中路径用于区分同名技能。用户显式指定的技能或路径、启用策略和项目规则继续生效。技能缺失或停用时用现有项目证据继续，影响结果时说明限制。

主线最小开发、项目架构与工作流、项目工具链支持模型自动选择、按名称调用和本表路由。目标仓库明确指定同名项目技能时，遵循其维护路径与调用规则。

| 用户要交付什么 | 读取主分支 |
| --- | --- |
| 解释平台能力、配置、接口区别，或编写独立预设 / 世界书 / 正则 / EJS 内容 | [平台文档与内容编写](../tavo-skill/SKILL.md) |
| 连接或诊断 MCP、查看 MCP 的工具/资源/schema、比较指定 MCP 版本，或经 MCP 执行被授权的操作 | [MCP 与版本证据](../tavo-1-0-beta-skill/SKILL.md) |
| 新建、评审、修改、调试、构建或实测优化 TPG / TavoJS / 主题 / WebView 及插件数据链路、服务，包括图标与封面、App 右侧边栏、插件内技能应用与自动配置；核验包结构、PNG 封装或导入链路 | [工程实现与验证](../tavo-studio/SKILL.md) |
| 编写或审查角色卡套件，连同配套世界书、角色输出约束或卡内正则 | [角色卡设计](../tavo-character-card/SKILL.md) |
| Tavo 方案已定，单独交付具体改哪里、哪些是生成物、用什么最小回归证明 | [主线最小开发](../tavo-mainline-minimal-development/SKILL.md) |
| 确定仓库或插件包维护边界、任务合同、Writer 分工与合并门禁，或判断验收条件 | [项目架构与工作流](../tavo-memory-steward-clean-workflow/SKILL.md) |
| 诊断或操作工具本身，例如路由漏匹配、校验误报、Registry 或 Project Map 过期、项目内 RAG/Graphify 接线、Hook 或发布脚本故障 | [项目工具链](../tavo-project-tooling/SKILL.md) |
| 明确要求执行 Graphify 操作，或使用已有 `graphify-out` 作为独立交付 | 直接使用配套表中的 Graphify |

“TPG 的 `minAppVersion` 怎么定”走平台问答。“改这个 TPG 并打包”走工程，现有测试和门禁也由工程运行。“连接服务器看看该字段是否暴露”走 MCP。卡自带的世界书和正则走角色卡，单独写世界书走平台。需要第二项交付时，到了该阶段才加载相关分支。例如角色卡写完后，经授权用 MCP 核对导入 schema。

**指定实例查阅与测试**。用户提供 Tavo MCP 链接时，必须通过该链接连接 MCP，在授权范围内查阅或测试目标实例。文档示例、日志和历史记录中的地址不作为连接目标。禁止使用 Computer Use 操控桌面或浏览器，连接失败、权限不足或工具缺失时也不例外。说明阻塞和未验证项，能独立完成的本地检查可继续。插件实测按[工程分支](../tavo-studio/SKILL.md#开发时用-mcp-验证)执行。

**插件接入业务后端**。TPG 或 WebView 需要后端数据时，走工程分支并读[插件接入后端接口](references/external-mcp-plugin-backend.md)：让用户选择已启用的出站 MCP 连接，按工具原名调用，校验结果后再更新界面。设计、实现或重构 Python FastMCP 后端使用 [$python-fastmcp](../python-fastmcp/SKILL.md)；Windows 后端根目录提供调用已有桌面入口的 `start.bat`。仅诊断 Tavo 入站管理 MCP 时走 MCP 分支；纯前端插件不引入后端。

同一任务需要分工验收与源码范围时，先由项目工作流确定包、合同和门禁，再由主线锁定源码路径及回归。工具异常需要单独诊断时，带上工作目录、输入、命令和报错交给工具链，并把诊断回传给负责门禁的分支。

**插件开发**。新建或维护插件时，按[插件优化流程](../tavo-studio/references/plugin-performance.md)补齐范围内已证实的功能缺口，优化实测瓶颈并复测。分别检查[插件图标与封面](../tavo-studio/SKILL.md#插件图标与封面)，只生成缺失的素材，贴合功能和现有风格。交付更新时按[版本与更新日志规则](../tavo-studio/SKILL.md#插件版本与更新日志)更新版本和本版说明。

## 按需加载配套技能

| 工作阶段与触发条件 | 读取并应用 |
| --- | --- |
| **了解项目**。用户问项目技术栈、结构、架构或约定，或设计、实现、评审需要已有项目知识库作为前置背景。 | [Knowledge Priming](../knowledge-priming/SKILL.md) |
| **确定视觉方向**。新视觉概念、整体改版或明确要求消除模板感，需要形成视觉 brief。 | [Frontend Design](../frontend-design/SKILL.md)；仅用户显式选择时再用 [High-End Visual Design](../high-end-visual-design/SKILL.md)。 |
| **做界面决策**。为新界面制定设计系统，或为已有界面的布局、交互、响应式、可访问性等问题提供具体设计和实现建议。 | [UI/UX Pro Max](../ui-ux-pro-max/SKILL.md)；按问题使用其定向查询，不扫描完整数据集。 |
| **审计 Web 界面**。用户要求审查 Web/WebView 的规范、可访问性或 UX，或改动涉及需要独立审查的关键网页交互。 | [Web Design Guidelines](../web-design-guidelines/SKILL.md)。 |
| **测试行为**。要求测试优先或集成回归，或修复可复现的行为缺陷、实现非平凡的可测行为。修改实现前加载并建立适用的测试基线。 | [TDD](../tdd/SKILL.md) |
| **使用图谱**。当前用户请求明确要求查询、构建、更新、导出或配置 Graphify，或要求使用已有 `graphify-out`。有这项任务意图即可由 `$tavo` 路由，具体副作用仍按所选操作授权。 | [Graphify](../graphify/SKILL.md) |

设计从已有项目规则或视觉 brief 出发，需要具体决策时再加载 UI/UX Pro Max，Web 规范审计在有明确范围时进行。普通 CSS 微调沿用项目约定并检查受影响界面。纯文档和机械改动使用相应结构或定向检查。常规代码搜索、架构说明、评审和调试以当前源码与项目规则为准；发现图谱文件不会选择 Graphify 操作。

**技能与插件：**这里的 `$tavo`、`$skill-optimizer` 和 Ponytail 是供工程代理使用的技能或插件，不自动成为 Tavo App 可执行功能。涉及 App 内“应用技能”时，先定位实际 TPG 工程及执行实现；只提供全局 `SKILL.md` 路径不能据此认定已有侧栏或 WebView。仅维护全局技能时，修改相关说明、参考或随附工具并验证，不据此创建、安装或运行 TPG。

**查文档与联网搜索：**先按交付物选分支；已知页面就直接读。接口名、配置项或术语涉及多页、章节不明时，再用[全局离线检索](../tavo-skill/references/01-official-url-map.md#search-the-official-snapshots-offline)。需要最新信息时，在当前环境可用且获授权的联网搜索中优先检索 Tavo 官方文档；可用 HTTP JSON-RPC MCP 读取 `tavo://docs/*`、schema 并核对同会话 `tavo_app_version`。也可检查本轮 Tavo 暴露的 `tavo_web_search`，其是否可用取决于服务器配置；不要假定它随 Tavo MCP 或 Codex 插件自动提供。离线快照只用于线索，需标明日期与证据层级。

**Tavo 入站管理 MCP** 优先通过 HTTP JSON-RPC 直连用户指定的地址。Bearer 由用户在当次运行注入，仅发往获授权的地址。[直连运行手册](../tavo-1-0-beta-skill/references/11-mcp-runtime.md)说明安全连接与只读公开采集；[1.16.0 记录](../tavo-1-0-beta-skill/references/41-tavo-1160-mcp-evidence.md)是 2026-12-13 对本机 MCP 的版本化实测，而不是所有设备的永久最新版本。TavoJS 脚本访问已配置的 MCP 服务及原生模型工具的能力说明走[平台分支](../tavo-skill/SKILL.md)。

隐式触发以交付物是否依赖 Tavo 为准。仅处在 Tavo 目录、提到名称或翻译日志均不触发。先由当前目录和最近规则定位项目对象。不同 owner 会改变结果且无法消歧时再询问。

声明、schema、离线测试、宿主行为分别取证。分析、构建与宿主操作权限分开；未经授权不安装、不写用户数据、不调用 provider、不发布。不要输出或保存凭据。
