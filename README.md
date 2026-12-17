# Tavo Skills

面向 Tavo 创作者和插件开发者的 Agent Skills。通过 `$tavo` 按交付物选择平台文档、MCP、插件工程或角色卡等分支，并在需要时加载设计、测试和 Python FastMCP 等配套技能。

当前包含 **16 个技能目录**，覆盖 `tavo` 入口直接路由的全部 **15 个目标技能**。本次技能更新日期为 2026-12-17。

## 安装

1. 克隆仓库，或通过 GitHub 的 **Code → Download ZIP** 下载 `main` 并解压。
2. 将 `skills/` 下的全部 16 个子目录复制到客户端技能目录，保持它们同级。已有同名目录时，先比较并保留自己的修改。
3. 在客户端打开新会话，说明项目位置、期望交付物和目标 Tavo 版本。

```text
git clone https://github.com/ai1274/tavo-skills.git
```

| 客户端 | 用户级技能目录 | 入口调用 |
| --- | --- | --- |
| Codex | `~/.agents/skills/` | `$tavo` |
| Claude Code | `~/.claude/skills/` | `/tavo` |

更新时从 `main` 获取当前内容，再比较并同步上述目录。技能之间使用相对路径，目录名和同级关系需要保留。运行脚本时按下方要求准备 Python 和 Node.js。

## 使用示例

- `$tavo` 为当前 TPG v2 增加按发言方筛选，补齐使用指南，用项目 builder 打包，并运行受影响的回归。
- `$tavo` 调整插件的聊天面板，检查窄屏、键盘弹出、安全区和主要交互。
- `$tavo` 为现有插件接入 Python FastMCP 后端，让用户选择已启用的出站 MCP 连接，再按工具原名调用并校验结果。
- `$tavo` 制作 CCv3 角色卡及配套世界书、卡内正则，核对 PNG 中的封装数据。
- `$tavo` 使用当前项目已有的 `graphify-out` 查询指定模块的依赖关系。

