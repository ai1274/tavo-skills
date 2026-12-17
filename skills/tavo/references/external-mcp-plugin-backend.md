# Tavo 插件与外部 MCP 后端

## 接入哪一个服务

插件调用的是用户在 Tavo 中启用的**业务后端**，不是 Tavo 自己的入站管理接口。本文只讲出站 MCP；不要在 WebView 里硬编码后端 URL、拼 JSON-RPC 或另存 Bearer。Python 服务的实现由 [$python-fastmcp](../../python-fastmcp/SKILL.md) 指导。Windows 后端在项目根目录（分离项目通常为 `backend/`）提供 [`start.bat` 启动器](../../python-fastmcp/assets/windows/start.bat)，调用已验证的桌面入口。以服务就绪后输出的业务 URL 为准。

接入现有服务时先复用已启用的连接。需要本地部署 Python 后端时，按 `$python-fastmcp` 的[运行依赖与包源](../../python-fastmcp/references/project-layout.md#运行依赖与包源)核对环境。安装依赖、启动服务和修改 Tavo 连接配置分别按授权执行。

## 工程分工与工具契约

1. **TPG 前端**负责面板/WebView、表单、界面状态和 Tavo 宿主交互。收集并初步校验参数；需要宿主数据时只发送业务所需的字段。收到结果后核对格式和当前对象，再显示结果或执行获授权的宿主操作。展示加载、空结果和错误；请求超时、取消或切换会话后，不应用迟到的结果。
2. **Tavo 出站 MCP**负责连接。插件用宿主已启用的连接 ID 找到服务，再按已核对的工具名传参。地址和认证头留在 Tavo 连接配置中，不写进 TPG。工具契约写明稳定的工具名、`inputSchema`（必填参数及范围）、结果字段（支持时声明 `outputSchema`）和错误；两端改动时一起检查兼容性。区分权限拒绝、连接失败、业务错误和无结果，不把失败显示为成功。
3. **独立后端**负责鉴权、最终输入校验、业务计算、外部服务调用和业务数据持久化，以 MCP 工具结果返回可校验的业务数据或错误。应用侧配置与密钥按各自归属保存，响应和日志不回显秘密；后端不直接操作 Tavo 宿主。

开始实现前，先从目标项目的合同、README、前后端入口和测试确认命令、工具名及数据边界。复用项目已有后端与构建方式；FastMCP、端口、工具名及数据文件只是下面案例的选择。验收至少覆盖前端参数和结果处理、后端业务测试、MCP 工具一次成功及一种关键失败。未获授权或缺少实际 Tavo 实例时，只做本地或模拟验证并标明宿主未验，不调用真实 provider 或写入用户数据。

## 同机出站 MCP：回环 IP 与随机端口

1. **后端启动**：同机新项目默认只监听 `127.0.0.1`。仅在首次配置或用户明确重置端口时以端口 `0` 绑定，由操作系统分配空闲端口；不要先探测再释放套接字，也不要写死端口。监听成功后，把实际端口保存到本安装的持久运行目录，不打入分享包。后续启动直接绑定已保存端口；若被占用，保留记录并提示释放后重试，或由用户明确重置，不自动换号。服务就绪后显示 `http://127.0.0.1:<实际端口>/mcp`；`0` 不是客户端端口。保留 Host 和浏览器 Origin 校验；无令牌、请求头留空仅用于回环，和业务模型鉴权无关。
2. **Tavo 连接**：在「更多 → MCP」添加并启用 Streamable HTTP 连接，只需填写上面的 URL（用户只需知道本机 IP 和实际端口，路径固定为 `/mcp`）。保留 Tavo 的「调用 MCP 工具」权限与确认。插件通过 `tavo.mcp.list()`/`get(id)` 选择已配置的服务，以连接 ID 绑定；用 `listTools()` 检查所需工具，再调用一个无副作用的工具确认链路。插件不保存地址、不扫描端口，也不依赖 Tavo 自己的入站管理 MCP。
3. **重启与验收**：用临时数据检查首次端口非 `0`、工具可发现且能返回结果；停服再启动后，确认同一个端口和原 Tavo URL 仍可用，无需重新配置。模拟已保存端口被占用，确认报错、不监听新端口、不覆写记录。仅在用户重置且实际端口改变后，才更新原 MCP 条目的 URL；若连接 ID 变了，重新选择服务。停服时插件提示不可用并按项目合同降级，不沿用旧结果。

## 从面板操作到工具调用

1. **给面板一个业务动作。** 例如“查看已配置模型”绑定只读工具 `wbv_profiles`，参数是 `{}`，预期得到含 `profiles` 数组的对象。其他工具先核对后端的注册名、必填字段、范围与结果契约。若 WebView 与插件脚本分开，复用项目已有的面板事件通道：面板发业务动作和必要字段，脚本映射到允许的工具；不要接收任意工具名或把整段聊天发给后端。
2. **让用户选连接。** 用 `await tavo.mcp.list()` 填充选择器，显示 `name`，以 `id` 作为值；空列表提示到「更多 → MCP」启用服务。对所选 ID 调用 `get(id)`、`listTools()` 并核对所需工具和输入定义；通过后才保存 ID，取消或选错保留原设置。不按可改名的显示名称匹配，也不默认拿第一项。
3. **区分脚本权限和模型工具开关。** 在「脚本与工具权限」允许「调用 MCP 工具」，保留宿主对调用的确认；无需为此打开模型工具开关。脚本用 `listTools()` 返回的原名，不用模型侧的 `mcp_…` 别名。更换连接或后端更新时重新发现工具。
4. **把结果交给发起请求的面板。** 按该工具的契约验证数据，仅展示需要的字段，文本以纯文本渲染。回写前核对当前连接 ID、会话和请求序号；面板已关闭、请求已取消或更新的请求已完成时，丢弃旧响应。超时不代表写操作没生效，先查证结果，不自动重发。

### 可用的只读调用示例

下面的函数运行在有 `tavo` 的插件脚本中，输入为已选连接 ID。它只返回模型名称：`[]` 是查询成功且没有配置，`null` 是用户拒绝；错误由调用方捕获，不能渲染成空列表。

```js
async function readProfileNames(tavo, connectionId) {
  const service = await tavo.mcp.get(connectionId);
  if (!service) throw new Error("连接不存在或已停用，请重新选择后端。");
  const tools = await service.listTools();
  if (!tools.some(tool => tool.name === "wbv_profiles")) {
    throw new Error("所选后端没有 wbv_profiles，请核对服务或版本。");
  }

  const result = await service.callTool("wbv_profiles", {});
  if (result === null) return null;
  if (result.isError) throw new Error("后端未能读取模型配置。");

  let payload = result.structuredContent;
  if (payload === undefined) {
    // 仅为这个工具兼容旧后端的单个 JSON 文本块；不拼接任意内容。
    const blocks = result.content;
    if (blocks?.length !== 1 || blocks[0]?.type !== "text" || typeof blocks[0].text !== "string") {
      throw new Error("不是预期的模型列表响应。");
    }
    try { payload = JSON.parse(blocks[0].text); }
    catch { throw new Error("后端返回的模型列表不是有效 JSON。"); }
  }
  if (!Array.isArray(payload?.profiles) ||
      !payload.profiles.every(p => typeof p?.name === "string" && p.name.trim() !== "")) {
    throw new Error("模型列表格式不符，请核对后端版本。");
  }
  return payload.profiles.map(p => p.name);
}
```

`structuredContent` 的通用类型不是固定对象；本例的对象约束来自 `wbv_profiles`。不要用真假值判断字段存在性。函数把连接异常向上传递；界面应显示可操作的提示，不向用户回显原始请求、认证头或后端堆栈。宿主报告 `unsupported_interaction` 时，说明工具需要脚本不支持的补充交互；改用能在调用前明确收集所需字段的业务入口，不自动重试或绕过确认。

### 接入验收

| 所测路径 | 通过条件 |
| --- | --- |
| 连接缺失、停用或选错服务 | 指向连接设置或重新选择；缺少业务工具时不发出调用 |
| 成功、合法空列表、旧文本响应 | 分别显示真实数据、空状态或按契约解析的数据；畸形响应显示格式错误 |
| 用户拒绝、工具报错、连接断开 | 拒绝没有业务副作用；后两者分别提示业务失败或检查连接，不显示成功或复用上次数据 |
| 切换会话或后端时上一请求才返回 | 旧结果不更新新面板；失败时结束加载状态，允许用户主动重试只读查询 |

以 [TavoJS MCP 接口说明](https://docs.tavoai.dev/cn/guides/javascript-api/) 为接口依据。先用模拟宿主检查上述分支；有获授权的真实 Tavo 实例时，再从面板完成“选连接 → 确认 → 只读调用 → 显示结果”。只在命令行发现工具不等于插件已接通。

## 案例：世界书向量化 1.5.0

插件读取 Tavo 资料库、核对检索结果并在生成前注入正文；Python FastMCP 负责模型配置与调用、SQLite 索引、召回和重排。以下是电脑同机接入与验收示例。

### 1. 在电脑上启动后端

先让 Tavo 和 Python 在同一台电脑上运行。从 `tavo-plugn` 工作区根目录执行：

```powershell
Set-Location -LiteralPath '.\世界书向量化\backend'
$env:WBV_HOST = '127.0.0.1'
$env:WBV_PORT = '0'
$env:WBV_TOKEN = ''
uv run --python 3.11 python server.py
```

保持进程运行，以 Uvicorn 的 `Uvicorn running on` 日志为准，把实际监听地址加上 `/mcp`；前面的 FastMCP 启动提示可能仍显示 `:0`。案例 1.5.0 未设置 `WBV_PORT` 时默认使用 `37892`；上面的 `WBV_PORT=0` 仅演示系统分配，每次运行都会重新申请。旧版不会自动保存端口，若要复用，后续将实际端口填入 `WBV_PORT`。SQLite 默认在 `backend/data/worldbook-vectors.sqlite3`；临时联调可用 `WBV_DB` 指向测试库。在同一目录运行 `uv run --python 3.11 python -m unittest discover -v`，可用临时数据库和模拟模型检查后端行为。

### 2. 在 Tavo 添加出站连接

按上面的同机连接流程填写实际 URL，请求头留空。工具列表至少应包含 `wbv_profiles` 和 `wbv_retrieve`。若在该项目中明确启用了 `WBV_TOKEN`，才按它的配置填写对应的 Bearer 请求头。

### 3. 让插件使用已启用的连接

1. 导入并启用世界书向量化 TPG，开启高级渲染并重新进入聊天。打开聊天右侧栏的「选择世界书后端」，选刚启用的 Python 服务。打开或重开「世界书向量化」面板，确认标题下方显示 `Tavo · Python MCP`。
2. 用 `callTool(name, args)` 按工具原名调用。处理拒绝时的 `null`、工具返回的 `isError` 和连接异常。[TavoJS MCP 接口](https://docs.tavoai.dev/cn/guides/javascript-api/) · [Tavo 1.15.0 接口证据](../../tavo-1-0-beta-skill/references/40-tavo-1150-mcp-evidence.md)

### 4. 验收与排错

1. **插件调用。**打开「模型配置」确认能读取列表。空列表表示当前后端尚无模型配置。首次切换到 Python 后端时，配置向量和重排模型，授权后分别使用「测试连接」核对返回。
2. **业务验收。**使用一条虚构世界书条目，例如标题「白塔灯」、正文「白塔灯在入夜后照亮北港」。在「世界书向量」中勾选并生成索引，在「重排发送」选择已授权模型并设置包含该书的注入规则。发送匹配问题，例如「北港入夜后由什么照亮？」，到 Tavo 上下文日志检查「插件」块的正文、数量、顺序和位置。SQLite 保存索引、正文及模型密钥，使用测试数据并保护数据库及备份。
3. **离线行为。**在可中断的测试环境停止后端再发一轮，预期聊天继续生成并跳过本轮注入。重启后仅当实际端口变了才更新连接，再重开面板确认业务调用恢复。

连接列表缺少服务时，检查后端是否仍在运行、Tavo 是否启用了正确地址，以及工具目录是否包含业务工具。列表可读但调用失败时，检查脚本权限、用户确认、工具返回和后端日志。模型连接失败时，从运行 Python 的环境检查模型端点、DNS 和鉴权。索引成功但未注入时，检查勾选范围、有效索引、注入开关和上下文日志。

世界书向量化的电脑实测已确认 MCP 工具可发现、模型配置可读取及面板可切换为 `Tavo · Python MCP`。该次电脑联调的模型配置为空，真实模型调用、建索引、检索注入和离线行为仍需按上述步骤验收。