开发插件时，`$tavo` 会分别检查图标和封面，保留可用原图，只生成缺失的素材。图标突出核心功能，封面展示典型场景。位图生成依赖客户端提供的图像工具。构建后会检查包内图片和引用。只要求评审或排查时保持只读。[图标与封面规则](skills/tavo-studio/SKILL.md#插件图标与封面)

插件开发按当前任务完善功能、修复已证实的缺口，并用测量定位性能瓶颈。交付插件更新时同步版本号与本版说明。[插件优化流程](skills/tavo-studio/references/plugin-performance.md)

## 技能清单

### Tavo 入口与专项

| 技能 | 适用任务 |
| --- | --- |
| [tavo](skills/tavo/SKILL.md) | 统一入口，按任务及阶段路由 |
| [tavo-skill](skills/tavo-skill/SKILL.md) | 平台文档、预设、世界书、正则和 EJS |
| [tavo-1-0-beta-skill](skills/tavo-1-0-beta-skill/SKILL.md) | MCP 连接、公开发现、实时 schema 和版本证据，沿用历史目录名 |
| [tavo-studio](skills/tavo-studio/SKILL.md) | TPG v2、TavoJS、主题、WebView、插件后端接入、打包及宿主验证 |
| [tavo-character-card](skills/tavo-character-card/SKILL.md) | 角色卡及配套世界书、正则和输出约束 |
| [tavo-mainline-minimal-development](skills/tavo-mainline-minimal-development/SKILL.md) | 确定源码维护入口、生成物和最小回归范围 |
| [tavo-memory-steward-clean-workflow](skills/tavo-memory-steward-clean-workflow/SKILL.md) | 项目边界、任务合同、分工和验收门禁 |
| [tavo-project-tooling](skills/tavo-project-tooling/SKILL.md) | 路由、注册、索引、RAG/Graphify 接线及工具链排障 |

### 按需加载的配套技能

| 技能 | 触发阶段 |
| --- | --- |
| [python-fastmcp](skills/python-fastmcp/SKILL.md) | 设计、实现或重构 Python FastMCP 后端，按需处理 SQLite、网关和 Windows 启动 |
| [knowledge-priming](skills/knowledge-priming/SKILL.md) | 了解项目知识库、技术栈、结构和约定 |
| [frontend-design](skills/frontend-design/SKILL.md) | 确定新界面或整体改版的视觉方向 |
| [high-end-visual-design](skills/high-end-visual-design/SKILL.md) | 用户显式选择此技能时采用其视觉风格 |
| [ui-ux-pro-max](skills/ui-ux-pro-max/SKILL.md) | 查询布局、交互、设计系统、响应式和可访问性等具体建议 |
| [web-design-guidelines](skills/web-design-guidelines/SKILL.md) | 对 Web/WebView 做有范围的规范、可访问性和 UX 审查 |
| [tdd](skills/tdd/SKILL.md) | 测试优先、行为缺陷修复和非平凡可测行为的回归 |
| [graphify](skills/graphify/SKILL.md) | 用户明确要求 Graphify 操作或使用已有 `graphify-out` |

入口先选择满足交付物的专项，到了相关阶段再加载配套技能。High-End Visual Design 和 Graphify 保留显式触发规则。Graphify 的构建、更新、导出与集成按具体操作范围执行，外部 Graphify CLI 需在实际使用时检查安装情况及命令帮助。[完整路由规则](skills/tavo/SKILL.md)

## MCP 与插件验证

在 Tavo 设置中启用入站 MCP Server，并提供当前任务获授权的实例地址。查阅和实测该实例时只使用指定的 MCP 连接。即使连接失败、权限不足或工具缺失，也不改用 Computer Use 操控桌面或浏览器。未验证项会单独列出。[MCP 运行手册](skills/tavo-1-0-beta-skill/references/11-mcp-runtime.md)

在当次进程中设置 `TAVO_MCP_URL`，需要认证时配对注入 `TAVO_MCP_AUTH`。仅从配置文件读取地址时，客户端不会附加未绑定地址的环境认证信息。客户端收到 `isError: true` 时返回退出码 `1`。即使退出码为 `0`，仍需核对工具的业务诊断。

公开发现脚本使用 `--strict-public` 检查初始化、分页清单和公开文档资源。历史 `--strict` 还会读取运行时资料并调用 `tavo_status`，使用前需要覆盖该范围的授权。

开发插件时，在授权范围内发现目标版本和兼容性声明，调用 `tavo_plugin_validate_manifest` 与 `tavo_plugin_audit`，修正后复验，再运行项目 builder。目标 App 中的导入、交互、渲染和数据回读分别验收。[工程开发规则](skills/tavo-studio/SKILL.md)

插件通过 Tavo 的出站 MCP 访问业务后端时，先发现用户已启用的连接，以稳定连接 ID 选择服务，再按原始工具名调用并验证输出。Python 后端配套技能附带 Windows `start.bat` 模板。[插件接入后端接口](skills/tavo/references/external-mcp-plugin-backend.md)

## 文档与版本证据

本仓库收录 2026-11-27 对 19 篇中文技术章节的核对摘要，并补入应用导航 URI 索引。日期化 MCP 摘要记录了 2026-11-27 的 1.15.0 和 2026-12-13 的 1.16.0 / build 1160。后者覆盖 112 个工具、21 项资源、8 个资源模板及 19 项公开正文读取。[官方来源与证据范围](skills/tavo-skill/references/public-release-sources.md)

本次仓库同步复用已有记录。将证据应用到另一个安装实例时，重新发现该实例版本及兼容性声明，再验证实际宿主行为。需要当前发布信息时，核对官方渠道和目标实例。[1.16.0 MCP 摘要](skills/tavo-1-0-beta-skill/references/41-tavo-1160-mcp-evidence.md)

公开版提供官方链接、去敏摘要、脚本、模板和合成测试数据。离线官网全文语料由使用者独立获取，按搜索脚本要求保留来源、同步日期、证据级别和证据边界元数据，再通过 `TAVO_DOCS_CORPUS` 或 `--corpus` 指定目录。[本地语料使用方法](skills/tavo-skill/references/public-release-sources.md#本地资料)

## 离线检查

Tavo 工具脚本使用 Python 3.11+ 和 Node.js 20+。以下命令在仓库根目录运行。

```text
python -B skills/tavo-1-0-beta-skill/scripts/test_validate_tpg_package.py
python -B skills/tavo-1-0-beta-skill/scripts/test_dump_mcp_surface.py
python -B skills/tavo-skill/scripts/test_search_official_docs.py
python -B -m unittest discover -s skills/ui-ux-pro-max/scripts/tests -p "test_*.py"
python -B skills/ui-ux-pro-max/scripts/search.py "keyboard focus modal" --domain ux
node --check skills/tavo-studio/scripts/png-card-lib.mjs
git diff --check
```

文档搜索测试包含合成语料检查，真实语料相关测试在配置 `TAVO_DOCS_CORPUS` 后运行。UI/UX 配套目录保留随包脚本和数据的独立测试，依赖原工作区目录外工具的目录刷新与相关性评估测试继续由原工作区维护。Android 设备验证还需 ADB 和目标 Tavo 实例。

## 许可证与来源

本仓库有权许可的原创说明、工具、模板和合成数据采用根目录 [MIT 许可证](LICENSE)。配套技能保留各自的许可文件与版权声明，使用和再分发时按对应目录执行。

| 配套技能 | 来源 | 随包许可证 |
| --- | --- | --- |
| `knowledge-priming` | [techygarg/lattice](https://github.com/techygarg/lattice) 的本机适配稿 | [MIT](skills/knowledge-priming/LICENSE) |
| `frontend-design` | 本机维护适配稿，保留随附许可 | [Apache-2.0](skills/frontend-design/LICENSE.txt) |
| `high-end-visual-design` | [Leonxlnx/taste-skill-classics](https://github.com/Leonxlnx/taste-skill-classics) 的本机适配稿 | [MIT](skills/high-end-visual-design/LICENSE) |
| `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) 的本机维护版本 | [MIT](skills/ui-ux-pro-max/LICENSE) |
| `web-design-guidelines` | [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines) 的本机适配稿 | [MIT](skills/web-design-guidelines/LICENSE) |
| `tdd` | [mattpocock/skills](https://github.com/mattpocock/skills) 的本机适配稿 | [MIT](skills/tdd/LICENSE) |
| `graphify` | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) 的本机适配稿 | [Apache-2.0](skills/graphify/LICENSE)、[NOTICE](skills/graphify/NOTICE) 与[历史 MIT 许可](skills/graphify/LICENSE-MIT) |

`python-fastmcp` 从本机维护目录同步。Tavo 官网文档、第三方名称及其他第三方材料的权利归各自权利人所有。
