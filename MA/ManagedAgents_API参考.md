# 火山方舟 · Managed Agents API 参考

> 按官方目录收录 9 个资源组、119 页。点击接口名查看原文，每页附官方来源。

## 目录

### Agents（7 页）

- [创建智能体](#doc-2555910)
- [查询智能体列表](#doc-2555912)
- [查询智能体详情](#doc-2555914)
- [更新智能体](#doc-2555916)
- [查询智能体版本列表](#doc-2555920)
- [归档智能体](#doc-2798352)
- [删除智能体](#doc-2555918)

### Environments（31 页）

- [创建环境](#doc-2555922)
- [查询环境列表](#doc-2555924)
- [查询环境详情](#doc-2555927)
- [更新环境](#doc-2555928)
- [归档环境](#doc-2798353)
- [删除环境](#doc-2555930)
- [沙箱实例 / 沙箱快照 / 创建沙箱快照](#doc-2856965)
- [沙箱实例 / 沙箱快照 / 查询沙箱快照列表](#doc-2856966)
- [沙箱实例 / 沙箱快照 / 删除沙箱快照](#doc-2856968)
- [沙箱实例 / 沙箱快照 / 查询沙箱快照详情](#doc-2856967)
- [沙箱实例 / 沙箱快照 / 从沙箱快照恢复实例](#doc-2856969)
- [沙箱实例 / 沙箱指标 / 批量查询沙箱最新指标](#doc-2856970)
- [沙箱实例 / 沙箱指标 / 查询沙箱实例的历史指标](#doc-2856971)
- [沙箱实例 / 创建独立沙箱实例](#doc-2856956)
- [沙箱实例 / 更新沙箱实例](#doc-2856959)
- [沙箱实例 / 查询沙箱实例列表](#doc-2856957)
- [沙箱实例 / 查询沙箱实例详情](#doc-2856958)
- [沙箱实例 / 删除沙箱实例](#doc-2856960)
- [沙箱实例 / 暂停沙箱实例](#doc-2856961)
- [沙箱实例 / 恢复沙箱实例](#doc-2856962)
- [沙箱实例 / 查询沙箱实例事件](#doc-2856964)
- [沙箱实例 / 获取沙箱终端](#doc-2856963)
- [环境构建 / 构建环境](#doc-2856976)
- [环境构建 / 查询环境构建历史](#doc-2856977)
- [自建 Worker / 长轮询拉取待执行 Work](#doc-2650665)
- [自建 Worker / 认领 Work](#doc-2650666)
- [自建 Worker / 续租 Work](#doc-2650670)
- [自建 Worker / 查询 Work 队列状态](#doc-2650672)
- [自建 Worker / 停止 Work](#doc-2650671)
- [自建 Worker / 查询 Work 列表](#doc-2650667)
- [自建 Worker / 查询 Work 详情](#doc-2650668)

### Sessions（22 页）

- [创建会话](#doc-2555932)
- [查询会话列表](#doc-2555934)
- [查询会话详情](#doc-2555937)
- [更新会话标题和标签](#doc-2555939)
- [升级会话](#doc-2673930)
- [归档会话](#doc-2798354)
- [删除会话](#doc-2555940)
- [会话任务 / 查询会话任务](#doc-2733250)
- [会话任务 / 查询会话任务列表](#doc-2733249)
- [会话任务 / 取消会话任务](#doc-2733251)
- [会话事件 / 发送会话事件](#doc-2555944)
- [会话事件 / 查询会话事件列表](#doc-2555942)
- [会话事件 / 流式获取会话事件](#doc-2555946)
- [会话事件 / 会话事件结构参考](#doc-2702314)
- [会话资源 / 添加会话资源](#doc-2555948)
- [会话资源 / 查询会话资源列表](#doc-2555950)
- [会话资源 / 查询会话资源](#doc-2555952)
- [会话线程 / 查询线程列表](#doc-2555953)
- [会话线程 / 查询线程详情](#doc-2555954)
- [会话线程 / 查询线程事件列表](#doc-2555955)
- [会话线程 / 流式获取线程事件](#doc-2555956)
- [分叉会话](#doc-2856978)

### Webhooks（12 页）

- [创建 Webhook 接入点](#doc-2780805)
- [查询 Webhook 接入点列表](#doc-2780806)
- [查询 Webhook 接入点详情](#doc-2780807)
- [更新 Webhook 接入点](#doc-2780808)
- [启用 Webhook 接入点](#doc-2780810)
- [删除 Webhook 接入点](#doc-2780809)
- [停用 Webhook 接入点](#doc-2780811)
- [重置 Webhook 签名密钥](#doc-2780813)
- [发送 Webhook 测试事件](#doc-2780812)
- [查询 Webhook 事件详情](#doc-2780815)
- [查询 Webhook 事件列表](#doc-2780814)
- [Webhook 事件结构参考](#doc-2780816)

### Vaults（10 页）

- [创建保管库](#doc-2555957)
- [查询保管库列表](#doc-2555958)
- [查询保管库详情](#doc-2555959)
- [更新保管库](#doc-2555960)
- [删除保管库](#doc-2555961)
- [凭证管理 / 创建凭证](#doc-2555962)
- [凭证管理 / 查询凭证列表](#doc-2555963)
- [凭证管理 / 查询凭证详情](#doc-2555964)
- [凭证管理 / 更新凭证](#doc-2555965)
- [凭证管理 / 删除凭证](#doc-2555966)

### Memory Stores（11 页）

- [创建记忆库](#doc-2555968)
- [查询记忆库列表](#doc-2555969)
- [查询记忆库详情](#doc-2555970)
- [更新记忆库](#doc-2555971)
- [删除记忆库](#doc-2555972)
- [记忆条目 / 创建记忆](#doc-2555973)
- [记忆条目 / 批量创建记忆](#doc-2555974)
- [记忆条目 / 查询记忆列表](#doc-2555975)
- [记忆条目 / 查询记忆详情](#doc-2555976)
- [记忆条目 / 更新记忆](#doc-2555977)
- [记忆条目 / 删除记忆](#doc-2555978)

### Dreams（4 页）

- [创建 Dream](#doc-2709556)
- [查询 Dream 列表](#doc-2709557)
- [查询 Dream](#doc-2709558)
- [取消 Dream](#doc-2709559)

### Skills（12 页）

- [创建技能](#doc-2555979)
- [查询技能列表](#doc-2702207)
- [查询技能详情](#doc-2555980)
- [设置技能内容保护](#doc-2702208)
- [删除技能](#doc-2702209)
- [创建新版本的技能](#doc-2702210)
- [查询技能的版本列表](#doc-2702211)
- [查询指定版本的技能](#doc-2702212)
- [删除指定版本的技能](#doc-2702213)
- [下载指定版本的技能](#doc-2702214)
- [扫描 GitHub 技能](#doc-2702215)
- [导入 GitHub 技能](#doc-2702216)

### Deployments（10 页）

- [创建 Deployment](#doc-2781354)
- [更新 Deployment](#doc-2781357)
- [查询 Deployment 详情](#doc-2781356)
- [查询 Deployment 列表](#doc-2781355)
- [恢复 Deployment](#doc-2781359)
- [暂停 Deployment](#doc-2781358)
- [归档 Deployment](#doc-2781360)
- [立即运行 Deployment](#doc-2781361)
- [查询 Deployment Run 列表](#doc-2781362)
- [查询 Deployment Run 详情](#doc-2781363)

---

<a id="doc-2555910"></a>

## Agents / 创建智能体

> 来源：[https://docs.volcengine.com/docs/82379/2555910?lang=zh](https://docs.volcengine.com/docs/82379/2555910?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/agents`

创建一个可复用、可版本化的托管智能体。创建成功后返回智能体 ID，可用于创建会话。单个账号最多可创建 1000 个 Agent。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Body 参数

**model** `object` `必选`  |  模型配置

智能体使用的模型配置。

* 各运行参数的支持范围和默认行为以所选模型为准。

* 传入模型不支持的取值时，服务端返回 400 `InvalidParameter`。

* 创建 Seedance Managed Agent 时，需满足以下模型要求：

   * 必须填写 `model.id`。可用模型以控制台的 Seedance Managed Agent 创建页面为准；本文不固定具体模型 ID。

   * 所选模型必须支持 Managed Agent 推理和 `reasoning_effort: high`。`reasoning_effort` 省略时，服务端自动补齐为 `high`；填写其他值时，服务端返回 400 `InvalidParameter`。

* **模型参数支持**：详情请参见 [模型支持的参数列表](https://ark.volcengine.com/region:cn-beijing/docs/model-parameter-support)。

> **注意**

> 所填模型 ID 或推理接入点 ID 对应的模型请从 Managed Agents 控制台提供的模型中选择，或参见 [模型支持的参数列表](https://ark.volcengine.com/region:cn-beijing/docs/model-parameter-support) 。使用推理接入点 ID 时，该接入点必须属于当前项目；否则，服务端返回 400 `InvalidParameter`。

**id** `string` `必选`  |  模型或接入点 ID

`model.id`

智能体调用的模型 ID 或推理接入点 ID。例如模型 ID `doubao-seed-2-1-pro-260628`，或推理接入点 ID `ep-20260907123456-abcd1`。

**reasoning_effort** `string`  |  推理投入档位

`model.reasoning_effort`

模型在深度思考时使用的推理投入档位。可选值：`none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max`。

**service_tier** `string`  |  推理服务档位

`model.service_tier`

模型调用使用的推理服务档位。可选值：`auto`、`default`、`fast`。

**speed** `string`  |  推理速度档位

`model.speed`

模型使用的推理速度档位。

**thinking** `string`  |  深度思考

`model.thinking`

模型的深度思考模式。`auto` 表示由模型决定是否启用深度思考。取值：`enabled` / `disabled` / `auto`。

**name** `string` `必选`  |  智能体名称

智能体名称，用于识别和管理创建的智能体，长度为 1～256 个字符。

**base_agent** `string` `默认值 ark_agent_preview`  |  基础 Agent 类型

基础 Agent 类型。

* `ark_agent_preview`：创建通用 Agent。

* `ultra_vision_agent_preview`：创建 Seedance Managed Agent。

该字段在创建后不能修改。 已创建的通用 Agent 不能直接变更为 Seedance Managed Agent，需要重新创建 Seedance Managed Agent。

> **注意**

> 设置为 `ultra_vision_agent_preview` 前，需要开通 Seedance Managed Agent 使用权限。

**context_management** `object[]`  |  上下文管理

配置智能体的自定义上下文管理策略，最多传入一项。

省略、传 `null` 或 `[]` 时不保存自定义策略，由运行时使用默认行为，不表示关闭自动压缩。

**type** `string` `必选`  |  策略类型

`context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`context_management.compact_threshold`

用户配置的自动压缩触发阈值，单位为 token。省略或传 `null` 时不保存自定义阈值，由运行时使用默认行为。

**最小值**：`50000`

**instructions** `string`  |  摘要指令

`context_management.instructions`

生成压缩摘要时使用的自定义指令。省略、传 `null` 或空字符串时不保存自定义指令；非空值不能仅包含空白字符。

**description** `string`  |  智能体描述

智能体描述，说明智能体的用途和能力，最大 2048 字符。

**display_name** `string`  |  展示名称

智能体展示名称，最多 256 个字符。省略或传空字符串时，响应中不返回该字段。

**mcp_servers** `object[]`  |  MCP 服务配置

配置给智能体使用的 MCP 服务列表，最多 20 项。

**type** `string` `必选`  |  接入方式

`mcp_servers.type`

MCP 服务的接入方式。

取值固定为 `url`。

**url** `string` `必选`  |  服务地址

`mcp_servers.url`

MCP 服务的访问地址。同一智能体内不能配置重复的 MCP 服务地址。

**name** `string`  |  MCP 服务名称

`mcp_servers.name`

MCP 服务名称，最长 255 个字符，用于在当前 Agent 中识别该服务；配置 MCP 工具集时，`tools[].mcp_server_name` 必须填写此名称。

* 省略名称或名称不符合命名规则时，服务端根据 `url` 生成名称。

* 服务端会将符合命名规则的名称转换为小写。

* 多个名称冲突时，服务端为后续名称添加数字后缀。

**metadata** `object`  |  自定义元数据

用户自定义元数据，键值对形式，最多支持 16 个键；key 长度不超过 64 字符，value 长度不超过 512 字符。

**multiagent** `object`  |  多智能体配置

多智能体协作配置，最多支持 20 个子智能体。

**type** `string` `必选`  |  协作模式

`multiagent.type`

多智能体协作模式：

* `multiagent_20261001`：使用 `subagents` 配置预定义 Agent、Self（`type` 为 `self`）和 Inline Agent。

* `coordinator`：使用 `agents` 配置预定义 Agent 或 Self（`type` 为 `self`）；预定义 Agent 按叶子 Agent 处理。

**agents** `object[]`  |  子智能体列表

`multiagent.agents`

`coordinator` 使用该字段配置子智能体列表，支持预定义 Agent 和 Self，最多 20 项。`multiagent_20261001` 不使用该字段，此时必须省略或传空数组。

**type** `string` `必选`  |  子智能体来源

`multiagent.agents.type`

子智能体来源：

* `agent`：引用已存在的智能体。

   * 用于 `multiagent_20261001.predefined_agents` 时，被引用智能体也使用 `multiagent_20261001`，才能在 Session 深度限制内继续展开其成员配置。

   * 被引用智能体使用 `coordinator` 时，按叶子成员处理。

* `self`：复用拥有当前成员列表的智能体配置，但不继承其成员列表。可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`。

**id** `string`  |  智能体 ID

`multiagent.agents.id`

被引用智能体的 ID。`type` 为 `agent` 时，用于指定参与协作的已有智能体，必须填写；`type` 为 `self` 时，当前智能体使用自身配置参与协作，不填写该字段。

**version** `integer`  |  智能体版本

`multiagent.agents.version`

被引用智能体的版本号。省略时使用最新版本。

**subagents** `object`  |  Subagent 配置

`multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，使用该字段配置 Subagent。`type` 为 `coordinator` 时省略。

**type** `string` `必选`  |  Subagent 开关

`multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。`enabled` 表示允许，`disabled` 表示关闭。

**inline_agents** `object`  |  Inline Agent 配置

`multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。省略时由服务端使用当前默认策略。

**type** `string` `必选`  |  Inline Agent 开关

`multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`multiagent.subagents.predefined_agents`

预定义 Agent 和 Self 列表，最多 20 项。省略或传空数组表示不配置预定义成员。

**type** `string` `必选`  |  子智能体来源

`multiagent.subagents.predefined_agents.type`

子智能体来源：

* `agent`：引用已存在的智能体。

   * 用于 `multiagent_20261001.predefined_agents` 时，被引用智能体也使用 `multiagent_20261001`，才能在 Session 深度限制内继续展开其成员配置。

   * 被引用智能体使用 `coordinator` 时，按叶子成员处理。

* `self`：复用拥有当前成员列表的智能体配置，但不继承其成员列表。可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`。

**id** `string`  |  智能体 ID

`multiagent.subagents.predefined_agents.id`

被引用智能体的 ID。`type` 为 `agent` 时，用于指定参与协作的已有智能体，必须填写；`type` 为 `self` 时，当前智能体使用自身配置参与协作，不填写该字段。

**version** `integer`  |  智能体版本

`multiagent.subagents.predefined_agents.version`

被引用智能体的版本号。省略时使用最新版本。

**scene** `string` `默认值 default`  |  场景标记

智能体所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

> **说明**

> 省略时视为 `default`；传入其他值会被拒绝。

**skills** `object[]`  |  技能配置

绑定到智能体的技能列表，最多支持 50 个技能。未指定技能版本时，使用该技能的最新版本。

**skill_id** `string` `必选`  |  技能 ID

`skills.skill_id`

要绑定到智能体的技能 ID。

**type** `string` `必选`  |  技能来源

`skills.type`

技能来源。

* `ark`：方舟预置技能。

* `skill_hub`：来自 SkillHub 的公共技能。

* `custom`：当前账号通过 Skills API 创建的自定义技能。

**version** `string`  |  技能版本

`skills.version`

要绑定的技能版本号。省略时使用该技能的最新版本。

**system** `string`  |  系统提示词

系统提示词，定义智能体的角色和行为规则，最大 100000 字符。

创建 Seedance Managed Agent 时，该字段用于定义视觉创作任务中的角色、工作方式和输出要求。

**tags** `object[]`  |  标签列表

用户自定义标签列表，最多填写 50 项。同一请求内，标签键不能重复。

**key** `string` `必选`  |  标签键

`tags.key`

标签键，用于分类和检索，长度为 1～128 个字符，且不能以 `volc:` 或 `maas:` 开头。

**value** `string`  |  标签值

`tags.value`

标签对应的值，最长 256 个字符。

**tools** `object[]`  |  工具配置

配置给智能体使用的工具列表，最多支持 128 个工具。

* 内置工具集和 MCP 工具可通过 `configs` 和 `default_config` 设置启用状态及权限策略。

* MCP 工具通过 `mcp_server_name` 关联 `mcp_servers[].name`。

* 自定义工具需填写名称、功能描述和输入参数定义。

* 创建 Seedance Managed Agent 时，必须同时配置基础工具集和多模态工具集。基础工具集使用 `agent_toolset_20260916`；多模态工具集使用 `agent_toolset_multimodal_20260825`。

* 多模态工具集中必须启用 `image_generate`、`visual_search`、`general_search` 和 `compose_video`；`video_generate` 可按需启用。

* 启用 `general_search` 时，必须关闭基础工具集中的 `web_search`。

**type** `string` `必选`  |  工具类型

`tools.type`

工具类型。

* `agent_toolset_20260916`：使用方舟内置的 `bash`、`edit`、`read`、`write`、`glob`、`grep`、`web_fetch` 和 `web_search` 工具。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：使用指定 MCP 服务提供的工具。

* `custom`：使用由客户端执行的自定义工具。

   可选值：`agent_toolset_20260401`、`agent_toolset_20260701`、`agent_toolset_20260916`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置列表

`tools.configs`

按工具名称设置工具的启用状态和权限策略。

**name** `string` `必选`  |  工具名称

`tools.configs.name`

工具配置对应的工具名称。

**enabled** `boolean`  |  是否启用

`tools.configs.enabled`

是否启用此工具。

**models** `object[]`  |  工具模型列表

`tools.configs.models`

图片生成或视频生成工具使用的模型 ID 或推理接入点 ID 列表。省略时，服务端为已启用的生成工具绑定平台默认模型，并在响应中返回实际绑定结果。

> **说明**

> 最多填写 10 项，且同一工具配置内的 ID 不能重复。配置多项时，必须且只能将一项的 `default` 设置为 `true`。

**id** `string` `必选`  |  模型或接入点 ID

`tools.configs.models.id`

图片生成或视频生成工具调用的模型 ID 或推理接入点 ID。

> **注意**

> 所填模型 ID 或推理接入点 ID 对应的模型必须支持当前图片生成或视频生成工具。使用推理接入点 ID 时，该接入点必须属于当前项目；否则，服务端返回 400 `InvalidParameter`。

**default** `boolean` `默认值 false`  |  是否为默认模型

`tools.configs.models.default`

是否作为该工具的默认模型。配置多个模型或接入点时，必须且只能将一项设置为 `true`。

**name** `string`  |  模型名称

`tools.configs.models.name`

模型名称，仅用于展示，可省略。

**version** `string`  |  模型版本

`tools.configs.models.version`

模型版本，仅用于展示，可省略。

**permission_policy** `object`  |  权限策略

`tools.configs.permission_policy`

该工具使用的权限策略。

**type** `string` `必选`  |  策略类型

`tools.configs.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**default_config** `object`  |  默认工具配置

`tools.default_config`

未在 `configs` 中单独配置的工具所使用的默认启用状态和权限策略。

**enabled** `boolean`  |  是否启用

`tools.default_config.enabled`

是否默认启用未在 `configs` 中单独配置的工具。

* `true`：表示默认启用。

* `false`：表示默认禁用。

**permission_policy** `object`  |  权限策略

`tools.default_config.permission_policy`

未在 `configs` 中单独配置的工具所使用的默认权限策略。

**type** `string` `必选`  |  策略类型

`tools.default_config.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**description** `string`  |  自定义工具描述

`tools.description`

说明自定义工具的功能和适用场景，供模型判断何时调用该工具。

> **说明**

> `type` 为 `custom` 时必填，长度为 1～10000 个字符。

**input_schema** `object`  |  输入参数定义

`tools.input_schema`

定义自定义工具的输入参数及其约束。

> **注意**

* > 创建 Agent 时，服务端会确认 `input_schema.type` 为 `object`，并确认 `input_schema.properties` 是 JSON 对象，但不会逐项检查其中的属性定义。

* > 运行 Session 时，服务端会检查完整的 `input_schema` 是否为合法 JSON Schema。创建 Agent 成功不代表该 Schema 一定可以正常运行。

* > 模型生成的工具调用参数只会校验是否为合法 JSON。执行自定义工具前，你的应用应按 `input_schema` 再次校验参数。

**properties** `object`  |  参数属性定义

`tools.input_schema.properties`

自定义工具输入参数的 JSON Schema 属性映射。键为参数名，值为对应参数的 JSON Schema 子对象。请确保每个属性定义均符合 JSON Schema。

常用关键字包括：

* `type`：参数类型，如 `string`、`number`、`integer`、`boolean`、`array` 或 `object`。

* `description`：参数的用途说明，供模型理解并生成参数。

* `enum`：参数允许使用的值。

* `items`：数组元素的 JSON Schema。

* **对象结构关键字**：用于声明对象的子字段及必填字段，包括 `properties` 和 `required`。

* **数值范围关键字**：用于声明数值参数的取值范围，包括 `minimum` 和 `maximum`。

示例：

```JSON
{ "city": { "type": "string", "description": "城市名称" }, "hours": { "type": "integer", "description": "预报时长，单位为小时", "minimum": 1, "maximum": 72 } }
```

**required** `string[]`  |  必填参数名称列表

`tools.input_schema.required`

自定义工具输入中必填的参数名称列表。列表中的每个名称必须与 `properties` 中定义的参数名称一致。

**type** `string` `默认值 object`  |  Schema 类型

`tools.input_schema.type`

指定 JSON Schema 的顶层类型，仅支持 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`tools.mcp_server_name`

MCP 工具所属的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`tools.name`

自定义工具的名称。

> **说明**

> `type` 为 `custom` 时必填。长度为 1～128 个字符，只能包含字母、数字、下划线和连字符，且同一 Agent 内的自定义工具名称不能重复。

## 响应参数

**created_at** `string`  |  创建时间

智能体创建时间，采用 RFC 3339 格式的 UTC 时间。

**id** `string`  |  智能体 ID

智能体唯一标识，以 `agent-` 开头。查询、更新或删除智能体，以及创建会话时，需要使用该值。

**name** `string`  |  智能体名称

用于识别和管理智能体的名称。

**type** `string`  |  对象类型

返回对象的类型，表示该对象为智能体。

取值固定为 `agent`。

**updated_at** `string`  |  更新时间

智能体最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**version** `integer`  |  版本号

本次创建的智能体版本号。

**archived_at** `string`  |  归档时间

智能体首次归档的时间，采用 RFC 3339 格式的 UTC 时间。智能体未归档时，不返回该字段。

**base_agent** `string`  |  基础 Agent 类型

智能体使用的基础 Agent 类型。 Seedance Managed Agent 返回 `ultra_vision_agent_preview`。

可选值：`ark_agent_preview`、`ultra_vision_agent_preview`。

**context_management** `object[]`  |  上下文管理

智能体版本的上下文管理策略。创建、更新或查询 Agent 的响应会在未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Agent 版本。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体描述

智能体的用途、能力范围和适用场景。

**display_name** `string`  |  展示名称

智能体的展示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

智能体已配置的 MCP 服务列表。

**name** `string`  |  MCP 服务名称

`mcp_servers.name`

用于标识 MCP 服务的名称。

**type** `string`  |  接入方式

`mcp_servers.type`

MCP 服务的接入方式。

取值固定为 `url`。

**url** `string`  |  服务地址

`mcp_servers.url`

MCP 服务的访问地址。

**metadata** `object`  |  自定义元数据

智能体的自定义键值对元数据。

**model** `object`  |  模型配置

智能体使用的模型配置。

**id** `string`  |  模型或接入点 ID

`model.id`

智能体调用的模型 ID 或推理接入点 ID。例如模型 ID `doubao-seed-2-1-pro-260628`，或推理接入点 ID `ep-20260907123456-abcd1`。

**reasoning_effort** `string`  |  推理投入档位

`model.reasoning_effort`

模型在深度思考时使用的推理投入档位。可选值：`none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max`。

**service_tier** `string`  |  推理服务档位

`model.service_tier`

模型调用使用的推理服务档位。可选值：`auto`、`default`、`fast`。

**speed** `string`  |  推理速度档位

`model.speed`

模型使用的推理速度档位。

**thinking** `string`  |  深度思考

`model.thinking`

模型的深度思考模式。`auto` 表示由模型决定是否启用深度思考。取值：`enabled` / `disabled` / `auto`。

**multiagent** `object`  |  多智能体配置

智能体与子智能体之间的协作配置。

**type** `string`  |  协作模式

`multiagent.type`

多智能体协作模式：

* `multiagent_20261001`：使用 `subagents` 配置预定义 Agent、Self（`type` 为 `self`）和 Inline Agent。

* `coordinator`：使用 `agents` 配置预定义 Agent 或 Self（`type` 为 `self`）。

**agents** `object[]`  |  子智能体列表

`multiagent.agents`

当 `type` 为 `coordinator` 时，返回子智能体列表；`type` 为 `multiagent_20261001` 时，返回空数组或省略该字段。

**type** `string`  |  子智能体来源

`multiagent.agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不填写 `id` 和 `version`。

**id** `string`  |  智能体 ID

`multiagent.agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`multiagent.agents.version`

被引用智能体的版本号。

**subagents** `object`  |  Subagent 配置

`multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回 Subagent 配置。

**type** `string`  |  Subagent 开关

`multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`multiagent.subagents.predefined_agents`

预定义 Agent 和 Self 列表。

**type** `string`  |  子智能体来源

`multiagent.subagents.predefined_agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不填写 `id` 和 `version`。

**id** `string`  |  智能体 ID

`multiagent.subagents.predefined_agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`multiagent.subagents.predefined_agents.version`

被引用智能体的版本号。

**scene** `string`  |  场景标记

智能体所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  技能列表

智能体已绑定的技能列表。

**type** `string`  |  技能来源

`skills.type`

技能来源。

* `ark`：方舟预置技能。

* `skill_hub`：来自 SkillHub 的公共技能。

* `custom`：当前账号通过 Skills API 创建的自定义技能。

**display_name** `string`  |  技能展示名称

`skills.display_name`

Agent 当前使用的 Skill 版本展示名称。对应版本未设置展示名称时不返回。

**skill_id** `string`  |  技能 ID

`skills.skill_id`

绑定到智能体的技能 ID。

**version** `string`  |  技能版本

`skills.version`

绑定到智能体的技能版本号。

**system** `string`  |  系统提示词

您为智能体配置并保存的系统提示词，用于定义智能体的角色和行为要求。

**tags** `object[]`  |  标签列表

智能体的标签列表。

**key** `string`  |  标签键

`tags.key`

标签键，用于分类和检索。

**value** `string`  |  标签值

`tags.value`

标签对应的值。

**tools** `object[]`  |  工具列表

您为智能体配置的工具列表。

**type** `string`  |  工具类型

`tools.type`

工具类型。各取值含义如下：

* `agent_toolset_20260916`：使用方舟内置的 `bash`、`edit`、`read`、`write`、`glob`、`grep`、`web_fetch` 和 `web_search` 工具。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：使用指定 MCP 服务提供的工具。

* `custom`：使用由客户端执行的自定义工具。

   可选值：`agent_toolset_20260401`、`agent_toolset_20260701`、`agent_toolset_20260916`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置列表

`tools.configs`

按工具名称设置工具的启用状态和权限策略。

**name** `string`  |  工具名称

`tools.configs.name`

工具配置对应的工具名称。

**enabled** `boolean`  |  是否启用

`tools.configs.enabled`

是否启用此工具。

**models** `object[]`  |  工具模型列表

`tools.configs.models`

服务端返回的图片生成或视频生成工具实际绑定模型列表。

**id** `string`  |  模型或接入点 ID

`tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`tools.configs.permission_policy`

该工具使用的权限策略。

**type** `string`  |  策略类型

`tools.configs.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**default_config** `object`  |  默认工具配置

`tools.default_config`

未在 `configs` 中单独配置的工具所使用的默认启用状态和权限策略。

**enabled** `boolean`  |  是否启用

`tools.default_config.enabled`

是否默认启用未在 `configs` 中单独配置的工具。

* `true`：表示默认启用。

* `false`：表示默认禁用。

**permission_policy** `object`  |  权限策略

`tools.default_config.permission_policy`

未在 `configs` 中单独配置的工具所使用的默认权限策略。

**type** `string`  |  策略类型

`tools.default_config.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**description** `string`  |  自定义工具描述

`tools.description`

说明自定义工具的功能和适用场景，供模型判断何时调用该工具。

**input_schema** `object`  |  输入参数定义

`tools.input_schema`

返回 Agent 中保存的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`tools.input_schema.properties`

返回 Agent 中保存的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`tools.mcp_server_name`

MCP 工具所属的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`tools.name`

自定义工具的名称。

---

<a id="doc-2555912"></a>

## Agents / 查询智能体列表

> 来源：[https://docs.volcengine.com/docs/82379/2555912?lang=zh](https://docs.volcengine.com/docs/82379/2555912?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/agents`

分页查询当前账号下的智能体。支持按归档状态、创建时间、名称和展示名称筛选，结果按创建时间从新到旧排列。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**created_at_gte** `string`  |  创建时间下界

按创建时间筛选，返回创建时间大于等于该值的智能体。使用 RFC 3339 格式的 UTC 时间。

**created_at_lte** `string`  |  创建时间上界

按创建时间筛选，返回创建时间小于等于该值的智能体。使用 RFC 3339 格式的 UTC 时间。

**display_name** `string`  |  展示名称

按智能体展示名称模糊匹配。与其他筛选参数同时传入时，返回同时满足所有条件的智能体。

**include_archived** `boolean` `默认值 false`  |  包含已归档智能体

是否在结果中包含已归档智能体。省略或设为 `false` 时，只返回未归档智能体；设为 `true` 时，同时返回已归档和未归档智能体。

**limit** `integer` `默认值 20`  |  每页数量

每页返回的数量。

**取值范围**：`[1, 100]`

**name** `string`  |  智能体名称

按智能体名称模糊匹配。与其他筛选参数同时传入时，返回同时满足所有条件的智能体。

**page** `string`  |  下一页标识

下一页标识。

* 首次请求时省略。

* 后续请求将上一页响应中的 `next_page` 原样传入。

* 该值不是页码，请勿解析或修改。

* 连续翻页时，应保持其他筛选参数不变。

**scene** `string`  |  场景标记

按业务场景过滤，只返回指定场景的智能体。省略或传空值时不过滤。

常用值为 `default` 和 `dreams`。传入其他值不会报错，但会返回空列表。

## 响应参数

**data** `object[]`  |  智能体列表

当前页返回的智能体列表；无命中时返回空数组`[]`

**created_at** `string`  |  创建时间

`data.created_at`

智能体创建时间，采用 RFC 3339 格式。

**id** `string`  |  智能体 ID

`data.id`

智能体唯一标识，以 `agent-` 开头。创建会话或管理智能体时，需要使用该值。

**name** `string`  |  智能体名称

`data.name`

用于识别和管理智能体的名称。

**type** `string`  |  对象类型

`data.type`

返回对象的类型，表示该对象为智能体。

取值固定为 `agent`。

**updated_at** `string`  |  更新时间

`data.updated_at`

智能体最后更新时间，采用 RFC 3339 格式。

**version** `integer`  |  版本号

`data.version`

智能体配置版本号。

**archived_at** `string`  |  归档时间

`data.archived_at`

智能体首次归档的时间，采用 RFC 3339 格式的 UTC 时间。智能体未归档时，不返回该字段。

**base_agent** `string`  |  基础 Agent 类型

`data.base_agent`

智能体创建时确定的基础 Agent 类型。 Seedance Managed Agent 返回 `ultra_vision_agent_preview`。

可选值：`ark_agent_preview`、`ultra_vision_agent_preview`。

**context_management** `object[]`  |  上下文管理

`data.context_management`

智能体版本的上下文管理策略。创建、更新或查询 Agent 的响应会在未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Agent 版本。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`data.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`data.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`data.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体描述

`data.description`

智能体的用途、能力范围和适用场景。

**display_name** `string`  |  展示名称

`data.display_name`

智能体的展示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

`data.mcp_servers`

智能体已配置的 MCP 服务列表。

**name** `string`  |  MCP 服务名称

`data.mcp_servers.name`

用于标识 MCP 服务的名称。

**type** `string`  |  接入方式

`data.mcp_servers.type`

MCP 服务的接入方式。

取值固定为 `url`。

**url** `string`  |  服务地址

`data.mcp_servers.url`

MCP 服务的访问地址。

**metadata** `object`  |  自定义元数据

`data.metadata`

智能体的自定义键值对元数据。

**model** `object`  |  模型配置

`data.model`

智能体使用的模型配置。

**id** `string`  |  模型或接入点 ID

`data.model.id`

智能体调用的模型 ID 或推理接入点 ID。例如模型 ID `doubao-seed-2-1-pro-260628`，或推理接入点 ID `ep-20260907123456-abcd1`。

**reasoning_effort** `string`  |  推理投入档位

`data.model.reasoning_effort`

模型在深度思考时使用的推理投入档位。可选值：`none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max`。

**service_tier** `string`  |  推理服务档位

`data.model.service_tier`

模型调用使用的推理服务档位。可选值：`auto`、`default`、`fast`。

**speed** `string`  |  推理速度档位

`data.model.speed`

模型使用的推理速度档位。可选值：`standard`、`fast`。

**thinking** `string`  |  深度思考

`data.model.thinking`

模型的深度思考模式。`auto` 表示由模型决定是否启用深度思考。取值：`enabled` / `disabled` / `auto`。

**multiagent** `object`  |  多智能体配置

`data.multiagent`

智能体与子智能体之间的协作配置。

**type** `string`  |  协作模式

`data.multiagent.type`

多智能体协作模式：

* `multiagent_20261001`：使用 `subagents` 配置预定义 Agent、Self 和 Inline Agent。

* `coordinator`：使用 `agents` 配置预定义 Agent 或 Self。

**agents** `object[]`  |  子智能体列表

`data.multiagent.agents`

当 `type` 为 `coordinator` 时，返回子智能体列表；`type` 为 `multiagent_20261001` 时，返回空数组或省略该字段。

**type** `string`  |  子智能体来源

`data.multiagent.agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不返回 `id` 和 `version`。

**display_name** `string`  |  成员智能体展示名称

`data.multiagent.agents.display_name`

成员智能体的展示名称。被引用智能体不存在时，不返回该字段。

**id** `string`  |  智能体 ID

`data.multiagent.agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`data.multiagent.agents.version`

被引用智能体的版本号。

**subagents** `object`  |  Subagent 配置

`data.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回 Subagent 配置。

**type** `string`  |  Subagent 开关

`data.multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`data.multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`data.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`data.multiagent.subagents.predefined_agents`

预定义 Agent 和 Self 列表。

**type** `string`  |  子智能体来源

`data.multiagent.subagents.predefined_agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不返回 `id` 和 `version`。

**display_name** `string`  |  成员智能体展示名称

`data.multiagent.subagents.predefined_agents.display_name`

成员智能体的展示名称。被引用智能体不存在时，不返回该字段。

**id** `string`  |  智能体 ID

`data.multiagent.subagents.predefined_agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`data.multiagent.subagents.predefined_agents.version`

被引用智能体的版本号。

**scene** `string`  |  场景标记

`data.scene`

智能体所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  技能列表

`data.skills`

智能体已绑定的技能列表。

**type** `string`  |  技能来源

`data.skills.type`

技能来源。

* `ark`：方舟预置技能。

* `skill_hub`：来自 SkillHub 的公共技能。

* `custom`：当前账号通过 Skills API 创建的自定义技能。

**display_name** `string`  |  技能展示名称

`data.skills.display_name`

Agent 当前使用的 Skill 版本展示名称。对应版本未设置展示名称时不返回。

**skill_id** `string`  |  技能 ID

`data.skills.skill_id`

绑定到智能体的技能 ID。

**version** `string`  |  技能版本

`data.skills.version`

绑定到智能体的技能版本号。

**system** `string`  |  系统提示词

`data.system`

您为智能体配置并保存的系统提示词，用于定义智能体的角色和行为要求。

**tags** `object[]`  |  标签列表

`data.tags`

智能体的标签列表。

**key** `string`  |  标签键

`data.tags.key`

标签键，用于分类和检索。

**value** `string`  |  标签值

`data.tags.value`

标签对应的值。

**tools** `object[]`  |  工具列表

`data.tools`

您为智能体配置的工具列表。

**type** `string`  |  工具类型

`data.tools.type`

工具类型。

* `agent_toolset_20260916`：使用方舟内置的 `bash`、`edit`、`read`、`write`、`glob`、`grep`、`web_fetch` 和 `web_search` 工具。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：使用指定 MCP 服务提供的工具。

* `custom`：使用由客户端执行的自定义工具。

   可选值：`agent_toolset_20260401`、`agent_toolset_20260701`、`agent_toolset_20260916`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置列表

`data.tools.configs`

按工具名称设置工具的启用状态和权限策略。

**name** `string`  |  工具名称

`data.tools.configs.name`

工具配置对应的工具名称。

**enabled** `boolean`  |  是否启用

`data.tools.configs.enabled`

是否启用此工具。

**models** `object[]`  |  工具模型列表

`data.tools.configs.models`

图片生成或视频生成工具实际绑定模型列表。

**id** `string`  |  模型或接入点 ID

`data.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`data.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`data.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`data.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`data.tools.configs.permission_policy`

该工具使用的权限策略。

**type** `string`  |  策略类型

`data.tools.configs.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**default_config** `object`  |  默认工具配置

`data.tools.default_config`

未在 `configs` 中单独配置的工具所使用的默认启用状态和权限策略。

**enabled** `boolean`  |  默认是否启用

`data.tools.default_config.enabled`

是否默认启用未在 `configs` 中单独配置的工具。

* `true`：表示默认启用。

* `false`：表示默认禁用。

**permission_policy** `object`  |  默认权限策略

`data.tools.default_config.permission_policy`

未在 `configs` 中单独配置的工具所使用的默认权限策略。

**type** `string`  |  策略类型

`data.tools.default_config.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**description** `string`  |  自定义工具描述

`data.tools.description`

说明自定义工具的功能和适用场景，供模型判断何时调用该工具。

**input_schema** `object`  |  输入参数定义

`data.tools.input_schema`

返回 Agent 中保存的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`data.tools.input_schema.properties`

返回 Agent 中保存的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`data.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`data.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`data.tools.mcp_server_name`

MCP 工具所属的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`data.tools.name`

自定义工具的名称。

**next_page** `string`  |  下一页标识

下一页标识。将该值原样作为下一次请求的 `page` 参数；已到最后一页时不返回该字段。

---

<a id="doc-2555914"></a>

## Agents / 查询智能体详情

> 来源：[https://docs.volcengine.com/docs/82379/2555914?lang=zh](https://docs.volcengine.com/docs/82379/2555914?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/agents/{agent_id}`

根据智能体 ID 获取配置详情。省略 `version` 时返回最新配置；指定 `version` 时返回对应的历史版本。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**agent_id** `string` `必选`  |  智能体 ID

要查询的智能体 ID。可从 [创建智能体](https://ark.volcengine.com/region:cn-beijing/docs/create-agent-api) 接口的响应或控制台智能体列表页面获取。

### Query 参数

> 在 URL Query String 中传入。

**version** `integer`  |  版本号

要查询的智能体版本号。省略时返回最新配置；填写时返回对应的历史版本。

**最小值**：`1`

## 响应参数

**created_at** `string`  |  创建时间

省略 `version` 时为智能体创建时间；指定 `version` 时为该版本的创建时间。采用 RFC 3339 格式的 UTC 时间。

**id** `string`  |  智能体 ID

智能体唯一标识，以 `agent-` 开头。更新或删除智能体，以及创建会话时，需要使用该值。

**name** `string`  |  智能体名称

用于识别和管理智能体的名称。

**type** `string`  |  对象类型

返回对象的类型，表示该对象为智能体。

取值固定为 `agent`。

**updated_at** `string`  |  更新时间

省略 `version` 时为智能体最后更新时间；指定 `version` 时与 `created_at` 相同，表示该历史版本的创建时间。采用 RFC 3339 格式的 UTC 时间。

**version** `integer`  |  版本号

当前智能体配置的版本号。

**archived_at** `string`  |  归档时间

智能体首次归档的时间，采用 RFC 3339 格式的 UTC 时间。智能体未归档时，不返回该字段。

**base_agent** `string`  |  基础 Agent 类型

智能体创建时确定的基础 Agent 类型。 Seedance Managed Agent 返回 `ultra_vision_agent_preview`。

可选值：`ark_agent_preview`、`ultra_vision_agent_preview`。

**context_management** `object[]`  |  上下文管理

智能体版本的上下文管理策略。创建、更新或查询 Agent 的响应会在未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Agent 版本。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体描述

智能体的用途、能力范围和适用场景。

**display_name** `string`  |  展示名称

智能体的展示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

智能体已配置的 MCP 服务列表。

**name** `string`  |  MCP 服务名称

`mcp_servers.name`

用于标识 MCP 服务的名称。

**type** `string`  |  接入方式

`mcp_servers.type`

MCP 服务的接入方式。

取值固定为 `url`。

**url** `string`  |  服务地址

`mcp_servers.url`

MCP 服务的访问地址。

**metadata** `object`  |  自定义元数据

智能体的自定义键值对元数据。

**model** `object`  |  模型配置

智能体使用的模型配置。

**id** `string`  |  模型或接入点 ID

`model.id`

智能体调用的模型 ID 或推理接入点 ID。例如模型 ID `doubao-seed-2-1-pro-260628`，或推理接入点 ID `ep-20260907123456-abcd1`。

**reasoning_effort** `string`  |  推理投入档位

`model.reasoning_effort`

模型在深度思考时使用的推理投入档位。可选值：`none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max`。

**service_tier** `string`  |  推理服务档位

`model.service_tier`

模型调用使用的推理服务档位。可选值：`auto`、`default`、`fast`。

**speed** `string`  |  推理速度档位

`model.speed`

模型使用的推理速度档位。可选值：`standard`、`fast`。

**thinking** `string`  |  深度思考

`model.thinking`

模型的深度思考模式。`auto` 表示由模型决定是否启用深度思考。取值：`enabled` / `disabled` / `auto`。

**multiagent** `object`  |  多智能体配置

智能体与子智能体之间的协作配置。

**type** `string`  |  协作模式

`multiagent.type`

多智能体协作模式：

* `multiagent_20261001`：使用 `subagents` 配置预定义 Agent、Self 和 Inline Agent。

* `coordinator`：使用 `agents` 配置预定义 Agent 或 Self。

**agents** `object[]`  |  子智能体列表

`multiagent.agents`

当 `type` 为 `coordinator` 时，返回子智能体列表；`type` 为 `multiagent_20261001` 时，返回空数组或省略该字段。

**type** `string`  |  子智能体来源

`multiagent.agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不返回 `id` 和 `version`。

**display_name** `string`  |  成员智能体展示名称

`multiagent.agents.display_name`

成员智能体的展示名称。查询当前版本时返回；指定 `version` 查询历史版本时不返回。

**id** `string`  |  智能体 ID

`multiagent.agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`multiagent.agents.version`

被引用智能体的版本号。

**subagents** `object`  |  Subagent 配置

`multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回 Subagent 配置。

**type** `string`  |  Subagent 开关

`multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`multiagent.subagents.predefined_agents`

预定义 Agent 和 Self 列表。

**type** `string`  |  子智能体来源

`multiagent.subagents.predefined_agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不返回 `id` 和 `version`。

**display_name** `string`  |  成员智能体展示名称

`multiagent.subagents.predefined_agents.display_name`

成员智能体的展示名称。查询当前版本时返回；指定 `version` 查询历史版本时不返回。

**id** `string`  |  智能体 ID

`multiagent.subagents.predefined_agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`multiagent.subagents.predefined_agents.version`

被引用智能体的版本号。

**scene** `string`  |  场景标记

智能体所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  技能列表

智能体已绑定的技能列表。

**type** `string`  |  技能来源

`skills.type`

技能来源。

* `ark`：方舟预置技能。

* `skill_hub`：来自 SkillHub 的公共技能。

* `custom`：当前账号通过 Skills API 创建的自定义技能。

**display_name** `string`  |  技能展示名称

`skills.display_name`

Agent 当前使用的 Skill 版本展示名称。对应版本未设置展示名称时不返回。

**skill_id** `string`  |  技能 ID

`skills.skill_id`

绑定到智能体的技能 ID。

**version** `string`  |  技能版本

`skills.version`

绑定到智能体的技能版本号。

**system** `string`  |  系统提示词

您为智能体配置并保存的系统提示词，用于定义智能体的角色和行为要求。

**tags** `object[]`  |  标签列表

智能体的标签列表。省略 `version` 查询最新配置时可能返回；指定 `version` 查询历史版本时不返回该字段。

**key** `string`  |  标签键

`tags.key`

标签键，用于分类和检索。

**value** `string`  |  标签值

`tags.value`

标签对应的值。

**tools** `object[]`  |  工具列表

您为智能体配置的工具列表。

**type** `string`  |  工具类型

`tools.type`

工具类型。

* `agent_toolset_20260916`：使用方舟内置的 `bash`、`edit`、`read`、`write`、`glob`、`grep`、`web_fetch` 和 `web_search` 工具。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：使用指定 MCP 服务提供的工具。

* `custom`：使用由客户端执行的自定义工具。

   可选值：`agent_toolset_20260401`、`agent_toolset_20260701`、`agent_toolset_20260916`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置列表

`tools.configs`

按工具名称设置工具的启用状态和权限策略。

**name** `string`  |  工具名称

`tools.configs.name`

工具配置对应的工具名称。

**enabled** `boolean`  |  是否启用

`tools.configs.enabled`

是否启用此工具。

**models** `object[]`  |  工具模型列表

`tools.configs.models`

图片生成或视频生成工具实际绑定模型列表。

**id** `string`  |  模型或接入点 ID

`tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`tools.configs.permission_policy`

该工具使用的权限策略。

**type** `string`  |  策略类型

`tools.configs.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**default_config** `object`  |  默认工具配置

`tools.default_config`

未在 `configs` 中单独配置的工具所使用的默认启用状态和权限策略。

**enabled** `boolean`  |  默认是否启用

`tools.default_config.enabled`

是否默认启用未在 `configs` 中单独配置的工具。

* `true`：表示默认启用。

* `false`：表示默认禁用。

**permission_policy** `object`  |  默认权限策略

`tools.default_config.permission_policy`

未在 `configs` 中单独配置的工具所使用的默认权限策略。

**type** `string`  |  策略类型

`tools.default_config.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**description** `string`  |  自定义工具描述

`tools.description`

说明自定义工具的功能和适用场景，供模型判断何时调用该工具。

**input_schema** `object`  |  输入参数定义

`tools.input_schema`

返回 Agent 中保存的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`tools.input_schema.properties`

返回 Agent 中保存的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`tools.mcp_server_name`

MCP 工具所属的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`tools.name`

自定义工具的名称。

---

<a id="doc-2555916"></a>

## Agents / 更新智能体

> 来源：[https://docs.volcengine.com/docs/82379/2555916?lang=zh](https://docs.volcengine.com/docs/82379/2555916?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/agents/{agent_id}`

更新指定智能体的配置信息。请求中的 `version` 必须与智能体当前版本一致；不一致时，服务端拒绝本次更新并返回 400 `InvalidParameter`。

除 `version` 外，省略任一可选请求字段或传 `null` 时保留原值；各字段的清空和整体替换规则见请求参数。

* 仅更新 `display_name` 时不创建新版本，响应中的 `version` 保持不变；更新其他配置时会生成新版本。

* 创建智能体后，后续创建的会话会自动使用更新后的版本，但之前已创建的会话将继续使用创建时的智能体版本。

* 已归档的智能体不能更新；如需继续使用，请创建新的智能体。

* `base_agent` 在创建后不能修改，已创建的通用 Agent 不能通过更新接口变更为 Seedance Managed Agent。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**agent_id** `string` `必选`  |  智能体 ID

要更新的智能体 ID。可从创建智能体接口 `POST /agents` 的响应或控制台智能体列表页面获取。

### Body 参数

**version** `integer` `必选`  |  版本号

当前智能体的版本号。更新前可调用查询智能体详情接口获取最新版本号。

服务端会校验该值是否与当前版本一致；不一致时，服务端拒绝本次更新。

* **省略或不大于 ** **`0`**：返回 400 `MissingParameter`。

* **与智能体当前版本不一致**：返回 400 `InvalidParameter`，错误消息为 `version: conflict`。

**context_management** `object[]`  |  上下文管理

更新智能体的自定义上下文管理策略，最多传入一项。

* **省略或传 ** **`null`**：保留原配置。

* **传 **  **`[]`** ：清除自定义策略并改用运行时默认行为，不表示关闭自动压缩。

* **传入一项**：整体替换原配置。

**type** `string` `必选`  |  策略类型

`context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`context_management.compact_threshold`

用户配置的自动压缩触发阈值，单位为 token。省略或传 `null` 时不保存自定义阈值，由运行时使用默认行为。

**最小值**：`50000`

**instructions** `string`  |  摘要指令

`context_management.instructions`

生成压缩摘要时使用的自定义指令。省略、传 `null` 或空字符串时不保存自定义指令；非空值不能仅包含空白字符。

**description** `string`  |  智能体描述

智能体描述，用于说明智能体的用途、能力范围和适用场景，最多 2048 字符。省略或传 `null` 时保留原值，传空字符串 `""` 时清空。

**display_name** `string`  |  展示名称

智能体展示名称，最多 256 个字符。省略或传 `null` 时保留原值，传空字符串 `""` 时清空。

**mcp_servers** `object[]`  |  MCP 服务配置

MCP 服务配置列表，最多 20 项。

* **省略或传 ** **`null`**：保留原值。

* **传空数组 **  **`[]`** ：清空。

* **传非空数组**：整体替换。

**type** `string` `必选`  |  接入方式

`mcp_servers.type`

MCP 服务的接入方式。

取值固定为 `url`。

**url** `string` `必选`  |  服务地址

`mcp_servers.url`

MCP 服务的访问地址。同一智能体内不能配置重复的 MCP 服务地址。

**name** `string`  |  MCP 服务名称

`mcp_servers.name`

MCP 服务名称，最长 255 个字符，用于在当前 Agent 中识别该服务；配置 MCP 工具集时，`tools[].mcp_server_name` 必须填写此名称。

* 省略名称或名称不符合命名规则时，服务端根据 `url` 生成名称。

* 服务端会将符合命名规则的名称转换为小写。

* 多个名称冲突时，服务端为后续名称添加数字后缀。

**metadata** `object`  |  自定义元数据

用户自定义键值对元数据，最多 16 对，键最多 64 字符，值最多 512 字符。

* **省略或传 ** **`null`**：保留原值。

* **传入非空对象**：整体替换；如需保留已有键，先查询并合并后再传。

* **传入空对象 **  **`{}`** ：清空。

**model** `object`  |  模型配置

智能体使用的模型配置，包含模型 ID 或推理接入点 ID，以及运行参数。

* 各运行参数的支持范围和默认行为以所选模型为准。

* 传入模型不支持的取值时，服务端返回 400 `InvalidParameter`。

* **省略或传 ** **`null`**：保留原配置。

* 不支持清空模型配置。

* 修改 Seedance Managed Agent 的 `model.id` 时，从控制台的 Seedance Managed Agent 创建页面展示的模型中选择；本文不固定具体模型 ID。

* 所选模型必须支持 Managed Agent 推理和 `reasoning_effort: high`。`reasoning_effort` 只能设置为 `high`；省略时保留当前的 `high`。

* **模型参数支持**：详情请参见 [模型支持的参数列表](https://ark.volcengine.com/region:cn-beijing/docs/model-parameter-support)。

> **注意**

> 所填模型 ID 或推理接入点 ID 对应的模型请从 Managed Agents 控制台提供的模型中选择，或参见 [模型支持的参数列表](https://ark.volcengine.com/region:cn-beijing/docs/model-parameter-support) 。使用推理接入点 ID 时，该接入点必须属于当前项目；否则，服务端返回 400 `InvalidParameter`。

**id** `string` `必选`  |  模型或接入点 ID

`model.id`

智能体调用的模型 ID 或推理接入点 ID。例如模型 ID `doubao-seed-2-1-pro-260628`，或推理接入点 ID `ep-20260907123456-abcd1`。

**reasoning_effort** `string`  |  推理投入档位

`model.reasoning_effort`

模型在深度思考时使用的推理投入档位。可选值：`none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max`。

**service_tier** `string`  |  推理服务档位

`model.service_tier`

模型调用使用的推理服务档位。可选值：`auto`、`default`、`fast`。

**speed** `string`  |  推理速度档位

`model.speed`

模型使用的推理速度档位。可选值：`standard`、`fast`。

**thinking** `string`  |  深度思考

`model.thinking`

模型的深度思考模式。`auto` 表示由模型决定是否启用深度思考。取值：`enabled` / `disabled` / `auto`。

**multiagent** `object`  |  多智能体配置

多智能体协作配置，最多支持 20 个子智能体。

省略时保留原配置；传 `null` 时移除多智能体配置；传入对象时按对象中的字段更新。

**type** `string` `必选`  |  协作模式

`multiagent.type`

多智能体协作模式：

* `multiagent_20261001`：使用 `subagents` 配置预定义 Agent、Self 和 Inline Agent。

* `coordinator`：使用 `agents` 配置预定义 Agent 或 Self；预定义 Agent 按叶子 Agent 处理。

**agents** `object[]`  |  子智能体列表

`multiagent.agents`

`coordinator` 使用该字段配置子智能体列表，支持预定义 Agent 和 Self，最多 20 项。`multiagent_20261001` 不使用该字段，此时必须省略或传空数组。

**type** `string` `必选`  |  子智能体来源

`multiagent.agents.type`

子智能体来源：

* `agent`：引用已存在的智能体。

   * 用于 `multiagent_20261001.predefined_agents` 时，被引用智能体也使用 `multiagent_20261001`，才能在 Session 深度限制内继续展开其成员配置。

   * 被引用智能体使用 `coordinator` 时，按叶子成员处理。

* `self`：复用拥有当前成员列表的智能体配置，但不继承其成员列表。可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`。

**id** `string`  |  智能体 ID

`multiagent.agents.id`

被引用智能体的 ID。`type` 为 `agent` 时，用于指定参与协作的已有智能体，必须填写；`type` 为 `self` 时，当前智能体使用自身配置参与协作，不填写该字段。

**version** `integer`  |  智能体版本

`multiagent.agents.version`

被引用智能体的版本号。省略时使用最新版本。

**subagents** `object`  |  Subagent 配置

`multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，使用该字段配置 Subagent。`type` 为 `coordinator` 时省略。

**type** `string` `必选`  |  Subagent 开关

`multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。`enabled` 表示允许，`disabled` 表示关闭。

**inline_agents** `object`  |  Inline Agent 配置

`multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。省略时保留当前值；切换为 `multiagent_20261001` 时由服务端使用默认策略。

**type** `string` `必选`  |  Inline Agent 开关

`multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`multiagent.subagents.predefined_agents`

预定义 Agent 和 Self 列表，最多 20 项。传空数组表示清空预定义成员。

**type** `string` `必选`  |  子智能体来源

`multiagent.subagents.predefined_agents.type`

子智能体来源：

* `agent`：引用已存在的智能体。

   * 用于 `multiagent_20261001.predefined_agents` 时，被引用智能体也使用 `multiagent_20261001`，才能在 Session 深度限制内继续展开其成员配置。

   * 被引用智能体使用 `coordinator` 时，按叶子成员处理。

* `self`：复用拥有当前成员列表的智能体配置，但不继承其成员列表。可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`。

**id** `string`  |  智能体 ID

`multiagent.subagents.predefined_agents.id`

被引用智能体的 ID。`type` 为 `agent` 时，用于指定参与协作的已有智能体，必须填写；`type` 为 `self` 时，当前智能体使用自身配置参与协作，不填写该字段。

**version** `integer`  |  智能体版本

`multiagent.subagents.predefined_agents.version`

被引用智能体的版本号。省略时使用最新版本。

**name** `string`  |  智能体名称

智能体名称，长度为 1～256 个字符。省略或传 `null` 时保留原值，不支持清空。

**skills** `object[]`  |  技能配置

技能配置列表，最多支持 50 个技能。未指定技能版本时，使用该技能的最新版本。

* **省略或传 ** **`null`**：保留原值。

* **传空数组 **  **`[]`** ：清空。

* **传非空数组**：整体替换。

**skill_id** `string` `必选`  |  技能 ID

`skills.skill_id`

要绑定到智能体的技能 ID。

**type** `string` `必选`  |  技能来源

`skills.type`

技能来源。

* `ark`：方舟预置技能。

* `skill_hub`：来自 SkillHub 的公共技能。

* `custom`：当前账号通过 Skills API 创建的自定义技能。

**version** `string`  |  技能版本

`skills.version`

要绑定的技能版本号。省略时使用该技能的最新版本。

**system** `string`  |  系统提示词

系统提示词，定义智能体的角色和行为规则，最多 100000 字符。省略或传 `null` 时保留原值，传空字符串 `""` 时清空。

更新 Seedance Managed Agent 时，该字段用于调整视觉创作任务中的角色、工作方式和输出要求。

**tags** `object[]`  |  标签列表

自定义标签列表，最多填写 50 项。同一请求内，标签键不能重复。

* **省略或传 ** **`null`**：保留原值。

* **传空数组 **  **`[]`** ：清空。

* **传非空数组**：整体替换。

**key** `string` `必选`  |  标签键

`tags.key`

标签键，用于分类和检索，长度为 1～128 个字符，且不能以 `volc:` 或 `maas:` 开头。

**value** `string`  |  标签值

`tags.value`

标签对应的值，最长 256 个字符。

**tools** `object[]`  |  工具配置

工具配置列表，最多支持 128 个工具。

* 内置工具集和 MCP 工具可通过 `configs` 和 `default_config` 设置启用状态及权限策略。

* MCP 工具通过 `mcp_server_name` 关联 `mcp_servers[].name`。

* 自定义工具需填写名称、功能描述和输入参数定义。

* **省略或传 ** **`null`**：保留原值。

* **传空数组 **  **`[]`** ：清空。

* **传非空数组**：整体替换。

* 更新 Seedance Managed Agent 的工具配置时，更新后的完整配置仍须同时包含基础工具集和多模态工具集。基础工具集使用 `agent_toolset_20260916`；多模态工具集使用 `agent_toolset_multimodal_20260825`。

* 多模态工具集中必须启用 `image_generate`、`visual_search`、`general_search` 和 `compose_video`；`video_generate` 可按需启用。

* 启用 `general_search` 时，必须关闭基础工具集中的 `web_search`。

**type** `string` `必选`  |  工具类型

`tools.type`

工具类型。

* `agent_toolset_20260916`：使用方舟内置的 `bash`、`edit`、`read`、`write`、`glob`、`grep`、`web_fetch` 和 `web_search` 工具。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：使用指定 MCP 服务提供的工具。

* `custom`：使用由客户端执行的自定义工具。

   可选值：`agent_toolset_20260401`、`agent_toolset_20260701`、`agent_toolset_20260916`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置列表

`tools.configs`

按工具名称设置工具的启用状态和权限策略。

**name** `string` `必选`  |  工具名称

`tools.configs.name`

工具配置对应的工具名称。

**enabled** `boolean`  |  是否启用

`tools.configs.enabled`

是否启用此工具。

**models** `object[]`  |  工具模型列表

`tools.configs.models`

图片生成或视频生成工具绑定的模型 ID 或推理接入点 ID 列表。省略时，服务端为已启用但未指定模型的生成工具绑定平台默认模型，并在响应中返回实际绑定结果。

> **说明**

> 最多填写 10 项，且同一工具配置内的 ID 不能重复。配置多项时，必须且只能将一项的 `default` 设置为 `true`。

**id** `string` `必选`  |  模型或接入点 ID

`tools.configs.models.id`

图片生成或视频生成工具调用的模型 ID 或推理接入点 ID。

> **注意**

> 所填模型 ID 或推理接入点 ID 对应的模型必须支持当前图片生成或视频生成工具。使用推理接入点 ID 时，该接入点必须属于当前项目；否则，服务端返回 400 `InvalidParameter`。

**default** `boolean` `默认值 false`  |  是否为默认模型

`tools.configs.models.default`

是否作为该工具的默认模型。配置多个模型或接入点时，必须且只能将一项设置为 `true`。

**name** `string`  |  模型名称

`tools.configs.models.name`

模型名称，仅用于展示，可省略。

**version** `string`  |  模型版本

`tools.configs.models.version`

模型版本，仅用于展示，可省略。

**permission_policy** `object`  |  权限策略

`tools.configs.permission_policy`

该工具调用时使用的权限策略。

**type** `string` `必选`  |  策略类型

`tools.configs.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**default_config** `object`  |  默认工具配置

`tools.default_config`

未在 `configs` 中单独配置的工具所使用的默认启用状态和权限策略。

**enabled** `boolean` `默认值 true`  |  是否启用

`tools.default_config.enabled`

是否默认启用未在 `configs` 中单独配置的工具。

* `true`：表示默认启用。

* `false`：表示默认禁用。

**permission_policy** `object`  |  权限策略

`tools.default_config.permission_policy`

未单独配置的工具所使用的默认权限策略。

**type** `string` `必选`  |  策略类型

`tools.default_config.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**description** `string`  |  自定义工具描述

`tools.description`

说明自定义工具的功能和适用场景，供模型判断何时调用该工具。

> **说明**

> `type` 为 `custom` 时必填，长度为 1～10000 个字符。

**input_schema** `object`  |  输入参数定义

`tools.input_schema`

定义自定义工具的输入参数及其约束。

> **注意**

* > 更新 Agent 时，服务端会确认 `input_schema.type` 为 `object`，并确认 `input_schema.properties` 是 JSON 对象，但不会逐项检查其中的属性定义。

* > 运行 Session 时，服务端会检查完整的 `input_schema` 是否为合法 JSON Schema。更新 Agent 成功不代表该 Schema 一定可以正常运行。

* > 模型生成的工具调用参数只会校验是否为合法 JSON。执行自定义工具前，你的应用应按 `input_schema` 再次校验参数。

**properties** `object`  |  参数属性定义

`tools.input_schema.properties`

自定义工具输入参数的 JSON Schema 属性映射。键为参数名，值为对应参数的 JSON Schema 子对象。请确保每个属性定义均符合 JSON Schema。

常用关键字包括：

* `type`：参数类型，如 `string`、`number`、`integer`、`boolean`、`array` 或 `object`。

* `description`：参数的用途说明，供模型理解并生成参数。

* `enum`：参数允许使用的值。

* `items`：数组元素的 JSON Schema。

* **对象结构关键字**：用于声明对象的子字段及必填字段，包括 `properties` 和 `required`。

* **数值范围关键字**：用于声明数值参数的取值范围，包括 `minimum` 和 `maximum`。

示例：

```JSON
{ "city": { "type": "string", "description": "城市名称" }, "hours": { "type": "integer", "description": "预报时长，单位为小时", "minimum": 1, "maximum": 72 } }
```

**required** `string[]`  |  必填参数名称列表

`tools.input_schema.required`

自定义工具输入中必填的参数名称列表。列表中的每个名称必须与 `properties` 中定义的参数名称一致。

**type** `string` `默认值 object`  |  Schema 类型

`tools.input_schema.type`

指定 JSON Schema 的顶层类型，仅支持 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`tools.mcp_server_name`

MCP 工具所属的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`tools.name`

自定义工具的名称。

> **说明**

> `type` 为 `custom` 时必填。长度为 1～128 个字符，只能包含字母、数字、下划线和连字符，且同一 Agent 内的自定义工具名称不能重复。

## 响应参数

**created_at** `string`  |  创建时间

智能体创建时间。

**id** `string`  |  智能体 ID

智能体唯一标识，以 `agent-` 开头。查询、更新或删除智能体，以及创建会话时，需要使用该值。

**name** `string`  |  智能体名称

用于识别和管理智能体的名称。

**type** `string`  |  对象类型

返回对象的类型，表示该对象为智能体。

取值固定为 `agent`。

**updated_at** `string`  |  更新时间

智能体最后更新时间。

**version** `integer`  |  版本号

更新后的智能体配置版本号。

**archived_at** `string`  |  归档时间

智能体首次归档的时间，采用 RFC 3339 格式的 UTC 时间。智能体未归档时，不返回该字段。

**base_agent** `string`  |  基础 Agent 类型

智能体创建时确定的基础 Agent 类型。该字段不能通过更新接口修改。 Seedance Managed Agent 返回 `ultra_vision_agent_preview`。

可选值：`ark_agent_preview`、`ultra_vision_agent_preview`。

**context_management** `object[]`  |  上下文管理

智能体版本的上下文管理策略。创建、更新或查询 Agent 的响应会在未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Agent 版本。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体描述

智能体的用途、能力范围和适用场景。

**display_name** `string`  |  展示名称

智能体的展示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

智能体已配置的 MCP 服务列表。

**name** `string`  |  MCP 服务名称

`mcp_servers.name`

用于标识 MCP 服务的名称。

**type** `string`  |  接入方式

`mcp_servers.type`

MCP 服务的接入方式。

取值固定为 `url`。

**url** `string`  |  服务地址

`mcp_servers.url`

MCP 服务的访问地址。

**metadata** `object`  |  自定义元数据

智能体的自定义键值对元数据。

**model** `object`  |  模型配置

智能体使用的模型配置。

**id** `string`  |  模型或接入点 ID

`model.id`

智能体调用的模型 ID 或推理接入点 ID。例如模型 ID `doubao-seed-2-1-pro-260628`，或推理接入点 ID `ep-20260907123456-abcd1`。

**reasoning_effort** `string`  |  推理投入档位

`model.reasoning_effort`

模型在深度思考时使用的推理投入档位。可选值：`none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max`。

**service_tier** `string`  |  推理服务档位

`model.service_tier`

模型调用使用的推理服务档位。可选值：`auto`、`default`、`fast`。

**speed** `string`  |  推理速度档位

`model.speed`

模型使用的推理速度档位。可选值：`standard`、`fast`。

**thinking** `string`  |  深度思考

`model.thinking`

模型的深度思考模式。`auto` 表示由模型决定是否启用深度思考。取值：`enabled` / `disabled` / `auto`。

**multiagent** `object`  |  多智能体配置

智能体与子智能体之间的协作配置。

**type** `string`  |  协作模式

`multiagent.type`

多智能体协作模式：

* `multiagent_20261001`：使用 `subagents` 配置预定义 Agent、Self 和 Inline Agent。

* `coordinator`：使用 `agents` 配置预定义 Agent 或 Self。

**agents** `object[]`  |  子智能体列表

`multiagent.agents`

当 `type` 为 `coordinator` 时，返回子智能体列表；`type` 为 `multiagent_20261001` 时，返回空数组或省略该字段。

**type** `string`  |  子智能体来源

`multiagent.agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不填写 `id` 和 `version`。

**display_name** `string`  |  成员智能体展示名称

`multiagent.agents.display_name`

成员智能体的展示名称。被引用智能体不存在时，不返回该字段。

**id** `string`  |  智能体 ID

`multiagent.agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`multiagent.agents.version`

被引用智能体的版本号。

**subagents** `object`  |  Subagent 配置

`multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回 Subagent 配置。

**type** `string`  |  Subagent 开关

`multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`multiagent.subagents.predefined_agents`

预定义 Agent 和 Self 列表。

**type** `string`  |  子智能体来源

`multiagent.subagents.predefined_agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不填写 `id` 和 `version`。

**display_name** `string`  |  成员智能体展示名称

`multiagent.subagents.predefined_agents.display_name`

成员智能体的展示名称。被引用智能体不存在时，不返回该字段。

**id** `string`  |  智能体 ID

`multiagent.subagents.predefined_agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`multiagent.subagents.predefined_agents.version`

被引用智能体的版本号。

**scene** `string`  |  场景标记

智能体所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  技能列表

智能体已绑定的技能列表。

**type** `string`  |  技能来源

`skills.type`

技能来源。

* `ark`：方舟预置技能。

* `skill_hub`：来自 SkillHub 的公共技能。

* `custom`：当前账号通过 Skills API 创建的自定义技能。

**display_name** `string`  |  技能展示名称

`skills.display_name`

Agent 当前使用的 Skill 版本展示名称。对应版本未设置展示名称时不返回。

**skill_id** `string`  |  技能 ID

`skills.skill_id`

绑定到智能体的技能 ID。

**version** `string`  |  技能版本

`skills.version`

绑定到智能体的技能版本号。

**system** `string`  |  系统提示词

您为智能体配置并保存的系统提示词，用于定义智能体的角色和行为要求。

**tags** `object[]`  |  标签列表

智能体绑定的标签列表。

**key** `string`  |  标签键

`tags.key`

标签键，用于分类和检索。

**value** `string`  |  标签值

`tags.value`

标签对应的值。

**tools** `object[]`  |  工具列表

您为智能体配置的工具列表。

**type** `string`  |  工具类型

`tools.type`

工具类型。

* `agent_toolset_20260916`：使用方舟内置的 `bash`、`edit`、`read`、`write`、`glob`、`grep`、`web_fetch` 和 `web_search` 工具。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：使用指定 MCP 服务提供的工具。

* `custom`：使用由客户端执行的自定义工具。

   可选值：`agent_toolset_20260401`、`agent_toolset_20260701`、`agent_toolset_20260916`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置列表

`tools.configs`

按工具名称设置工具的启用状态和权限策略。

**name** `string`  |  工具名称

`tools.configs.name`

工具配置对应的工具名称。

**enabled** `boolean`  |  是否启用

`tools.configs.enabled`

是否启用此工具。

**models** `object[]`  |  工具模型列表

`tools.configs.models`

图片生成或视频生成工具实际绑定模型列表。

**id** `string`  |  模型或接入点 ID

`tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`tools.configs.permission_policy`

该工具调用时使用的权限策略。

**type** `string`  |  策略类型

`tools.configs.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**default_config** `object`  |  默认工具配置

`tools.default_config`

未在 `configs` 中单独配置的工具所使用的默认启用状态和权限策略。

**enabled** `boolean`  |  是否启用

`tools.default_config.enabled`

是否默认启用未在 `configs` 中单独配置的工具。

* `true`：表示默认启用。

* `false`：表示默认禁用。

**permission_policy** `object`  |  权限策略

`tools.default_config.permission_policy`

未单独配置的工具所使用的默认权限策略。

**type** `string`  |  策略类型

`tools.default_config.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**description** `string`  |  自定义工具描述

`tools.description`

说明自定义工具的功能和适用场景，供模型判断何时调用该工具。

**input_schema** `object`  |  输入参数定义

`tools.input_schema`

返回 Agent 中保存的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`tools.input_schema.properties`

返回 Agent 中保存的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`tools.mcp_server_name`

MCP 工具所属的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`tools.name`

自定义工具的名称。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"更新智能体\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/agents/<AGENT_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d @- <<'EOF'\\n{\\n  \\\"version\\\": 1,\\n  \\\"system\\\": \\\"你是一个专注于代码审查的助手，请以简洁、专业的语气回复。\\\"\\n}\\nEOF\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<AGENT_ID>\\\",\\n  \\\"type\\\": \\\"agent\\\",\\n  \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n  \\\"model\\\": {\\n    \\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"\\n  },\\n  \\\"system\\\": \\\"你是一个专注于代码审查的助手，请以简洁、专业的语气回复。\\\",\\n  \\\"version\\\": 2,\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"dpXRfhPX\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nagent = client.agents.update(\\n    \\\"<AGENT_ID>\\\",\\n    version=1,\\n    system=\\\"你是一个专注于代码审查的助手，请以简洁、专业的语气回复。\\\",\\n)\\nprint(agent)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<AGENT_ID>\\\",\\n  \\\"type\\\": \\\"agent\\\",\\n  \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n  \\\"model\\\": {\\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"},\\n  \\\"system\\\": \\\"你是一个专注于代码审查的助手，请以简洁、专业的语气回复。\\\",\\n  \\\"version\\\": 2,\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"yJqvRSVW\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.agent.Agent;\\nimport com.volcengine.ark.runtime.models.agent.UpdateAgentRequest;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Agent agent = service.updateAgent(\\n                \\\"<AGENT_ID>\\\",\\n                UpdateAgentRequest.builder()\\n                        .version(1)\\n                        .system(\\\"你是一个专注于代码审查的助手，请以简洁、专业的语气回复。\\\")\\n                        .build());\\n        System.out.println(agent);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<AGENT_ID>\\\",\\n  \\\"type\\\": \\\"agent\\\",\\n  \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n  \\\"model\\\": {\\n    \\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"\\n  },\\n  \\\"system\\\": \\\"你是一个专注于代码审查的助手，请以简洁、专业的语气回复。\\\",\\n  \\\"version\\\": 2,\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"UcvysTtH\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tagentmodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/agent\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tagent, err := client.UpdateAgent(ctx, \\\"<AGENT_ID>\\\", &agentmodel.UpdateAgentRequest{\\n\\t\\tVersion: 1,\\n\\t\\tSystem:  agentmodel.NewOptString(\\\"你是一个专注于代码审查的助手，请以简洁、专业的语气回复。\\\"),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(agent)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<AGENT_ID>\\\",\\n  \\\"type\\\": \\\"agent\\\",\\n  \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n  \\\"model\\\": {\\n    \\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"\\n  },\\n  \\\"system\\\": \\\"你是一个专注于代码审查的助手，请以简洁、专业的语气回复。\\\",\\n  \\\"version\\\": 2,\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"XYcV3llx\"}],\"key\":\"zWLXH4cW\"}]}"} />);
```

---

<a id="doc-2555920"></a>

## Agents / 查询智能体版本列表

> 来源：[https://docs.volcengine.com/docs/82379/2555920?lang=zh](https://docs.volcengine.com/docs/82379/2555920?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/agents/{agent_id}/versions`

分页查询指定智能体的历史版本，结果按版本号从大到小排列。本接口仅用于查询；如需恢复某个历史配置，请读取该版本并调用更新智能体接口。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**agent_id** `string` `必选`  |  智能体 ID

要查询历史版本的智能体 ID。

### Query 参数

> 在 URL Query String 中传入。

**limit** `integer` `默认值 20`  |  每页数量

每页返回的数量。

**取值范围**：`[1, 100]`

**page** `string`  |  下一页标识

下一页标识。

* 首次请求时省略。

* 后续请求将上一页响应中的 `next_page` 原样传入。

* 请勿解析或修改该值。

## 响应参数

**data** `object[]`  |  版本列表

当前页返回的智能体历史版本列表。

**created_at** `string`  |  版本生成时间

`data.created_at`

该智能体版本的生成时间，采用 RFC 3339 格式。

* **版本 1**：对应智能体创建时间。

* **后续版本**：对应配置更新并生成新版本的时间。

**id** `string`  |  智能体 ID

`data.id`

智能体唯一标识，以 `agent-` 开头，可用于创建会话。同一智能体的各个历史版本使用相同 ID，通过 `version` 区分。

**name** `string`  |  智能体名称

`data.name`

用于识别和管理智能体的名称。

**type** `string`  |  对象类型

`data.type`

返回对象的类型，表示该对象为智能体。

取值固定为 `agent`。

**updated_at** `string`  |  版本生成时间

`data.updated_at`

与 `created_at` 相同，表示该智能体版本的生成时间。采用 RFC 3339 格式。

**version** `integer`  |  版本号

`data.version`

智能体的历史版本号。

**archived_at** `string`  |  归档时间

`data.archived_at`

智能体首次归档的时间，采用 RFC 3339 格式的 UTC 时间。智能体未归档时，不返回该字段。

**base_agent** `string`  |  基础 Agent 类型

`data.base_agent`

该历史版本保存的基础 Agent 类型。 Seedance Managed Agent 返回 `ultra_vision_agent_preview`。

可选值：`ark_agent_preview`、`ultra_vision_agent_preview`。

**context_management** `object[]`  |  上下文管理

`data.context_management`

智能体版本的上下文管理策略。创建、更新或查询 Agent 的响应会在未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Agent 版本。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`data.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`data.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`data.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体描述

`data.description`

智能体的用途、能力范围和适用场景。

**display_name** `string`  |  展示名称

`data.display_name`

智能体的展示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

`data.mcp_servers`

智能体配置的 MCP 服务列表。

**name** `string`  |  MCP 服务名称

`data.mcp_servers.name`

用于标识 MCP 服务的名称。

**type** `string`  |  接入方式

`data.mcp_servers.type`

MCP 服务的接入方式。

取值固定为 `url`。

**url** `string`  |  服务地址

`data.mcp_servers.url`

MCP 服务的访问地址。

**metadata** `object`  |  自定义元数据

`data.metadata`

智能体的自定义键值对元数据。

**model** `object`  |  模型配置

`data.model`

智能体使用的模型配置。

**id** `string`  |  模型或接入点 ID

`data.model.id`

智能体调用的模型 ID 或推理接入点 ID。例如模型 ID `doubao-seed-2-1-pro-260628`，或推理接入点 ID `ep-20260907123456-abcd1`。

**reasoning_effort** `string`  |  推理投入档位

`data.model.reasoning_effort`

模型在深度思考时使用的推理投入档位。可选值：`none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max`。

**service_tier** `string`  |  推理服务档位

`data.model.service_tier`

模型调用使用的推理服务档位。可选值：`auto`、`default`、`fast`。

**speed** `string`  |  推理速度档位

`data.model.speed`

模型使用的推理速度档位。可选值：`standard`、`fast`。

**thinking** `string`  |  深度思考

`data.model.thinking`

模型的深度思考模式。`auto` 表示由模型决定是否启用深度思考。取值：`enabled` / `disabled` / `auto`。

**multiagent** `object`  |  多智能体配置

`data.multiagent`

智能体与子智能体之间的协作配置。

**type** `string`  |  协作模式

`data.multiagent.type`

多智能体协作模式：

* `multiagent_20261001`：使用 `subagents` 配置预定义 Agent、Self 和 Inline Agent。

* `coordinator`：使用 `agents` 配置预定义 Agent 或 Self。

**agents** `object[]`  |  子智能体列表

`data.multiagent.agents`

当 `type` 为 `coordinator` 时，返回子智能体列表；`type` 为 `multiagent_20261001` 时，返回空数组或省略该字段。

**type** `string`  |  子智能体来源

`data.multiagent.agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不返回 `id` 和 `version`。

**id** `string`  |  智能体 ID

`data.multiagent.agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`data.multiagent.agents.version`

被引用智能体的版本号。

**subagents** `object`  |  Subagent 配置

`data.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回 Subagent 配置。

**type** `string`  |  Subagent 开关

`data.multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`data.multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`data.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`data.multiagent.subagents.predefined_agents`

预定义 Agent 和 Self 列表。

**type** `string`  |  子智能体来源

`data.multiagent.subagents.predefined_agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不返回 `id` 和 `version`。

**id** `string`  |  智能体 ID

`data.multiagent.subagents.predefined_agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`data.multiagent.subagents.predefined_agents.version`

被引用智能体的版本号。

**scene** `string`  |  场景标记

`data.scene`

该历史版本所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  技能列表

`data.skills`

智能体绑定的技能列表。

**type** `string`  |  技能来源

`data.skills.type`

技能来源。

* `ark`：方舟预置技能。

* `skill_hub`：来自 SkillHub 的公共技能。

* `custom`：当前账号通过 Skills API 创建的自定义技能。

**display_name** `string`  |  技能展示名称

`data.skills.display_name`

Agent 当前使用的 Skill 版本展示名称。对应版本未设置展示名称时不返回。

**skill_id** `string`  |  技能 ID

`data.skills.skill_id`

绑定到智能体的技能 ID。

**version** `string`  |  技能版本

`data.skills.version`

绑定到智能体的技能版本号。

**system** `string`  |  系统提示词

`data.system`

该历史版本中保存了您为智能体配置的系统提示词，用于定义该版本智能体的角色和行为要求。

**tools** `object[]`  |  工具列表

`data.tools`

该历史版本中保存了您为智能体配置的工具列表。

**type** `string`  |  工具类型

`data.tools.type`

工具类型。

* `agent_toolset_20260916`：使用方舟内置的 `bash`、`edit`、`read`、`write`、`glob`、`grep`、`web_fetch` 和 `web_search` 工具。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：使用指定 MCP 服务提供的工具。

* `custom`：使用由客户端执行的自定义工具。

   可选值：`agent_toolset_20260401`、`agent_toolset_20260701`、`agent_toolset_20260916`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置列表

`data.tools.configs`

按工具名称设置工具的启用状态和权限策略。

**name** `string`  |  工具名称

`data.tools.configs.name`

工具配置对应的工具名称。

**enabled** `boolean`  |  是否启用

`data.tools.configs.enabled`

是否启用此工具。

**models** `object[]`  |  工具模型列表

`data.tools.configs.models`

图片生成或视频生成工具实际绑定模型列表。

**id** `string`  |  模型或接入点 ID

`data.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`data.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`data.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`data.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`data.tools.configs.permission_policy`

该工具使用的权限策略。

**type** `string`  |  策略类型

`data.tools.configs.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**default_config** `object`  |  默认工具配置

`data.tools.default_config`

未在 `configs` 中单独配置的工具所使用的默认启用状态和权限策略。

**enabled** `boolean`  |  是否启用

`data.tools.default_config.enabled`

是否默认启用未在 `configs` 中单独配置的工具。

* `true`：表示默认启用。

* `false`：表示默认禁用。

**permission_policy** `object`  |  权限策略

`data.tools.default_config.permission_policy`

未在 `configs` 中单独配置的工具所使用的默认权限策略。

**type** `string`  |  策略类型

`data.tools.default_config.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**description** `string`  |  自定义工具描述

`data.tools.description`

说明自定义工具的功能和适用场景，供模型判断何时调用该工具。

**input_schema** `object`  |  输入参数定义

`data.tools.input_schema`

返回 Agent 版本中保存的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`data.tools.input_schema.properties`

返回 Agent 版本中保存的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`data.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`data.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`data.tools.mcp_server_name`

MCP 工具所属的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`data.tools.name`

自定义工具的名称。

**next_page** `string`  |  下一页标识

下一页标识。将该值原样作为下一次请求的 `page` 参数；已到最后一页时不返回该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询智能体版本列表\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/agents/<AGENT_ID>/versions?limit=20\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"<AGENT_ID>\\\",\\n      \\\"type\\\": \\\"agent\\\",\\n      \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"model\\\": {\\n        \\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"\\n      },\\n      \\\"system\\\": \\\"你是一个乐于助人的智能助手。\\\",\\n      \\\"version\\\": 2,\\n      \\\"created_at\\\": \\\"2026-07-15T09:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"<AGENT_ID>\\\",\\n      \\\"type\\\": \\\"agent\\\",\\n      \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"model\\\": {\\n        \\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"\\n      },\\n      \\\"version\\\": 1,\\n      \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:00:00Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"3OWh4j2R\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\npage = client.agents.list_versions(\\\"<AGENT_ID>\\\", limit=20)\\nprint(page)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"<AGENT_ID>\\\",\\n      \\\"type\\\": \\\"agent\\\",\\n      \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"model\\\": {\\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"},\\n      \\\"system\\\": \\\"你是一个乐于助人的智能助手。\\\",\\n      \\\"version\\\": 2,\\n      \\\"created_at\\\": \\\"2026-07-15T09:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"<AGENT_ID>\\\",\\n      \\\"type\\\": \\\"agent\\\",\\n      \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"model\\\": {\\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"},\\n      \\\"version\\\": 1,\\n      \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:00:00Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"pMKOWBdl\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.agent.ListAgentsResponse;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        ListAgentsResponse page = service.listAgentVersions(\\\"<AGENT_ID>\\\", 20, null);\\n        System.out.println(page);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"<AGENT_ID>\\\",\\n      \\\"type\\\": \\\"agent\\\",\\n      \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"model\\\": {\\n        \\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"\\n      },\\n      \\\"system\\\": \\\"你是一个乐于助人的智能助手。\\\",\\n      \\\"version\\\": 2,\\n      \\\"created_at\\\": \\\"2026-07-15T09:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"<AGENT_ID>\\\",\\n      \\\"type\\\": \\\"agent\\\",\\n      \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"model\\\": {\\n        \\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"\\n      },\\n      \\\"version\\\": 1,\\n      \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:00:00Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"sieQiwjf\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tagentmodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/agent\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresp, err := client.ListAgentVersions(ctx, \\\"<AGENT_ID>\\\", &agentmodel.AgentsListVersionsParams{\\n\\t\\tLimit: agentmodel.NewOptInt32(20),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(resp)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"<AGENT_ID>\\\",\\n      \\\"type\\\": \\\"agent\\\",\\n      \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"model\\\": {\\n        \\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"\\n      },\\n      \\\"system\\\": \\\"你是一个乐于助人的智能助手。\\\",\\n      \\\"version\\\": 2,\\n      \\\"created_at\\\": \\\"2026-07-15T09:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"<AGENT_ID>\\\",\\n      \\\"type\\\": \\\"agent\\\",\\n      \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"model\\\": {\\n        \\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"\\n      },\\n      \\\"version\\\": 1,\\n      \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:00:00Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"5bRW80Xr\"}],\"key\":\"K6MGqHoh\"}]}"} />);
```

---

<a id="doc-2798352"></a>

## Agents / 归档智能体

> 来源：[https://docs.volcengine.com/docs/82379/2798352?lang=zh](https://docs.volcengine.com/docs/82379/2798352?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/agents/{agent_id}/archive`

当某个智能体不再用于创建新 Session，但仍需保留配置和历史版本供查询时，调用本接口将其归档。

归档后，该智能体不能再更新或用于创建新 Session，但详情和历史版本仍可查询。已有 Session 不受影响，继续使用创建时保存的配置快照。

本接口支持幂等调用；重复归档不会改变首次 `archived_at`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**agent_id** `string` `必选`  |  智能体 ID

要归档的智能体 ID，以 `agent-` 开头。可从创建智能体响应或智能体列表中获取。

## 响应参数

**created_at** `string`  |  创建时间

智能体创建时间，采用 RFC 3339 格式的 UTC 时间。

**id** `string`  |  智能体 ID

智能体唯一标识，以 `agent-` 开头。更新或删除智能体，以及创建会话时，需要使用该值。

**name** `string`  |  智能体名称

用于识别和管理智能体的名称。

**type** `string`  |  对象类型

返回对象的类型，表示该对象为智能体。

取值固定为 `agent`。

**updated_at** `string`  |  更新时间

智能体最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**version** `integer`  |  版本号

当前智能体配置的版本号。

**archived_at** `string`  |  归档时间

智能体首次归档的时间，采用 RFC 3339 格式的 UTC 时间。归档接口成功后返回该字段；重复归档时保持不变。

**base_agent** `string`  |  基础 Agent 类型

智能体创建时确定的基础 Agent 类型。

* `ark_agent_preview`：通用 Agent。

* `ultra_vision_agent_preview`：Seedance Managed Agent。

**context_management** `object[]`  |  上下文管理

智能体版本的上下文管理策略。

* 未保存自定义策略，或已保存策略未包含 `compact_threshold` 时，响应展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

* 响应中的默认展示值不会写回 Agent 版本。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体描述

智能体的用途、能力范围和适用场景。

**display_name** `string`  |  展示名称

智能体的展示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

智能体已配置的 MCP 服务列表。

**name** `string`  |  MCP 服务名称

`mcp_servers.name`

用于标识 MCP 服务的名称。

**type** `string`  |  接入方式

`mcp_servers.type`

MCP 服务的接入方式。

取值固定为 `url`。

**url** `string`  |  服务地址

`mcp_servers.url`

MCP 服务的访问地址。

**metadata** `object`  |  自定义元数据

智能体的自定义键值对元数据。

**model** `object`  |  模型配置

智能体使用的模型配置。

**id** `string`  |  模型或接入点 ID

`model.id`

智能体调用的模型 ID 或推理接入点 ID。例如模型 ID `doubao-seed-2-1-pro-260628`，或推理接入点 ID `ep-20260907123456-abcd1`。

**reasoning_effort** `string`  |  推理投入档位

`model.reasoning_effort`

模型在深度思考时使用的推理投入档位。可选值：`none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max`。

**service_tier** `string`  |  推理服务档位

`model.service_tier`

模型调用使用的推理服务档位。可选值：`auto`、`default`、`fast`。

**speed** `string`  |  推理速度档位

`model.speed`

模型使用的推理速度档位。可选值：`standard`、`fast`。

**thinking** `string`  |  深度思考

`model.thinking`

模型的深度思考模式。`auto` 表示由模型决定是否启用深度思考。取值：`enabled` / `disabled` / `auto`。

**multiagent** `object`  |  多智能体配置

智能体与子智能体之间的协作配置。

**type** `string`  |  协作模式

`multiagent.type`

多智能体协作模式：

* **`multiagent_20261001`**：使用 `subagents` 配置预定义 Agent、Self（`type` 为 `self`）和 Inline Agent。

* **`coordinator`**：使用 `agents` 配置预定义 Agent 或 Self（`type` 为 `self`）。

**agents** `object[]`  |  子智能体列表

`multiagent.agents`

当 `type` 为 `coordinator` 时，返回可调用的预定义 Agent 或 Self 列表。其他协作模式不返回或返回空数组。

**type** `string`  |  子智能体来源

`multiagent.agents.type`

子智能体的来源。`agent` 表示引用已存在的智能体；`self` 表示复用当前智能体配置作为子智能体参与协作。

**display_name** `string`  |  成员智能体展示名称

`multiagent.agents.display_name`

成员智能体的展示名称。被引用智能体不存在时，不返回该字段。

**id** `string`  |  智能体 ID

`multiagent.agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`multiagent.agents.version`

被引用智能体的版本号。

**subagents** `object`  |  Subagent 配置

`multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回 Subagent 配置，包括 Inline Agent 创建规则和可调用的预定义成员。

**type** `string`  |  Subagent 开关

`multiagent.subagents.type`

当前 Agent 是否可以创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`multiagent.subagents.inline_agents`

当前 Agent 创建 Inline Agent 的规则，包括是否允许按名称和系统提示词创建。

**type** `string`  |  Inline Agent 开关

`multiagent.subagents.inline_agents.type`

当前 Agent 是否可以根据任务需要，按名称和系统提示词创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`multiagent.subagents.predefined_agents`

当前 Agent 可调用的预定义成员列表；Self（`type` 为 `self`）表示当前 Agent 自身。

**type** `string`  |  子智能体来源

`multiagent.subagents.predefined_agents.type`

子智能体的来源。`agent` 表示引用已存在的智能体；`self` 表示复用当前智能体配置作为子智能体参与协作。

**display_name** `string`  |  成员智能体展示名称

`multiagent.subagents.predefined_agents.display_name`

成员智能体的展示名称。被引用智能体不存在时，不返回该字段。

**id** `string`  |  智能体 ID

`multiagent.subagents.predefined_agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`multiagent.subagents.predefined_agents.version`

被引用智能体的版本号。

**scene** `string`  |  Agent 场景

Agent 场景标记。

* `default`：普通 Agent。

* `dreams`：用于 Dream 记忆整理任务的 Agent。

**skills** `object[]`  |  技能列表

智能体已绑定的技能列表。

**type** `string`  |  技能来源

`skills.type`

技能来源。

* `ark`：方舟预置技能。

* `skill_hub`：来自 SkillHub 的公共技能。

* `custom`：当前账号通过 Skills API 创建的自定义技能。

**display_name** `string`  |  技能展示名称

`skills.display_name`

Agent 当前使用的 Skill 版本展示名称。对应版本未设置展示名称时不返回。

**skill_id** `string`  |  技能 ID

`skills.skill_id`

绑定到智能体的技能 ID。

**version** `string`  |  技能版本

`skills.version`

绑定到智能体的技能版本号。

**system** `string`  |  系统提示词

您为智能体配置并保存的系统提示词，用于定义智能体的角色和行为要求。

**tags** `object[]`  |  标签列表

智能体的标签列表。

**key** `string`  |  标签键

`tags.key`

标签键，用于分类和检索。

**value** `string`  |  标签值

`tags.value`

标签对应的值。

**tools** `object[]`  |  工具列表

您为智能体配置的工具列表。

**type** `string`  |  工具类型

`tools.type`

工具类型。

* 服务端可能返回兼容之前基础工具集的历史值。

* `agent_toolset_20260916`：使用方舟内置的 `bash`、`edit`、`read`、`write`、`glob`、`grep`、`web_fetch` 和 `web_search` 工具。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：使用指定 MCP 服务提供的工具。

* `custom`：使用由客户端执行的自定义工具。

**configs** `object[]`  |  工具配置列表

`tools.configs`

按工具名称设置工具的启用状态和权限策略。

**name** `string`  |  工具名称

`tools.configs.name`

工具配置对应的工具名称。

**enabled** `boolean`  |  是否启用

`tools.configs.enabled`

是否启用此工具。

**models** `object[]`  |  工具模型列表

`tools.configs.models`

图片生成或视频生成工具实际绑定模型列表。

**id** `string`  |  模型或接入点 ID

`tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`tools.configs.permission_policy`

该工具使用的权限策略。

**type** `string`  |  策略类型

`tools.configs.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**default_config** `object`  |  默认工具配置

`tools.default_config`

未在 `configs` 中单独配置的工具所使用的默认启用状态和权限策略。

**enabled** `boolean`  |  默认是否启用

`tools.default_config.enabled`

是否默认启用未在 `configs` 中单独配置的工具。

* `true`：表示默认启用。

* `false`：表示默认禁用。

**permission_policy** `object`  |  默认权限策略

`tools.default_config.permission_policy`

未在 `configs` 中单独配置的工具所使用的默认权限策略。

**type** `string`  |  策略类型

`tools.default_config.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**description** `string`  |  自定义工具描述

`tools.description`

说明自定义工具的功能和适用场景，供模型判断何时调用该工具。

**input_schema** `object`  |  输入参数定义

`tools.input_schema`

返回 Agent 中保存的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`tools.input_schema.properties`

返回 Agent 中保存的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`tools.mcp_server_name`

MCP 工具所属的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`tools.name`

自定义工具的名称。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"归档智能体\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/agents/<AGENT_ID>/archive\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d '{}'\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<AGENT_ID>\\\",\\n  \\\"type\\\": \\\"agent\\\",\\n  \\\"name\\\": \\\"<AGENT_NAME>\\\",\\n  \\\"model\\\": {\\n    \\\"id\\\": \\\"doubao-seed-2-1-pro-260915\\\"\\n  },\\n  \\\"version\\\": 3,\\n  \\\"created_at\\\": \\\"2026-10-20T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-26T09:15:00Z\\\",\\n  \\\"archived_at\\\": \\\"2026-10-26T09:15:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"CsUc3QKI\"}],\"key\":\"wB5XNiAz\"}]}"} />);
```

---

<a id="doc-2555918"></a>

## Agents / 删除智能体

> 来源：[https://docs.volcengine.com/docs/82379/2555918?lang=zh](https://docs.volcengine.com/docs/82379/2555918?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/agents/{agent_id}`

删除指定的智能体。删除后，无法再通过 API 查询或恢复该智能体及其历史版本。

* 存在 `status` 为 `running`（运行中）的关联 Session 时，删除请求返回 400 `InvalidAction`；其他状态的关联 Session 不阻止删除。

* `archived_at` 已有值（已归档）的智能体仍可删除；删除后不再保留归档查询能力。

* 重复删除、智能体不存在或调用方无权访问时，返回 404 `InvalidAgent`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**agent_id** `string` `必选`  |  智能体 ID

要删除的智能体 ID，以 `agent-` 开头。该 ID 可通过创建智能体接口返回，或在控制台智能体列表页面获取。

## 响应参数

**id** `string`  |  智能体 ID

被删除的智能体 ID，以 `agent-` 开头，与请求中的 `agent_id` 相同。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"删除智能体\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X DELETE \\\"https://ark.cn-beijing.volces.com/api/v3/agents/<AGENT_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<AGENT_ID>\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"m1e3HG52\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nresponse = client.agents.delete(\\\"<AGENT_ID>\\\")\\nprint(response)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<AGENT_ID>\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"9vdyryAs\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Object response = service.deleteAgent(\\\"<AGENT_ID>\\\");\\n        System.out.println(response);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<AGENT_ID>\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"iH13GwqG\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresponse, err := client.DeleteAgent(ctx, \\\"<AGENT_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(response)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<AGENT_ID>\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"570QWp9t\"}],\"key\":\"Mfx1RyAb\"}]}"} />);
```

---

<a id="doc-2555922"></a>

## Environments / 创建环境

> 来源：[https://docs.volcengine.com/docs/82379/2555922?lang=zh](https://docs.volcengine.com/docs/82379/2555922?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/environments`

创建 Environment，用于配置托管智能体的运行环境。创建成功后，可在创建 Session 时通过返回的 Environment ID 引用该环境。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Body 参数

**config** `object` `必选`  |  环境配置

定义 Environment 的运行方式和启动配置。

> **说明**

* > 创建 `cloud` 环境时，需提供 `config.networking`，并在 `config.networking.type` 中选择 `unrestricted` 或 `limited`。

* > 创建 `cloud` 环境时，可以配置环境模板、资源规格、依赖包、预构建脚本、环境变量、启动脚本和产物存储。

* > 创建 `self_hosted` 环境时，`config` 内只需提供 `type`，不要配置 `networking`、`template_id`、`spec`、`packages`、`build_script`、`env`、`setup_script` 或 `tos` 等云沙箱字段。

* > 服务端会校验完整 `config` 的大小。超过当前上限时，返回 HTTP 400 `InvalidParameter`，错误信息中会给出允许的最大字节数。

**type** `string` `必选`  |  环境类型

`config.type`

Environment 的运行方式。`cloud` 表示由火山方舟提供运行环境，`self_hosted` 表示由调用方提供运行环境。

**build_script** `string`  |  预构建脚本

`config.build_script`

依赖包安装完成后执行的预构建脚本，用于提前下载依赖、编译项目或生成后续 Session 可复用的文件。脚本内容必须使用有效的 UTF\-8 编码，且不能包含 NUL 字符。

> **说明**

> 仅适用于云托管环境。省略时默认为空字符串，不执行预构建脚本。

**env** `object`  |  环境变量

`config.env`

Environment 运行时使用的环境变量，以变量名和变量值组成的字符串键值对形式传入。

> **说明**

> 最多包含 64 个键值对，所有键和值合计不超过 32 KiB。键不能为空且不能包含 `=` 或 NUL 字符，值不能包含 NUL 字符。

**networking** `object`  |  出网策略

`config.networking`

Environment 的出网配置。创建 `cloud` 环境时必填；创建 `self_hosted` 环境时无需提供。

**type** `string` `必选`  |  出网策略类型

`config.networking.type`

Environment 的出网方式。可选值：`unrestricted`、`limited`。

> **说明**

* > `unrestricted` 表示不限制出网目标，但仍受平台通用安全拦截策略约束。

* > `limited` 表示只允许访问平台运行必需的 DNS/IP 规则、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

* > `limited` 为失败关闭策略：未配置放行域名时，沙箱仍可正常启动，但对外网络访问会被全部禁止。

**allow_package_managers** `boolean`  |  允许包管理器

`config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

> **说明**

> 开启后，平台会在 `limited` 出网规则中追加包管理器软件源域名，用于安装 `apt`、`cargo`、`gem`、`go`、`npm`、`pip` 依赖。关闭或省略时，`packages` 中声明的依赖不会自动放行外部软件源。

> 如果平台侧未配置包管理器软件源域名，开启该字段会导致请求失败。

**allowed_hosts** `string[]`  |  主机白名单

`config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。

> **说明**

* > 仅支持裸域名或最左侧通配符域名，例如 `example.com`、`*.example.com`。

* > 不支持 URL、端口、路径、查询参数、IP 地址、`localhost`，也不支持中间通配符或多级通配符。

* > 最多 64 个域名。省略或传空数组时，不额外放行外部域名。

**packages** `object`  |  依赖包配置

`config.packages`

创建云环境时需要安装的依赖包。配置后，使用该 Environment 创建的 Session 可以直接使用这些依赖，无需额外执行安装命令。

> **说明**

> 每个依赖包名称去除首尾空白后不能为空，不能包含 NUL 字符，也不能以连字符开头。

**apt** `string[]`  |  apt 包

`config.packages.apt`

Environment 预构建阶段通过 apt 安装的系统包。

**cargo** `string[]`  |  Cargo 包

`config.packages.cargo`

Environment 预构建阶段通过 Cargo 安装的 Rust crate。

**gem** `string[]`  |  gem 包

`config.packages.gem`

Environment 预构建阶段通过 RubyGems 安装的 Ruby 包。

**go** `string[]`  |  go 包

`config.packages.go`

Environment 预构建阶段通过 Go 工具链安装的模块依赖。

**npm** `string[]`  |  npm 包

`config.packages.npm`

Environment 预构建阶段通过 npm 安装的 Node.js 包。

**pip** `string[]`  |  pip 包

`config.packages.pip`

Environment 预构建阶段通过 pip 安装的 Python 包。

**type** `string`  |  配置类型

`config.packages.type`

依赖包配置的类型标识。

取值固定为 `packages`。

**setup_script** `string`  |  启动脚本

`config.setup_script`

每个 Session 沙箱启动阶段执行的初始化脚本，用于准备本次运行所需的目录、短期数据或运行时配置。需要读取环境变量、Session 文件或其他运行时资源的初始化逻辑应放在该脚本中。

**spec** `string` `默认值 1x`  |  资源规格

`config.spec`

创建云环境时使用的 CPU 和内存规格。`1x`、`2x`、`4x`、`8x` 分别对应 2、4、8、16 vCPU，每个 vCPU 搭配 2 GiB 内存。省略时默认使用 `1x`。

**template_id** `string` `默认值 base`  |  模板 ID

`config.template_id`

创建云环境时使用的逻辑模板 ID：`base` 适用于常规命令行和代码执行任务；`browser` 适用于网页访问、页面解析和浏览器自动化任务；省略时使用 `base`。

**tos** `object`  |  产物存储配置

`config.tos`

指定智能体产物的持久化存储位置。

> **说明**

* > 省略 `tos` 时，智能体产物存储于火山方舟默认存储。默认存储中的文件仅临时保留，请在平台 TTL 到期前下载；需要长期保存时，配置自己的 TOS Bucket 并自行管理对象生命周期。

* > 配置 `tos` 时，必须同时提供 `bucket` 和 `prefix`。

* > `bucket` 长度为 3～63 字节，仅支持小写字母、数字和连字符，首尾必须是小写字母或数字。

* > `prefix` 最长 512 字节，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。

* > Bucket 必须与当前 API 接入地域一致，且当前项目必须具有读写权限。

* > 配置 `tos` 后，平台从 outputs 目录注册产物时，会以 `{prefix}outputs/{env-id}/{session-id}/` 作为 Files API 写入前缀。最终对象路径以 Files API 响应中的 `tos.object_key` 为准，通常还会包含 `ark_processed/{file_id}/{file_type}/{filename}`。

* > 直接调用 Files API 并传入 `tos[prefix]` 时，不会追加 Environment ID 或 Session ID，但 Files API 仍会在该前缀下生成服务侧处理目录。该规则也不表示 `resources` 中 `type: tos` 的沙箱挂载目录。

**bucket** `string`  |  TOS 桶

`config.tos.bucket`

存储智能体产物的 TOS Bucket 名称。

**prefix** `string`  |  对象前缀

`config.tos.prefix`

智能体产物在 TOS Bucket 内的基础目录前缀。平台注册 outputs 产物时，会以 `{prefix}outputs/{env-id}/{session-id}/` 作为 Files API 写入前缀。

最终对象路径以 Files API 响应中的 `tos.object_key` 为准，通常还会包含 `ark_processed/{file_id}/{file_type}/{filename}`。

**name** `string` `必选`  |  环境名称

Environment 的名称，用于在当前项目中识别和管理该环境。

> **说明**

> 名称长度为 3～64 个字符，仅支持小写字母、数字、点、下划线和连字符，且必须以小写字母或数字开头。同一项目内不能重名。

**description** `string`  |  环境描述

用于说明 Environment 的用途，最长 300 个字符。

**metadata** `object`  |  自定义元数据

用于记录 Environment 的业务属性，以字符串键值对形式传入，便于关联和管理资源。

> **说明**

> 最多包含 16 个键值对。键最长 64 个字符，值最长 512 个字符。

**scene** `string` `默认值 default`  |  场景标记

Environment 所属的业务场景。可选值：`default`、`dreams`。

## 响应参数

**created_at** `string`  |  创建时间

Environment 创建时间，采用 RFC 3339 格式的 UTC 时间。

**id** `string`  |  环境 ID

Environment ID，由服务端生成，以 `env-` 开头。

**name** `string`  |  环境名称

Environment 的名称。

**type** `string`  |  对象类型

对象类型，固定为 `environment`。

**updated_at** `string`  |  更新时间

Environment 最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**archived_at** `string`  |  归档时间

Environment 首次归档的时间，采用 RFC 3339 格式的 UTC 时间。Environment 未归档时，不返回该字段。

**config** `object`  |  环境配置

Environment 当前生效的运行配置。

**type** `string`  |  环境类型

`config.type`

Environment 的运行方式。`cloud` 表示由火山方舟提供运行环境，`self_hosted` 表示由调用方提供运行环境。

**build_script** `string`  |  预构建脚本

`config.build_script`

Environment 配置的预构建脚本，在依赖包安装后执行。

**env** `object`  |  环境变量

`config.env`

Environment 运行时使用的环境变量，以字符串键值对形式返回。

**networking** `object`  |  出网策略

`config.networking`

Environment 当前生效的出网配置。对于 `self_hosted` Environment，服务端固定返回 `type` 为 `unrestricted`。

**type** `string`  |  出网策略类型

`config.networking.type`

Environment 的出网方式。可选值：`unrestricted`、`limited`。

> **说明**

* > `unrestricted` 表示不限制出网目标，但仍受平台通用安全拦截策略约束。

* > `limited` 表示只允许访问平台运行必需的 DNS/IP 规则、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

* > `limited` 为失败关闭策略：未配置放行域名时，沙箱仍可正常启动，但对外网络访问会被全部禁止。

**allow_package_managers** `boolean`  |  允许包管理器

`config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

> **说明**

> 开启后，平台会在 `limited` 出网规则中追加包管理器软件源域名，用于安装 `apt`、`cargo`、`gem`、`go`、`npm`、`pip` 依赖。关闭或省略时，`packages` 中声明的依赖不会自动放行外部软件源。

> 如果平台侧未配置包管理器软件源域名，开启该字段会导致请求失败。

**allowed_hosts** `string[]`  |  主机白名单

`config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。

> **说明**

* > 仅支持裸域名或最左侧通配符域名，例如 `example.com`、`*.example.com`。

* > 不支持 URL、端口、路径、查询参数、IP 地址、`localhost`，也不支持中间通配符或多级通配符。

* > 最多 64 个域名。省略或传空数组时，不额外放行外部域名。

**packages** `object`  |  依赖包配置

`config.packages`

Environment 配置的依赖包。

**apt** `string[]`  |  apt 包

`config.packages.apt`

Environment 预构建阶段通过 apt 安装的系统包。

**cargo** `string[]`  |  Cargo 包

`config.packages.cargo`

Environment 预构建阶段通过 Cargo 安装的 Rust crate。

**gem** `string[]`  |  gem 包

`config.packages.gem`

Environment 预构建阶段通过 RubyGems 安装的 Ruby 包。

**go** `string[]`  |  go 包

`config.packages.go`

Environment 预构建阶段通过 Go 工具链安装的模块依赖。

**npm** `string[]`  |  npm 包

`config.packages.npm`

Environment 预构建阶段通过 npm 安装的 Node.js 包。

**pip** `string[]`  |  pip 包

`config.packages.pip`

Environment 预构建阶段通过 pip 安装的 Python 包。

**type** `string`  |  配置类型

`config.packages.type`

依赖包配置的类型标识。

取值固定为 `packages`。

**setup_script** `string`  |  启动脚本

`config.setup_script`

Environment 配置的启动脚本，每个 Session 沙箱启动时执行。

**spec** `string`  |  资源规格

`config.spec`

Environment 当前生效的云沙箱资源规格。`1x`、`2x`、`4x`、`8x` 分别对应 2、4、8、16 vCPU，每个 vCPU 搭配 2 GiB 内存。

**template_id** `string`  |  模板 ID

`config.template_id`

Environment 当前生效的云环境模板。`base` 表示基础模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`config.tos`

智能体产物的持久化存储位置。

> **说明**

> 省略 `tos` 时，智能体产物存储于火山方舟默认存储。默认存储中的文件仅临时保留，请在平台 TTL 到期前下载；需要长期保存时，配置自己的 TOS Bucket 并自行管理对象生命周期。

**bucket** `string`  |  TOS 桶

`config.tos.bucket`

存储智能体产物的 TOS Bucket 名称。

**prefix** `string`  |  对象前缀

`config.tos.prefix`

智能体产物在 TOS Bucket 内的基础目录前缀。平台注册 outputs 产物时，会以 `{prefix}outputs/{env-id}/{session-id}/` 作为 Files API 写入前缀。

最终对象路径以 Files API 响应中的 `tos.object_key` 为准，通常还会包含 `ark_processed/{file_id}/{file_type}/{filename}`。

**description** `string`  |  环境描述

Environment 的用途说明。

**metadata** `object`  |  自定义元数据

Environment 的自定义业务属性，以字符串键值对形式返回。

**scene** `string`  |  场景标记

Environment 所属的业务场景。可选值：`default`、`dreams`。

**tag** `string`  |  资源来源

Environment 的来源类型。`template` 表示平台预置模板，`environment` 表示账号下创建的 Environment。

**template_version** `string`  |  模板版本

Environment 来源为模板时的模板版本号；普通 Environment 不返回该字段。

---

<a id="doc-2555924"></a>

## Environments / 查询环境列表

> 来源：[https://docs.volcengine.com/docs/82379/2555924?lang=zh](https://docs.volcengine.com/docs/82379/2555924?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/environments`

查询当前项目下的 Environment 列表，并使用服务端返回的下一页标识继续获取结果。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**include_archived** `boolean` `默认值 false`  |  包含已归档环境

是否在结果中包含已归档 Environment。省略或设为 `false` 时，只返回未归档 Environment；设为 `true` 时，同时返回已归档和未归档 Environment。

**limit** `integer` `默认值 20`  |  每页数量

控制单次请求返回的 Environment 数量。

**取值范围**：`[1, 100]`

**page** `string`  |  下一页标识

分页游标。首次查询时省略；后续查询将上一页响应中的 `next_page` 原样传入，不要解析或修改。响应未返回 `next_page` 时表示没有更多结果。

> **说明**

> 不要解析或自行构造下一页标识。

**scene** `string`  |  场景标记

按 Environment 所属的业务场景筛选结果。可选值：`default`、`dreams`。

**tag** `string`  |  来源筛选

按环境来源类型筛选。`template` 返回预置环境，`environment` 返回自定义环境，空字符串或省略时预置环境优先，统一分页。取值：`template` / `environment` / ``。

## 响应参数

**data** `object[]`  |  环境列表

本次请求返回的 Environment 列表，服务端按创建时间降序排列。

> **说明**

> 当前项目中没有 Environment 时，返回空数组。

**created_at** `string`  |  创建时间

`data.created_at`

Environment 创建时间，采用 RFC 3339 格式的 UTC 时间。

**id** `string`  |  环境 ID

`data.id`

Environment ID，由服务端生成，以 `env-` 开头。

**name** `string`  |  环境名称

`data.name`

Environment 的名称。

**type** `string`  |  对象类型

`data.type`

对象类型，固定为 `environment`。

**updated_at** `string`  |  更新时间

`data.updated_at`

Environment 最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**archived_at** `string`  |  归档时间

`data.archived_at`

Environment 首次归档的时间，采用 RFC 3339 格式的 UTC 时间。Environment 未归档时，不返回该字段。

**config** `object`  |  环境配置

`data.config`

Environment 当前生效的运行配置。

**type** `string`  |  环境类型

`data.config.type`

Environment 的运行方式。`cloud` 表示由火山方舟提供运行环境，`self_hosted` 表示由调用方提供运行环境。

**build_script** `string`  |  预构建脚本

`data.config.build_script`

Environment 配置的预构建脚本，在依赖包安装后执行。

**env** `object`  |  环境变量

`data.config.env`

Environment 运行时使用的环境变量，以字符串键值对形式返回。

**networking** `object`  |  出网策略

`data.config.networking`

Environment 当前生效的出网配置。对于 `self_hosted` Environment，服务端固定返回 `type` 为 `unrestricted`。

**type** `string`  |  出网策略类型

`data.config.networking.type`

Environment 的出网方式。可选值：`unrestricted`、`limited`。

> **说明**

* > `unrestricted` 表示不限制出网目标，但仍受平台通用安全拦截策略约束。

* > `limited` 表示只允许访问平台运行必需的 DNS/IP 规则、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

* > `limited` 为失败关闭策略：未配置放行域名时，沙箱仍可正常启动，但对外网络访问会被全部禁止。

**allow_package_managers** `boolean`  |  允许包管理器

`data.config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

> **说明**

> 为 `true` 时，表示 `limited` 出网规则已追加平台配置的软件源域名，用于安装 `apt`、`cargo`、`gem`、`go`、`npm`、`pip` 依赖。

**allowed_hosts** `string[]`  |  主机白名单

`data.config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。

> **说明**

> 仅支持裸域名或最左侧通配符域名，例如 `example.com`、`*.example.com`。不支持 URL、端口、路径、查询参数、IP 地址、`localhost`，也不支持中间通配符或多级通配符。最多 64 个域名。

**packages** `object`  |  依赖包配置

`data.config.packages`

Environment 配置的依赖包。

**apt** `string[]`  |  apt 包

`data.config.packages.apt`

Environment 预构建阶段通过 apt 安装的系统包。

**cargo** `string[]`  |  Cargo 包

`data.config.packages.cargo`

Environment 预构建阶段通过 Cargo 安装的 Rust crate。

**gem** `string[]`  |  gem 包

`data.config.packages.gem`

Environment 预构建阶段通过 RubyGems 安装的 Ruby 包。

**go** `string[]`  |  go 包

`data.config.packages.go`

Environment 预构建阶段通过 Go 工具链安装的模块依赖。

**npm** `string[]`  |  npm 包

`data.config.packages.npm`

Environment 预构建阶段通过 npm 安装的 Node.js 包。

**pip** `string[]`  |  pip 包

`data.config.packages.pip`

Environment 预构建阶段通过 pip 安装的 Python 包。

**type** `string`  |  配置类型

`data.config.packages.type`

依赖包配置的类型标识。

取值固定为 `packages`。

**setup_script** `string`  |  启动脚本

`data.config.setup_script`

Environment 配置的启动脚本，每个 Session 沙箱启动时执行。

**spec** `string`  |  资源规格

`data.config.spec`

Environment 当前生效的云沙箱资源规格。`1x`、`2x`、`4x`、`8x` 分别对应 2、4、8、16 vCPU，每个 vCPU 搭配 2 GiB 内存。

**template_id** `string`  |  模板 ID

`data.config.template_id`

Environment 当前生效的云环境模板。`base` 表示基础模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`data.config.tos`

智能体产物的持久化存储位置。

> **说明**

> 省略 `tos` 时，智能体产物存储于火山方舟默认存储。默认存储中的文件仅临时保留，请在平台 TTL 到期前下载；需要长期保存时，配置自己的 TOS Bucket 并自行管理对象生命周期。

**bucket** `string`  |  TOS 桶

`data.config.tos.bucket`

存储智能体产物的 TOS Bucket 名称。

**prefix** `string`  |  对象前缀

`data.config.tos.prefix`

智能体产物在 TOS Bucket 内的基础目录前缀。平台注册 outputs 产物时，会以 `{prefix}outputs/{env-id}/{session-id}/` 作为 Files API 写入前缀。

最终对象路径以 Files API 响应中的 `tos.object_key` 为准，通常还会包含 `ark_processed/{file_id}/{file_type}/{filename}`。

**description** `string`  |  环境描述

`data.description`

Environment 的用途说明。

**metadata** `object`  |  自定义元数据

`data.metadata`

Environment 的自定义业务属性，以字符串键值对形式返回。

**scene** `string`  |  场景标记

`data.scene`

Environment 所属的业务场景。可选值：`default`、`dreams`。

**tag** `string`  |  资源来源

`data.tag`

Environment 的来源类型。`template` 表示预置环境，`environment` 表示自定义环境。

**template_version** `string`  |  模板版本

`data.template_version`

预置环境的模板版本号；自定义环境不返回该字段。

**next_page** `string`  |  下一页标识

下一页标识。无更多数据时不返回该字段。

---

<a id="doc-2555927"></a>

## Environments / 查询环境详情

> 来源：[https://docs.volcengine.com/docs/82379/2555927?lang=zh](https://docs.volcengine.com/docs/82379/2555927?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/environments/{environment_id}`

查询当前项目中指定 Environment 的详细信息。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environment_id** `string` `必选`  |  环境 ID

要查询的 Environment ID，以 `env-` 开头。可从创建环境或查询环境列表接口的响应中获取。

> **说明**

> 本接口仅查询当前 API Key 所属项目中的 Environment。Environment 不存在或不属于当前项目时，接口返回 HTTP 404 `InvalidEnvironment.NotFound`。

## 响应参数

**created_at** `string`  |  创建时间

Environment 创建时间，采用 RFC 3339 格式的 UTC 时间。

**id** `string`  |  环境 ID

Environment ID，由服务端生成，以 `env-` 开头。

**name** `string`  |  环境名称

Environment 的名称。

**type** `string`  |  对象类型

对象类型，固定为 `environment`。

**updated_at** `string`  |  更新时间

Environment 最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**archived_at** `string`  |  归档时间

Environment 首次归档的时间，采用 RFC 3339 格式的 UTC 时间。Environment 未归档时，不返回该字段。

**config** `object`  |  环境配置

Environment 当前生效的运行配置。

**type** `string`  |  环境类型

`config.type`

Environment 的运行方式。`cloud` 表示由火山方舟提供运行环境，`self_hosted` 表示由调用方提供运行环境。

**build_script** `string`  |  预构建脚本

`config.build_script`

Environment 配置的预构建脚本，在依赖包安装后执行。

**env** `object`  |  环境变量

`config.env`

Environment 运行时使用的环境变量，以字符串键值对形式返回。

**networking** `object`  |  出网策略

`config.networking`

Environment 当前生效的出网配置。对于 `self_hosted` Environment，服务端固定返回 `type` 为 `unrestricted`。

**type** `string`  |  出网策略类型

`config.networking.type`

Environment 的出网方式。可选值：`unrestricted`、`limited`。

> **说明**

* > `unrestricted` 表示不限制出网目标，但仍受平台通用安全拦截策略约束。

* > `limited` 表示只允许访问平台运行必需的 DNS/IP 规则、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

* > `limited` 为失败关闭策略：未配置放行域名时，沙箱仍可正常启动，但对外网络访问会被全部禁止。

**allow_package_managers** `boolean`  |  允许包管理器

`config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

> **说明**

> 为 `true` 时，表示 `limited` 出网规则已追加平台配置的软件源域名，用于安装 `apt`、`cargo`、`gem`、`go`、`npm`、`pip` 依赖。

**allowed_hosts** `string[]`  |  主机白名单

`config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。

> **说明**

> 仅支持裸域名或最左侧通配符域名，例如 `example.com`、`*.example.com`。不支持 URL、端口、路径、查询参数、IP 地址、`localhost`，也不支持中间通配符或多级通配符。最多 64 个域名。

**packages** `object`  |  依赖包配置

`config.packages`

Environment 配置的依赖包。

**apt** `string[]`  |  apt 包

`config.packages.apt`

Environment 预构建阶段通过 apt 安装的系统包。

**cargo** `string[]`  |  Cargo 包

`config.packages.cargo`

Environment 预构建阶段通过 Cargo 安装的 Rust crate。

**gem** `string[]`  |  gem 包

`config.packages.gem`

Environment 预构建阶段通过 RubyGems 安装的 Ruby 包。

**go** `string[]`  |  go 包

`config.packages.go`

Environment 预构建阶段通过 Go 工具链安装的模块依赖。

**npm** `string[]`  |  npm 包

`config.packages.npm`

Environment 预构建阶段通过 npm 安装的 Node.js 包。

**pip** `string[]`  |  pip 包

`config.packages.pip`

Environment 预构建阶段通过 pip 安装的 Python 包。

**type** `string`  |  配置类型

`config.packages.type`

依赖包配置的类型标识。

取值固定为 `packages`。

**setup_script** `string`  |  启动脚本

`config.setup_script`

Environment 配置的启动脚本，每个 Session 沙箱启动时执行。

**spec** `string`  |  资源规格

`config.spec`

Environment 当前生效的云沙箱资源规格。`1x`、`2x`、`4x`、`8x` 分别对应 2、4、8、16 vCPU，每个 vCPU 搭配 2 GiB 内存。

**template_id** `string`  |  模板 ID

`config.template_id`

Environment 当前生效的云环境模板。`base` 表示基础模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`config.tos`

智能体产物的持久化存储位置。

> **说明**

> 省略 `tos` 时，智能体产物存储于火山方舟默认存储。默认存储中的文件仅临时保留，请在平台 TTL 到期前下载；需要长期保存时，配置自己的 TOS Bucket 并自行管理对象生命周期。

**bucket** `string`  |  TOS 桶

`config.tos.bucket`

存储智能体产物的 TOS Bucket 名称。

**prefix** `string`  |  对象前缀

`config.tos.prefix`

智能体产物在 TOS Bucket 内的基础目录前缀。平台注册 outputs 产物时，会以 `{prefix}outputs/{env-id}/{session-id}/` 作为 Files API 写入前缀。

最终对象路径以 Files API 响应中的 `tos.object_key` 为准，通常还会包含 `ark_processed/{file_id}/{file_type}/{filename}`。

**description** `string`  |  环境描述

Environment 的用途说明。

**metadata** `object`  |  自定义元数据

Environment 的自定义业务属性，以字符串键值对形式返回。

**scene** `string`  |  场景标记

Environment 所属的业务场景。可选值：`default`、`dreams`。

**tag** `string`  |  资源来源

Environment 的来源类型。`template` 表示平台预置模板，`environment` 表示账号下创建的 Environment。

**template_version** `string`  |  模板版本

Environment 来源为模板时的模板版本号；普通 Environment 不返回该字段。

---

<a id="doc-2555928"></a>

## Environments / 更新环境

> 来源：[https://docs.volcengine.com/docs/82379/2555928?lang=zh](https://docs.volcengine.com/docs/82379/2555928?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/environments/{environment_id}`

更新指定 Environment 的名称、描述、运行配置或自定义元数据。

更新后的运行配置只对后续新建的 Session 生效；已创建的 Session 继续使用创建时的配置。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environment_id** `string` `必选`  |  环境 ID

要更新的 Environment ID，以 `env-` 开头。可从创建环境或查询环境列表接口的响应中获取。

### Body 参数

**config** `object`  |  环境配置

指定需要更新的 Environment 运行配置。

> **说明**

* > 省略整个 `config` 或传 `null` 时，不修改 Environment 的运行配置。

* > 仅云托管环境支持更新环境模板、资源规格、依赖包、预构建脚本、环境变量、启动脚本和产物存储；自托管环境不支持修改运行配置。

* > 服务端会校验合并后的完整配置。超过当前上限时，返回 HTTP 400 `InvalidParameter`，错误信息中会给出允许的最大字节数。

**build_script** `string`  |  预构建脚本

`config.build_script`

依赖包安装完成后执行的预构建脚本，用于提前下载依赖、编译项目或生成后续 Session 可复用的文件。脚本内容必须使用有效的 UTF\-8 编码，且不能包含 NUL 字符。

> **说明**

> 省略或传 `null` 时保留原有预构建脚本；传入字符串时替换原值，传入空字符串 `""` 时清空。该字段仅适用于云托管环境。

**env** `object`  |  环境变量

`config.env`

Environment 运行时使用的环境变量，以变量名和变量值组成的字符串键值对形式传入。

> **说明**

* > 省略或传 `null` 时保留原有环境变量；传入对象时整体替换现有 `env` 映射，传入空对象 `{}` 时清空环境变量。

* > 最多包含 64 个键值对，所有键和值合计不超过 32 KiB。键不能为空且不能包含 `=` 或 NUL 字符，值不能包含 NUL 字符。

**networking** `object`  |  出网策略

`config.networking`

Environment 的出网配置。

> **说明**

> 省略或传 `null` 时保留原有出网策略；传入对象时整体替换现有 `networking` 配置。

> 云托管环境的 `networking.type` 可设为 `unrestricted` 或 `limited`。

**type** `string` `必选`  |  出网策略类型

`config.networking.type`

Environment 的出网方式。可选值：`unrestricted`、`limited`。

> **说明**

* > `unrestricted` 表示不限制出网目标，但仍受平台通用安全拦截策略约束。

* > `limited` 表示只允许访问平台运行必需的 DNS/IP 规则、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

* > `limited` 为失败关闭策略：未配置放行域名时，沙箱仍可正常启动，但对外网络访问会被全部禁止。

**allow_package_managers** `boolean`  |  允许包管理器

`config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

> **说明**

> 开启后，平台会在 `limited` 出网规则中追加包管理器软件源域名，用于安装 `apt`、`cargo`、`gem`、`go`、`npm`、`pip` 依赖。关闭或省略时，`packages` 中声明的依赖不会自动放行外部软件源。

> 如果平台侧未配置包管理器软件源域名，开启该字段会导致请求失败。

**allowed_hosts** `string[]`  |  主机白名单

`config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。

> **说明**

* > 仅支持裸域名或最左侧通配符域名，例如 `example.com`、`*.example.com`。

* > 不支持 URL、端口、路径、查询参数、IP 地址、`localhost`，也不支持中间通配符或多级通配符。

* > 最多 64 个域名。省略或传空数组时，不额外放行外部域名。

**packages** `object`  |  依赖包配置

`config.packages`

为后续新建的 Session 配置依赖包。更新后，使用该 Environment 创建的 Session 可以直接使用这些依赖，无需额外执行安装命令。

> **说明**

* > 省略或传 `null` 时保留原有依赖包配置；传入对象时整体替换现有 `packages` 配置；传入空对象 `{}` 时清空全部依赖包配置。

* > 需要追加依赖时，先读取现有配置，在本地合并后完整传入。

* > 每个依赖包名称去除首尾空白后不能为空，不能包含 NUL 字符，也不能以连字符开头。

**apt** `string[]`  |  apt 包

`config.packages.apt`

Environment 预构建阶段通过 apt 安装的系统包。

**cargo** `string[]`  |  Cargo 包

`config.packages.cargo`

Environment 预构建阶段通过 Cargo 安装的 Rust crate。

**gem** `string[]`  |  gem 包

`config.packages.gem`

Environment 预构建阶段通过 RubyGems 安装的 Ruby 包。

**go** `string[]`  |  go 包

`config.packages.go`

Environment 预构建阶段通过 Go 工具链安装的模块依赖。

**npm** `string[]`  |  npm 包

`config.packages.npm`

Environment 预构建阶段通过 npm 安装的 Node.js 包。

**pip** `string[]`  |  pip 包

`config.packages.pip`

Environment 预构建阶段通过 pip 安装的 Python 包。

**type** `string`  |  配置类型

`config.packages.type`

依赖包配置的类型标识。

取值固定为 `packages`。

**setup_script** `string`  |  启动脚本

`config.setup_script`

每个 Session 沙箱启动阶段执行的初始化脚本，用于准备本次运行所需的目录、短期数据或运行时配置。需要读取环境变量、Session 文件或其他运行时资源的初始化逻辑应放在该脚本中。

> **说明**

> 省略或传 `null` 时保留原有启动脚本；传入字符串时替换原值，传入空字符串 `""` 时清空。

**spec** `string`  |  资源规格

`config.spec`

云环境使用的 CPU 和内存规格。`1x`、`2x`、`4x`、`8x` 分别对应 2、4、8、16 vCPU，每个 vCPU 搭配 2 GiB 内存。

> **说明**

> 省略或传 `null` 时保留原有资源规格；传入 `1x`、`2x`、`4x` 或 `8x` 时替换原值。该字段仅适用于云托管环境。

**template_id** `string`  |  模板 ID

`config.template_id`

云环境使用的逻辑模板 ID。`base` 适用于常规命令行和代码执行任务，`browser` 适用于网页访问、页面解析和浏览器自动化任务。

> **说明**

> 省略或传 `null` 时保留原有模板 ID；传入 `base` 或 `browser` 时替换原值。该字段仅适用于云托管环境。

**tos** `object`  |  产物存储配置

`config.tos`

指定智能体产物的持久化存储位置。

> **说明**

* > 省略或传 `null` 时保留原有产物存储配置。

* > 显式传入时整体替换现有 `tos` 配置，并且必须同时提供 `bucket` 和 `prefix`；空对象 `{}` 或仅提供一个字段会被拒绝。

* > 当前接口不支持清空已配置的 `tos`。如需改用火山方舟默认存储，请新建一个不配置 `tos` 的 Environment。

* > `bucket` 长度为 3～63 字节，仅支持小写字母、数字和连字符，首尾必须是小写字母或数字。

* > `prefix` 最长 512 字节，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。

* > Bucket 必须与当前 API 接入地域一致，且当前项目必须具有读写权限。

* > 更新 Environment 只影响之后创建的 Session，已有 Session 继续使用创建时保存的 Environment 配置。

**bucket** `string`  |  TOS 桶

`config.tos.bucket`

存储智能体产物的 TOS Bucket 名称。

**prefix** `string`  |  对象前缀

`config.tos.prefix`

智能体产物在 TOS Bucket 内的基础目录前缀。平台注册 outputs 产物时，会以 `{prefix}outputs/{env-id}/{session-id}/` 作为 Files API 写入前缀。

最终对象路径以 Files API 响应中的 `tos.object_key` 为准，通常还会包含 `ark_processed/{file_id}/{file_type}/{filename}`。

**type** `string`  |  环境类型

`config.type`

Environment 的运行方式。`cloud` 表示由火山方舟提供运行环境，`self_hosted` 表示由调用方提供运行环境。

> **说明**

> 省略或传 `null` 时保留当前类型。提供时必须设为 `cloud` 或 `self_hosted`，服务端会按合并后的类型校验完整配置。

**description** `string`  |  环境描述

用于说明 Environment 的用途，最长 300 个字符。省略或传 `null` 时保留原值，传空字符串 `""` 时清空。

**metadata** `object`  |  自定义元数据

用于记录 Environment 的业务属性，以字符串键值对形式传入，便于关联和管理资源。

> **说明**

* > 省略、传 `null` 或传空对象 `{}` 时，不修改自定义元数据。

* > **按键更新**：非空值用于新增或覆盖，空字符串用于删除对应键。更新后最多包含 16 个键值对，键最长 64 个字符，值最长 512 个字符。

**name** `string`  |  环境名称

用于修改 Environment 名称，便于按当前用途识别和管理环境。

> **说明**

* > 省略或传 `null` 时，保留当前名称。

* > 名称长度为 3～64 个字符，仅支持小写字母、数字、点、下划线和连字符，且必须以小写字母或数字开头。服务端不会自动去除首尾空格或转换大小写。

* > 新名称在当前项目内必须唯一。如果已被其他未删除的 Environment 使用，服务端返回 HTTP 409 `ResourceConflict`。

* > 修改名称不会改变 Environment ID，也不会更改已有 Agent 或 Session 的 Environment 关联。

## 响应参数

**created_at** `string`  |  创建时间

Environment 创建时间，采用 RFC 3339 格式的 UTC 时间。

**id** `string`  |  环境 ID

Environment ID，由服务端生成，以 `env-` 开头。

**name** `string`  |  环境名称

Environment 的名称。

**type** `string`  |  对象类型

对象类型，固定为 `environment`。

**updated_at** `string`  |  更新时间

Environment 最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**archived_at** `string`  |  归档时间

Environment 首次归档的时间，采用 RFC 3339 格式的 UTC 时间。Environment 未归档时，不返回该字段。

**config** `object`  |  环境配置

Environment 当前生效的运行配置。

**type** `string`  |  环境类型

`config.type`

Environment 的运行方式。`cloud` 表示由火山方舟提供运行环境，`self_hosted` 表示由调用方提供运行环境。

**build_script** `string`  |  预构建脚本

`config.build_script`

Environment 配置的预构建脚本，在依赖包安装后执行。

**env** `object`  |  环境变量

`config.env`

Environment 运行时使用的环境变量，以字符串键值对形式返回。

**networking** `object`  |  出网策略

`config.networking`

Environment 当前生效的出网配置。对于 `self_hosted` Environment，服务端固定返回 `type` 为 `unrestricted`。

**type** `string`  |  出网策略类型

`config.networking.type`

Environment 的出网方式。可选值：`unrestricted`、`limited`。

> **说明**

* > `unrestricted` 表示不限制出网目标，但仍受平台通用安全拦截策略约束。

* > `limited` 表示只允许访问平台运行必需的 DNS/IP 规则、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

* > `limited` 为失败关闭策略：未配置放行域名时，沙箱仍可正常启动，但对外网络访问会被全部禁止。

**allow_package_managers** `boolean`  |  允许包管理器

`config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

> **说明**

> 开启后，平台会在 `limited` 出网规则中追加包管理器软件源域名，用于安装 `apt`、`cargo`、`gem`、`go`、`npm`、`pip` 依赖。关闭或省略时，`packages` 中声明的依赖不会自动放行外部软件源。

> 如果平台侧未配置包管理器软件源域名，开启该字段会导致请求失败。

**allowed_hosts** `string[]`  |  主机白名单

`config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。

> **说明**

* > 仅支持裸域名或最左侧通配符域名，例如 `example.com`、`*.example.com`。

* > 不支持 URL、端口、路径、查询参数、IP 地址、`localhost`，也不支持中间通配符或多级通配符。

* > 最多 64 个域名。省略或传空数组时，不额外放行外部域名。

**packages** `object`  |  依赖包配置

`config.packages`

Environment 配置的依赖包。

**apt** `string[]`  |  apt 包

`config.packages.apt`

Environment 预构建阶段通过 apt 安装的系统包。

**cargo** `string[]`  |  Cargo 包

`config.packages.cargo`

Environment 预构建阶段通过 Cargo 安装的 Rust crate。

**gem** `string[]`  |  gem 包

`config.packages.gem`

Environment 预构建阶段通过 RubyGems 安装的 Ruby 包。

**go** `string[]`  |  go 包

`config.packages.go`

Environment 预构建阶段通过 Go 工具链安装的模块依赖。

**npm** `string[]`  |  npm 包

`config.packages.npm`

Environment 预构建阶段通过 npm 安装的 Node.js 包。

**pip** `string[]`  |  pip 包

`config.packages.pip`

Environment 预构建阶段通过 pip 安装的 Python 包。

**type** `string`  |  配置类型

`config.packages.type`

依赖包配置的类型标识。

取值固定为 `packages`。

**setup_script** `string`  |  启动脚本

`config.setup_script`

Environment 配置的启动脚本，每个 Session 沙箱启动时执行。

**spec** `string`  |  资源规格

`config.spec`

Environment 当前生效的云沙箱资源规格。`1x`、`2x`、`4x`、`8x` 分别对应 2、4、8、16 vCPU，每个 vCPU 搭配 2 GiB 内存。

**template_id** `string`  |  模板 ID

`config.template_id`

Environment 当前生效的云环境模板。`base` 表示基础模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`config.tos`

智能体产物的持久化存储位置。

> **说明**

> 省略 `tos` 时，智能体产物存储于火山方舟默认存储。默认存储中的文件仅临时保留，请在平台 TTL 到期前下载；需要长期保存时，配置自己的 TOS Bucket 并自行管理对象生命周期。

**bucket** `string`  |  TOS 桶

`config.tos.bucket`

存储智能体产物的 TOS Bucket 名称。

**prefix** `string`  |  对象前缀

`config.tos.prefix`

智能体产物在 TOS Bucket 内的基础目录前缀。平台注册 outputs 产物时，会以 `{prefix}outputs/{env-id}/{session-id}/` 作为 Files API 写入前缀。

最终对象路径以 Files API 响应中的 `tos.object_key` 为准，通常还会包含 `ark_processed/{file_id}/{file_type}/{filename}`。

**description** `string`  |  环境描述

Environment 的用途说明。

**metadata** `object`  |  自定义元数据

Environment 的自定义业务属性，以字符串键值对形式返回。

**scene** `string`  |  场景标记

Environment 所属的业务场景。可选值：`default`、`dreams`。

**tag** `string`  |  资源来源

Environment 的来源类型。`template` 表示平台预置模板，`environment` 表示账号下创建的 Environment。

**template_version** `string`  |  模板版本

Environment 来源为模板时的模板版本号；普通 Environment 不返回该字段。

---

<a id="doc-2798353"></a>

## Environments / 归档环境

> 来源：[https://docs.volcengine.com/docs/82379/2798353?lang=zh](https://docs.volcengine.com/docs/82379/2798353?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/environments/{environment_id}/archive`

当某个 Environment 不再承接新会话，但仍需保留配置供查询时，调用本接口将其归档。归档后，方舟保留 Environment 的控制面配置记录并写入 `archived_at`，但不会迁移或备份云沙箱、TOS 对象，以及企业侧 Worker、Sandbox、文件、日志和产物。

归档后的 Environment 不能更新，也不能用于创建新会话，但已有会话会继续使用创建时保存的环境配置；重复调用不会改变首次归档时间。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environment_id** `string` `必选`  |  环境 ID

要归档的 Environment ID，以 `env-` 开头。可从创建环境响应或环境列表中获取。

## 响应参数

**created_at** `string`  |  创建时间

Environment 创建时间，采用 RFC 3339 格式的 UTC 时间。

**id** `string`  |  环境 ID

Environment ID，由服务端生成，以 `env-` 开头。

**name** `string`  |  环境名称

Environment 的名称。

**type** `string`  |  对象类型

对象类型，固定为 `environment`。

**updated_at** `string`  |  更新时间

Environment 最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**archived_at** `string`  |  归档时间

Environment 首次归档的时间，采用 RFC 3339 格式的 UTC 时间。归档接口成功后返回该字段；重复归档时保持不变。

**config** `object`  |  环境配置

Environment 当前生效的运行配置。

**type** `string`  |  环境类型

`config.type`

Environment 的运行方式。`cloud` 表示由火山方舟提供运行环境，`self_hosted` 表示由调用方提供运行环境。

**build_script** `string`  |  预构建脚本

`config.build_script`

构建 Environment 运行环境时执行的脚本，在依赖包安装完成后运行。

**env** `object`  |  环境变量

`config.env`

Environment 运行时使用的环境变量，以字符串键值对形式返回。

**networking** `object`  |  出网策略

`config.networking`

Environment 当前生效的出网配置。对于 `self_hosted` Environment，服务端固定返回 `type` 为 `unrestricted`。

**type** `string`  |  出网策略类型

`config.networking.type`

Environment 的出网策略。可选值：`unrestricted`、`limited`。

> **说明**

* > `unrestricted` 表示不限制出网目标，但仍受平台通用安全拦截策略约束。

* > `limited` 表示除平台维持环境运行所需的网络目标外，仅允许访问 `allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config.networking.allow_package_managers`

限定出网模式下，是否额外允许访问平台配置的包管理器软件源。

> **说明**

> 为 `true` 时，表示 `limited` 出网规则已追加平台配置的软件源域名，用于安装 `apt`、`cargo`、`gem`、`go`、`npm`、`pip` 依赖。

**allowed_hosts** `string[]`  |  主机白名单

`config.networking.allowed_hosts`

限定出网模式下，沙箱可以直接访问的外部域名列表。

> **说明**

> 返回值为裸域名或最左侧通配符域名，例如 `example.com`、`*.example.com`；不会包含 URL、端口、路径、查询参数、IP 地址或 `localhost`。最多 64 个域名。

**packages** `object`  |  依赖包配置

`config.packages`

从该 Environment 创建 Session 沙箱时预装的依赖包。

**apt** `string[]`  |  apt 包

`config.packages.apt`

Environment 启动时通过 apt 预装的系统包。

**cargo** `string[]`  |  Cargo 包

`config.packages.cargo`

Environment 启动时通过 Cargo 预装的 Rust crate。

**gem** `string[]`  |  gem 包

`config.packages.gem`

Environment 启动时通过 RubyGems 预装的 Ruby 包。

**go** `string[]`  |  go 包

`config.packages.go`

Environment 启动时通过 Go 工具链预装的模块依赖。

**npm** `string[]`  |  npm 包

`config.packages.npm`

Environment 启动时通过 npm 预装的 Node.js 包。

**pip** `string[]`  |  pip 包

`config.packages.pip`

Environment 启动时通过 pip 预装的 Python 包。

**type** `string`  |  配置类型

`config.packages.type`

依赖包配置的类型标识。

取值固定为 `packages`。

**setup_script** `string`  |  启动脚本

`config.setup_script`

每个 Session 沙箱启动时执行的脚本。

**spec** `string`  |  资源规格

`config.spec`

Environment 当前使用的云沙箱资源规格。`1x`、`2x`、`4x`、`8x` 分别对应 2、4、8、16 vCPU，每个 vCPU 搭配 2 GiB 内存。

**template_id** `string`  |  模板 ID

`config.template_id`

Environment 当前生效的云环境模板。`base` 表示基础模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`config.tos`

智能体产物的持久化存储位置。

**bucket** `string`  |  TOS 桶

`config.tos.bucket`

存储智能体产物的 TOS Bucket 名称。

**prefix** `string`  |  对象前缀

`config.tos.prefix`

智能体产物在 TOS Bucket 内的基础目录前缀。平台注册 outputs 产物时，会以 `{prefix}outputs/{env-id}/{session-id}/` 作为 Files API 写入前缀。

最终对象路径以 Files API 响应中的 `tos.object_key` 为准，通常还会包含 `ark_processed/{file_id}/{file_type}/{filename}`。

**description** `string`  |  环境描述

Environment 的用途说明。

**metadata** `object`  |  自定义元数据

Environment 的自定义业务属性，以字符串键值对形式返回。

**scene** `string`  |  场景标记

Environment 所属的业务场景。可选值：`default`、`dreams`。

**tag** `string`  |  资源来源

Environment 的来源类型。`template` 表示平台预置模板，`environment` 表示账号下创建的 Environment。

**template_version** `string`  |  模板版本

Environment 来源为模板时的模板版本号；普通 Environment 不返回该字段。

---

<a id="doc-2555930"></a>

## Environments / 删除环境

> 来源：[https://docs.volcengine.com/docs/82379/2555930?lang=zh](https://docs.volcengine.com/docs/82379/2555930?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/environments/{environment_id}`

永久删除当前项目中指定的 Environment。仅当该 Environment 不再关联任何未删除的 Session 时才能删除；`status` 为 `terminated`（已终止）或 `archived_at` 已有值（已归档）的 Session 仍需先删除。

> **删除条件**

> 只要 Environment 仍关联未删除的 Session，服务端就会返回 HTTP 400 `InvalidAction`。`status` 为 `terminated`（已终止）或 `archived_at` 已有值（已归档）的 Session 仍计入关联关系；请先删除所有关联 Session，再删除 Environment。

> 删除操作不可撤销。Environment 不存在、已删除或不属于当前项目时，接口返回 HTTP 404 `InvalidEnvironment.NotFound`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environment_id** `string` `必选`  |  环境 ID

要删除的 Environment ID，以 `env-` 开头。可从创建环境或查询环境列表接口的响应中获取。

## 响应参数

**id** `string`  |  环境 ID

已删除的 Environment ID，以 `env-` 开头，与路径参数中的值相同。

**type** `string`  |  对象类型

对象类型，固定为 `environment_deleted`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"删除环境\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X DELETE \\\"https://ark.cn-beijing.volces.com/api/v3/environments/<ENVIRONMENT_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"env-example\\\",\\n  \\\"type\\\": \\\"environment_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"YrUlaZ41\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nresponse = client.environments.delete(\\\"<ENVIRONMENT_ID>\\\")\\nprint(response)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"env-example\\\",\\n  \\\"type\\\": \\\"environment_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"ZCfrBTNv\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Object response = service.deleteEnvironment(\\\"<ENVIRONMENT_ID>\\\");\\n        System.out.println(response);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"env-example\\\",\\n  \\\"type\\\": \\\"environment_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"DLjGt3tf\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresponse, err := client.DeleteEnvironment(ctx, \\\"<ENVIRONMENT_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(response)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"env-example\\\",\\n  \\\"type\\\": \\\"environment_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"QYTZ3GJy\"}],\"key\":\"mwRr5qPB\"}]}"} />);
```

---

<a id="doc-2856965"></a>

## Environments / 沙箱实例 / 沙箱快照 / 创建沙箱快照

> 来源：[https://docs.volcengine.com/docs/82379/2856965?lang=zh](https://docs.volcengine.com/docs/82379/2856965?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sandbox_snapshots`

创建独立快照。从沙箱实例创建时，保存实例磁盘和平台 uploads/outputs 内容；传入环境配置 ID 时，平台按该环境配置构建快照。快照是独立资源，不依赖业务 Session，可通过 [从快照恢复实例](https://ark.volcengine.com/region:cn-beijing/docs/restore-sandbox-snapshot-api) 创建新实例。

> **说明**

* > `sandbox_instance_id` 和 `environment_id` 二选一，必须且只能提供一个。

* > 外部 TOS 内容不复制，只冻结挂载声明，恢复时重新授权。

* > 业务进程和网络连接不属于恢复保证。

* > 即使模板没有安装包也会创建真实快照。

* > `Idempotency-Key` 保证幂等；相同幂等键和参数重试不会重复创建快照。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Header 参数

> 在 HTTP 请求头中传入。

**Idempotency\-Key** `string` `必选`  |  幂等键

幂等键，保证重复请求不会创建多个快照。键长度 1～128 个字符，仅允许 ASCII 可打印字符。

### Body 参数

**name** `string` `必选`  |  快照名称

快照名称，创建时指定，用于识别快照。长度 1～64 个字符。

**environment_id** `string`  |  环境配置来源

环境配置来源的自定义环境 ID（如 `env-` 开头）或预置环境 ID（如 `env_preset_` 开头）。与 `sandbox_instance_id` 二选一。

**sandbox_instance_id** `string`  |  沙箱实例 ID

现有沙箱实例 ID，如 `sbi-` 开头。与 `environment_id` 二选一。

## 响应参数

**config_snapshot** `object`  |  配置快照

快照冻结的配置快照。

**type** `string`  |  环境类型

`config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**prefix** `string`  |  前缀

`config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。未以 `/` 结尾时服务端自动补齐。

**region** `string`  |  区域

`config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**type** `string`  |  挂载类型

`config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

快照创建时间，采用 RFC 3339 格式的 UTC 时间。

**expires_at** `string`  |  到期时间

快照到期时间，采用 RFC 3339 格式的 UTC 时间。默认从创建起保留 180 天。

**id** `string`  |  快照 ID

快照 ID，格式为 `sbs-` 开头的字符串。可从创建快照或快照列表的响应中获取。

**name** `string`  |  快照名称

快照名称，创建时指定，用于识别快照。

**status** `string`  |  快照状态

快照状态。`creating` 表示创建中，`ready` 表示就绪，`failed` 表示失败，`deleting` 表示删除中，`expired` 表示已过期，`deleted` 表示已删除。

**type** `string`  |  资源类型

资源类型，固定为 `sandbox_snapshot`。

**updated_at** `string`  |  更新时间

快照最近更新时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境配置来源

环境配置来源的自定义环境 ID（如 `env-` 开头）或预置环境 ID（如 `env_preset_` 开头）。与 `sandbox_instance_id` 二选一。

**error** `object`  |  错误信息

快照创建失败的原因。快照创建失败时返回；失败快照进入 `deleting` 或 `expired` 状态时仍会返回。

**code** `string`  |  错误码

`error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`error.message`

错误详情描述。

**sandbox_instance_id** `string`  |  沙箱实例 ID

快照来源的沙箱实例 ID。与 `environment_id` 二选一。

---

<a id="doc-2856966"></a>

## Environments / 沙箱实例 / 沙箱快照 / 查询沙箱快照列表

> 来源：[https://docs.volcengine.com/docs/82379/2856966?lang=zh](https://docs.volcengine.com/docs/82379/2856966?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sandbox_snapshots`

列出当前账号和项目下的独立快照，支持按状态、环境配置或沙箱实例筛选，按创建时间倒序排列。

> **说明**

* > `environment_id` 和 `sandbox_instance_id` 可分别用于筛选环境配置来源或实例来源。

* > 分页使用服务端返回的 `next_page` 游标，后续页需保持相同筛选条件。

* > 无快照时返回空数组。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**environment_id** `string`  |  Environment ID

按环境配置来源筛选。

**limit** `integer` `默认值 20`  |  每页条数

每页条数。范围 1～100，省略时使用。

**取值范围**：`[1, 100]`

**page** `string`  |  分页游标

分页游标。首次查询时省略；后续查询将上一页响应中的 `next_page` 原样传入，不要解析或修改。`next_page` 为空字符串时表示没有更多结果。

**sandbox_instance_id** `string`  |  沙箱实例 ID

按快照来源的沙箱实例 ID 筛选，如 `sbi-` 开头。

**status** `string`  |  快照状态

按快照状态筛选：`creating`、`ready`、`failed`、`deleting`、`expired`、`deleted`。省略时列出所有可见状态。

## 响应参数

**data** `object[]`  |  快照列表

当前页的快照列表。无结果时为空数组。

**config_snapshot** `object`  |  配置快照

`data.config_snapshot`

快照冻结的配置快照。

**type** `string`  |  环境类型

`data.config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`data.config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`data.config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`data.config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`data.config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`data.config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`data.config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`data.config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**prefix** `string`  |  前缀

`data.config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。未以 `/` 结尾时服务端自动补齐。

**region** `string`  |  区域

`data.config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**type** `string`  |  挂载类型

`data.config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`data.config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`data.config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`data.config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`data.config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`data.config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`data.config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`data.config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`data.config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`data.config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`data.config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`data.config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`data.config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`data.config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`data.config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`data.config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`data.config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`data.config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`data.config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

`data.created_at`

快照创建时间，采用 RFC 3339 格式的 UTC 时间。

**expires_at** `string`  |  到期时间

`data.expires_at`

快照到期时间，采用 RFC 3339 格式的 UTC 时间。默认从创建起保留 180 天。

**id** `string`  |  快照 ID

`data.id`

快照 ID，格式为 `sbs-` 开头的字符串。可从创建快照或快照列表的响应中获取。

**name** `string`  |  快照名称

`data.name`

快照名称，创建时指定，用于识别快照。

**status** `string`  |  快照状态

`data.status`

快照状态。`creating` 表示创建中，`ready` 表示就绪，`failed` 表示失败，`deleting` 表示删除中，`expired` 表示已过期，`deleted` 表示已删除。

**type** `string`  |  资源类型

`data.type`

资源类型，固定为 `sandbox_snapshot`。

**updated_at** `string`  |  更新时间

`data.updated_at`

快照最近更新时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境配置来源

`data.environment_id`

环境配置来源的自定义环境 ID（如 `env-` 开头）或预置环境 ID（如 `env_preset_` 开头）。与 `sandbox_instance_id` 二选一。

**error** `object`  |  错误信息

`data.error`

快照创建失败的原因。快照创建失败时返回；失败快照进入 `deleting` 或 `expired` 状态时仍会返回。

**code** `string`  |  错误码

`data.error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`data.error.message`

错误详情描述。

**sandbox_instance_id** `string`  |  实例来源

`data.sandbox_instance_id`

快照来源的沙箱实例 ID。与 `environment_id` 二选一。

**next_page** `string`  |  下一页游标

下一页游标。空字符串表示没有更多结果。

---

<a id="doc-2856968"></a>

## Environments / 沙箱实例 / 沙箱快照 / 删除沙箱快照

> 来源：[https://docs.volcengine.com/docs/82379/2856968?lang=zh](https://docs.volcengine.com/docs/82379/2856968?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/sandbox_snapshots/{id}`

删除指定独立快照。删除是不可逆操作，快照删除后无法再用于恢复实例。

> **说明**

* > 删除快照不影响正在运行的沙箱实例。

* > 需要保留快照内容时，先确认不再需要恢复再删除。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**id** `string` `必选`  |  快照 ID

快照 ID，可从创建快照或快照列表的响应中获取。

## 响应参数

**config_snapshot** `object`  |  配置快照

快照冻结的配置快照。

**type** `string`  |  环境类型

`config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**prefix** `string`  |  前缀

`config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。未以 `/` 结尾时服务端自动补齐。

**region** `string`  |  区域

`config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**type** `string`  |  挂载类型

`config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

快照创建时间，采用 RFC 3339 格式的 UTC 时间。

**expires_at** `string`  |  到期时间

快照到期时间，采用 RFC 3339 格式的 UTC 时间。默认从创建起保留 180 天。

**id** `string`  |  快照 ID

快照 ID，格式为 `sbs-` 开头的字符串。可从创建快照或快照列表的响应中获取。

**name** `string`  |  快照名称

快照名称，创建时指定，用于识别快照。

**status** `string`  |  快照状态

快照状态。`creating` 表示创建中，`ready` 表示就绪，`failed` 表示失败，`deleting` 表示删除中，`expired` 表示已过期，`deleted` 表示已删除。

**type** `string`  |  资源类型

资源类型，固定为 `sandbox_snapshot`。

**updated_at** `string`  |  更新时间

快照最近更新时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境配置来源

环境配置来源的自定义环境 ID（如 `env-` 开头）或预置环境 ID（如 `env_preset_` 开头）。与 `sandbox_instance_id` 二选一。

**error** `object`  |  错误信息

快照创建失败的原因。快照创建失败时返回；失败快照进入 `deleting` 或 `expired` 状态时仍会返回。

**code** `string`  |  错误码

`error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`error.message`

错误详情描述。

**sandbox_instance_id** `string`  |  实例来源

快照来源的沙箱实例 ID。与 `environment_id` 二选一。

---

<a id="doc-2856967"></a>

## Environments / 沙箱实例 / 沙箱快照 / 查询沙箱快照详情

> 来源：[https://docs.volcengine.com/docs/82379/2856967?lang=zh](https://docs.volcengine.com/docs/82379/2856967?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sandbox_snapshots/{id}`

按快照 ID 查询单个独立快照的详细信息，包括状态、来源、配置快照和到期时间。快照 ID 可从创建快照或快照列表的响应中获取。

> **说明**

* > 快照默认从创建起保留 180 天，可通过响应中的 `expires_at` 确认到期时间。

* > 快照不依赖业务 Session，Session 归档或删除不会影响快照。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**id** `string` `必选`  |  快照 ID

快照 ID，可从创建快照或快照列表的响应中获取。

## 响应参数

**config_snapshot** `object`  |  配置快照

快照冻结的配置快照。

**type** `string`  |  环境类型

`config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**prefix** `string`  |  前缀

`config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。未以 `/` 结尾时服务端自动补齐。

**region** `string`  |  区域

`config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**type** `string`  |  挂载类型

`config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

快照创建时间，采用 RFC 3339 格式的 UTC 时间。

**expires_at** `string`  |  到期时间

快照到期时间，采用 RFC 3339 格式的 UTC 时间。默认从创建起保留 180 天。

**id** `string`  |  快照 ID

快照 ID，格式为 `sbs-` 开头的字符串。可从创建快照或快照列表的响应中获取。

**name** `string`  |  快照名称

快照名称，创建时指定，用于识别快照。

**status** `string`  |  快照状态

快照状态。`creating` 表示创建中，`ready` 表示就绪，`failed` 表示失败，`deleting` 表示删除中，`expired` 表示已过期，`deleted` 表示已删除。

**type** `string`  |  资源类型

资源类型，固定为 `sandbox_snapshot`。

**updated_at** `string`  |  更新时间

快照最近更新时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境配置来源

环境配置来源的自定义环境 ID（如 `env-` 开头）或预置环境 ID（如 `env_preset_` 开头）。与 `sandbox_instance_id` 二选一。

**error** `object`  |  错误信息

快照创建失败的原因。快照创建失败时返回；失败快照进入 `deleting` 或 `expired` 状态时仍会返回。

**code** `string`  |  错误码

`error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`error.message`

错误详情描述。

**sandbox_instance_id** `string`  |  实例来源

快照来源的沙箱实例 ID。与 `environment_id` 二选一。

---

<a id="doc-2856969"></a>

## Environments / 沙箱实例 / 沙箱快照 / 从沙箱快照恢复实例

> 来源：[https://docs.volcengine.com/docs/82379/2856969?lang=zh](https://docs.volcengine.com/docs/82379/2856969?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sandbox_snapshots/{id}/restore`

基于指定快照创建新的独立沙箱实例。恢复始终产生新实例，不修改快照来源的旧实例。

> **说明**

* > 新实例不继承旧实例的业务 Session、Vault 或已签发凭据。

* > 外部 TOS 内容不复制，恢复时按挂载声明重新授权。

* > 业务进程和网络连接不恢复。

* > `Idempotency-Key` 保证幂等；相同幂等键和参数重试不会创建多个实例。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**id** `string` `必选`  |  快照 ID

快照 ID，可从创建快照或快照列表的响应中获取。

### Header 参数

> 在 HTTP 请求头中传入。

**Idempotency\-Key** `string` `必选`  |  幂等键

幂等键，保证重复请求不会创建多个实例。键长度 1～128 个字符，仅允许 ASCII 可打印字符。

### Body 参数

**name** `string` `必选`  |  实例名称

新实例名称。长度 1～64 个字符。

**description** `string`  |  实例说明

新实例的说明信息。

**metadata** `object`  |  元数据

新实例的自定义键值对，值类型为字符串。

**ttl_seconds** `integer` `默认值 86400`  |  静默超时

新实例无活跃会话时连续空闲的秒数。范围 60～604800，省略时使用。

**取值范围**：`[60, 604800]`

## 响应参数

**config_snapshot** `object`  |  配置快照

创建时冻结的配置快照。后续模板变更不影响已有实例。

**type** `string`  |  环境类型

`config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**prefix** `string`  |  前缀

`config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。未以 `/` 结尾时服务端自动补齐。

**region** `string`  |  区域

`config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**type** `string`  |  挂载类型

`config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

实例创建时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境 ID

来源 Environment ID。从 Environment 创建时填写对应 ID；从模板创建时为空字符串。

**expires_at** `string`  |  过期时间

实例过期时间，采用 RFC 3339 格式的 UTC 时间。到期后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**id** `string`  |  实例 ID

实例 ID，格式为 `sbi-` 开头的字符串。

**max_expires_at** `string`  |  最长过期时间

实例最长可延期的时间，采用 RFC 3339 格式的 UTC 时间。

**name** `string`  |  实例名称

实例名称，创建时指定，在账号下唯一。

**runtime_status** `string`  |  运行状态

物理运行状态。可能的值：

* `initializing`：实例正在初始化，尚未就绪。

* `running`：实例正常运行中。

* `pausing`：正在执行暂停操作。

* `paused`：已暂停，不占用运行资源。

* `resuming`：正在执行恢复操作。

* `failed`：运行异常。

* `deleting`：正在执行删除操作。

* `deleted`：已删除。

**status** `string`  |  生命周期状态

实例生命周期状态。`restoring` 表示从快照恢复中，`creating` 表示创建中，`ready` 表示就绪，`error` 表示失败，`deleting` 表示删除中，`deleted` 表示已删除。

**ttl_seconds** `integer`  |  静默超时

无活跃会话后连续静默的秒数。达到该时长后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**type** `string`  |  对象类型

响应对象的类型标识，固定为 `sandbox_instance`。

**updated_at** `string`  |  更新时间

实例最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**description** `string`  |  实例描述

实例的用途说明。

**error** `object`  |  错误信息

实例异步创建、运行或回收的失败原因。仅在实例进入 `error` 状态时返回。

**code** `string`  |  错误码

`error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`error.message`

错误详情描述。

**expiration_policy** `string`  |  到期策略

业务 TTL 到期后的处理方式。`pause`（默认）暂停实例，`delete` 删除实例及共享文件。

**metadata** `object`  |  自定义元数据

自定义元数据，以字符串键值对形式返回。

**pause_reason** `string`  |  暂停原因

暂停原因。仅暂停中或已暂停时返回。可能的值：`manual`（手动暂停）、`ttl`（超时自动暂停）、`platform`（平台触发）。

**runtime** `string`  |  运行时类型

沙箱运行时类型。`loop` 为默认运行时；旧实例未记录运行时类型时，该字段可能不返回。

**template_id** `string`  |  模板 ID

来源模板 ID。从模板创建时返回对应 ID。

**template_version** `string`  |  模板版本

冻结的模板版本号。

---

<a id="doc-2856970"></a>

## Environments / 沙箱实例 / 沙箱指标 / 批量查询沙箱最新指标

> 来源：[https://docs.volcengine.com/docs/82379/2856970?lang=zh](https://docs.volcengine.com/docs/82379/2856970?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/metrics`

按实例 ID 批量查询独立沙箱实例的最新资源采样，返回每个实例的 CPU、内存和磁盘指标。

> **说明**

* > 一次最多查询 100 个实例，ID 不能重复。

* > 没有可用样本的实例不会返回指标数据。

* > 已暂停的实例可能没有最新采样。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**ids** `string[]` `必选`  |  实例 ID 列表

沙箱实例 ID 列表，如 `sbi-` 开头。数量 1～100，ID 不能重复。

每个实例 ID 单独传一个 `ids` 参数，例如 `?ids=sbi-xxxx&ids=sbi-yyyy`；不要用逗号把多个 ID 拼成一个参数。

## 响应参数

**data** `object`  |  指标结果

以实例 ID 为键的指标对象。每个值为一次资源采样；没有可用样本的实例不出现。

**cpu_count** `number`  |  CPU 核数

`data.cpu_count`

CPU 核数，单位为核心。

**cpu_used_pct** `number`  |  CPU 使用率

`data.cpu_used_pct`

CPU 使用率百分比。

**disk_total** `number`  |  总磁盘

`data.disk_total`

总磁盘空间，单位字节。

**disk_used** `number`  |  已用磁盘

`data.disk_used`

已用磁盘空间，单位字节。

**mem_cache** `number`  |  缓存内存

`data.mem_cache`

缓存内存，单位字节。

**mem_total** `number`  |  总内存

`data.mem_total`

总内存，单位字节。

**mem_used** `number`  |  已用内存

`data.mem_used`

已用内存，单位字节。

**timestamp** `string`  |  采样时间

`data.timestamp`

采样时间，采用 RFC 3339 格式的 UTC 时间。

**timestamp_unix** `number`  |  采样时间戳

`data.timestamp_unix`

采样时间，Unix 时间戳（秒）。

---

<a id="doc-2856971"></a>

## Environments / 沙箱实例 / 沙箱指标 / 查询沙箱实例的历史指标

> 来源：[https://docs.volcengine.com/docs/82379/2856971?lang=zh](https://docs.volcengine.com/docs/82379/2856971?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/{id}/metrics`

查询单个独立沙箱实例的资源采样时间序列，可按时间范围过滤。返回按采样时间排列的 CPU、内存和磁盘指标。

> **说明**

* > `start` 和 `end` 为 Unix 时间戳，单位为秒，与响应中的 `timestamp_unix` 一致。

* > 省略时间范围时返回服务端默认窗口内的采样。

* > 没有可用样本时返回空数组。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**id** `string` `必选`  |  实例 ID

沙箱实例 ID，如 `sbi-` 开头。

### Query 参数

> 在 URL Query String 中传入。

**end** `integer`  |  结束时间

结束时间，Unix 时间戳，单位为秒。

**最小值**：`0`

**start** `integer`  |  起始时间

起始时间，Unix 时间戳，单位为秒。

**最小值**：`0`

## 响应参数

**data** `object[]`  |  指标采样

指标采样数组，按采样时间排列。没有可用样本时为空数组。

**cpu_count** `number`  |  CPU 核数

`data.cpu_count`

CPU 核数，单位为核心。

**cpu_used_pct** `number`  |  CPU 使用率

`data.cpu_used_pct`

CPU 使用率百分比。

**disk_total** `number`  |  总磁盘

`data.disk_total`

总磁盘空间，单位字节。

**disk_used** `number`  |  已用磁盘

`data.disk_used`

已用磁盘空间，单位字节。

**mem_cache** `number`  |  缓存内存

`data.mem_cache`

缓存内存，单位字节。

**mem_total** `number`  |  总内存

`data.mem_total`

总内存，单位字节。

**mem_used** `number`  |  已用内存

`data.mem_used`

已用内存，单位字节。

**timestamp** `string`  |  采样时间

`data.timestamp`

采样时间，采用 RFC 3339 格式的 UTC 时间。

**timestamp_unix** `number`  |  采样时间戳

`data.timestamp_unix`

采样时间，Unix 时间戳（秒）。

---

<a id="doc-2856956"></a>

## Environments / 沙箱实例 / 创建独立沙箱实例

> 来源：[https://docs.volcengine.com/docs/82379/2856956?lang=zh](https://docs.volcengine.com/docs/82379/2856956?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sandbox_instances`

从 Environment 创建独立的沙箱实例。每个实例拥有独立的运行环境、文件系统和生命周期，不依赖于业务 Session。创建成功后返回实例 ID（`sbi-` 开头），可用于将 Session 绑定到该沙箱实例。

独立沙箱实例的生命周期由 `ttl_seconds` 和 `expiration_policy` 控制：无活跃会话后连续静默达到指定时长时，`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。业务可通过 [更新会话绑定](https://ark.volcengine.com/region:cn-beijing/docs/update-session-api) 将已有会话切换到独立沙箱实例。

> **说明**

* > 创建实例时需提供 `environment_id` 或 `template_id`，两者互斥，必须且只能提供一个。

* > 新增接入建议使用 `environment_id`。预置环境的 ID 可从控制台环境页面的环境配置 \> 预置环境页签查看。

* > 通过 `config_overrides` 可在创建时覆盖来源 Environment 的环境变量、网络策略、运行规格和挂载配置。

* > 创建请求的 `Idempotency-Key` 保证幂等。重复使用同一个幂等键会返回首次创建的实例，不会重复创建。使用同一个幂等键但传入不同的请求参数时，服务端返回 409 `Conflict`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Header 参数

> 在 HTTP 请求头中传入。

**Idempotency\-Key** `string` `必选`  |  幂等键

幂等键，保证重复请求不会创建多个实例。键长度 1～128 个字符，仅允许 ASCII 可打印字符（空格到 `~`）。

### Body 参数

**name** `string` `必选`  |  实例名称

实例名称，用于在当前项目中识别和管理该沙箱实例。

**config_overrides** `object`  |  配置覆盖

创建时的可选覆盖配置。可在创建时调整环境变量、网络策略、运行规格和客户挂载，不修改来源模板。

**env** `object`  |  环境变量覆盖

`config_overrides.env`

覆盖的环境变量。省略继承模板，`{}` 清空所有环境变量。

**mounts** `object[]`  |  挂载覆盖

`config_overrides.mounts`

客户挂载配置，最多 5 条。提供时整体替换模板挂载。

**access** `string` `必选`  |  访问权限

`config_overrides.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string` `必选`  |  Bucket

`config_overrides.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string` `必选`  |  挂载 ID

`config_overrides.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string` `必选`  |  挂载路径

`config_overrides.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**region** `string` `必选`  |  区域

`config_overrides.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**prefix** `string`  |  前缀

`config_overrides.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。省略时挂载 Bucket 根目录。未以 `/` 结尾时服务端自动补齐。

**type** `string`  |  挂载类型

`config_overrides.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略覆盖

`config_overrides.networking`

覆盖的出网策略，提供时整体替换模板配置。

**type** `string` `必选`  |  出网策略类型

`config_overrides.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config_overrides.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`config_overrides.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**spec** `string`  |  规格覆盖

`config_overrides.spec`

运行规格覆盖。可选 `1x`、`2x`、`4x`、`8x`。

**description** `string`  |  实例描述

实例用途说明。

**environment_id** `string`  |  环境 ID

来源 Environment ID。可以是自定义环境（`env-` 开头），也可以是预置环境（如 `env_preset_` 开头）。与 `template_id` 互斥，必须且只能提供一个。

**expiration_policy** `string` `默认值 pause`  |  到期策略

业务 TTL 到期后的处理方式。`pause`（默认）暂停实例，`delete` 删除实例及共享文件。通过 `template_id` 创建的共享沙箱实例只支持 `pause`。

**metadata** `object`  |  自定义元数据

自定义元数据，以字符串键值对形式传入，便于关联和管理资源。

**runtime** `string`  |  运行时类型

沙箱运行时类型。省略时使用默认运行时 `loop`。

**template_id** `string`  |  模板 ID

模板 ID，如 `env_preset_` 开头。可从控制台查看。与 `environment_id` 互斥，必须且只能提供一个。

**template_version** `string`  |  模板版本

模板版本号，仅随 `template_id` 使用。省略时冻结当前最新版本。

**ttl_seconds** `integer`  |  静默超时

无活跃会话后连续静默的秒数。达到该时长后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。省略默认 86400（24 小时），范围 60～604800（1 分钟～7 天）。

**取值范围**：`[60, 604800]`

## 响应参数

**config_snapshot** `object`  |  配置快照

创建时冻结的配置快照。后续来源 Environment 变更不影响已有实例。

**type** `string`  |  环境类型

`config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**region** `string`  |  区域

`config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**prefix** `string`  |  前缀

`config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。省略时挂载 Bucket 根目录。未以 `/` 结尾时服务端自动补齐。

**type** `string`  |  挂载类型

`config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

实例创建时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境 ID

来源 Environment ID。使用 `environment_id` 创建时为该 ID；使用 `template_id` 创建时可能为空字符串。

**expires_at** `string`  |  过期时间

实例过期时间，采用 RFC 3339 格式的 UTC 时间。到期后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**id** `string`  |  实例 ID

实例 ID，格式为 `sbi-` 开头的字符串。

**max_expires_at** `string`  |  最长过期时间

实例最长可延期的时间，采用 RFC 3339 格式的 UTC 时间。

**name** `string`  |  实例名称

实例名称，创建时指定，在账号下唯一。

**runtime_status** `string`  |  运行状态

物理运行状态。可能的值：

* `initializing`：实例正在初始化，尚未就绪。

* `running`：实例正常运行中。

* `pausing`：正在执行暂停操作。

* `paused`：已暂停，不占用运行资源。

* `resuming`：正在执行恢复操作。

* `failed`：运行异常。

* `deleting`：正在执行删除操作。

* `deleted`：已删除。

**status** `string`  |  生命周期状态

实例生命周期状态。`restoring` 表示从快照恢复中，`creating` 表示创建中，`ready` 表示就绪，`error` 表示失败，`deleting` 表示删除中，`deleted` 表示已删除。

**ttl_seconds** `integer`  |  静默超时

无活跃会话后连续静默的秒数。达到该时长后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**type** `string`  |  对象类型

响应对象的类型标识，固定为 `sandbox_instance`，用于区分 Ark API 中不同资源类型的响应体。

**updated_at** `string`  |  更新时间

实例最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**description** `string`  |  实例描述

实例的用途说明。

**error** `object`  |  错误信息

实例异步创建、运行或回收的失败原因。仅在实例进入 `error` 状态时返回。

**code** `string`  |  错误码

`error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`error.message`

错误详情描述。

**expiration_policy** `string` `默认值 pause`  |  到期策略

业务 TTL 到期后的处理方式。`pause`（默认）暂停实例，`delete` 删除实例及共享文件。

**metadata** `object`  |  自定义元数据

自定义元数据，以字符串键值对形式返回。

**pause_reason** `string`  |  暂停原因

暂停原因。仅暂停中或已暂停时返回。可能的值：`manual`（手动暂停）、`ttl`（超时自动暂停）、`platform`（平台触发）。

**runtime** `string`  |  运行时类型

沙箱运行时类型。`loop` 为默认运行时；旧实例未记录运行时类型时，该字段可能不返回。

**template_id** `string`  |  模板 ID

来源模板 ID。使用 `template_id` 创建时返回对应 ID；使用 `environment_id` 引用预置环境创建实例时，可能返回内部冻结的来源模板 ID。

**template_version** `string`  |  模板版本

冻结的模板版本号。使用 `environment_id` 引用预置环境创建实例时，返回内部冻结的版本。

---

<a id="doc-2856959"></a>

## Environments / 沙箱实例 / 更新沙箱实例

> 来源：[https://docs.volcengine.com/docs/82379/2856959?lang=zh](https://docs.volcengine.com/docs/82379/2856959?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/{id}`

更新指定独立沙箱实例的可变字段。省略的字段保留原值。

> **说明**

* > `ttl_seconds` 与 `expires_at` 互斥，只能提供其一。

* > 调整到期策略或 TTL 不会唤醒已暂停的实例。

* > 更新网络策略不会重建运行进程；暂停实例保存策略且不唤醒。

* > 已开始删除的实例不可修改。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**id** `string` `必选`  |  沙箱实例 ID

沙箱实例 ID，如 `sbi-` 开头。

### Body 参数

**description** `string`  |  实例描述

实例用途说明。

**expiration_policy** `string`  |  到期策略

更新业务到期策略；省略保留当前值，不重置空闲计时、不唤醒暂停实例。已开始删除的实例不可修改。可选值：`pause`、`delete`。

**expires_at** `string`  |  过期时间

实例过期时间，RFC 3339 格式的 UTC 时间。与 `ttl_seconds` 互斥，只能提供其一。

**metadata** `object`  |  自定义元数据

自定义元数据，以字符串键值对形式返回。

**name** `string`  |  实例名称

新的实例名称。

**networking** `object`  |  网络策略

更新实例网络策略，不重建运行进程；暂停实例保存策略且不唤醒。

**type** `string` `必选`  |  出网策略类型

`networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**ttl_seconds** `integer`  |  静默超时

无活跃会话后连续静默的秒数。达到该时长后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。与 `expires_at` 互斥，只能提供其一。范围 60～604800，省略时保留当前值；达到该时长后按 `expiration_policy` 处理。范围 60～604800，省略时保留当前值；达到该时长后按 `expiration_policy` 处理。

**取值范围**：`[60, 604800]`

## 响应参数

**config_snapshot** `object`  |  配置快照

创建时冻结的配置快照。后续模板变更不影响已有实例。

**type** `string`  |  环境类型

`config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**prefix** `string`  |  前缀

`config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。未以 `/` 结尾时服务端自动补齐。

**region** `string`  |  区域

`config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**type** `string`  |  挂载类型

`config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

实例创建时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境 ID

来源 Environment ID。从 Environment 创建时填写对应 ID；从模板创建时为空字符串。

**expires_at** `string`  |  过期时间

实例过期时间，采用 RFC 3339 格式的 UTC 时间。到期后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**id** `string`  |  实例 ID

实例 ID，格式为 `sbi-` 开头的字符串。

**max_expires_at** `string`  |  最长过期时间

实例最长可延期的时间，采用 RFC 3339 格式的 UTC 时间。

**name** `string`  |  实例名称

实例名称，创建时指定，在账号下唯一。

**runtime_status** `string`  |  运行状态

物理运行状态。可能的值：

* `initializing`：实例正在初始化，尚未就绪。

* `running`：实例正常运行中。

* `pausing`：正在执行暂停操作。

* `paused`：已暂停，不占用运行资源。

* `resuming`：正在执行恢复操作。

* `failed`：运行异常。

* `deleting`：正在执行删除操作。

* `deleted`：已删除。

**status** `string`  |  生命周期状态

实例生命周期状态。`restoring` 表示从快照恢复中，`creating` 表示创建中，`ready` 表示就绪，`error` 表示失败，`deleting` 表示删除中，`deleted` 表示已删除。

**ttl_seconds** `integer`  |  静默超时

无活跃会话后连续静默的秒数。达到该时长后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**type** `string`  |  对象类型

响应对象的类型标识，固定为 `sandbox_instance`。

**updated_at** `string`  |  更新时间

实例最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**description** `string`  |  实例描述

实例的用途说明。

**error** `object`  |  错误信息

实例异步创建、运行或回收的失败原因。仅在实例进入 `error` 状态时返回。

**code** `string`  |  错误码

`error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`error.message`

错误详情描述。

**expiration_policy** `string`  |  到期策略

业务 TTL 到期后的处理方式。`pause`（默认）暂停实例，`delete` 删除实例及共享文件。

**metadata** `object`  |  自定义元数据

自定义元数据，以字符串键值对形式返回。

**pause_reason** `string`  |  暂停原因

暂停原因。仅暂停中或已暂停时返回。可能的值：`manual`（手动暂停）、`ttl`（超时自动暂停）、`platform`（平台触发）。

**runtime** `string`  |  运行时类型

沙箱运行时类型。`loop` 为默认运行时；旧实例未记录运行时类型时，该字段可能不返回。

**template_id** `string`  |  模板 ID

来源模板 ID。从模板创建时返回对应 ID。

**template_version** `string`  |  模板版本

冻结的模板版本号。

---

<a id="doc-2856957"></a>

## Environments / 沙箱实例 / 查询沙箱实例列表

> 来源：[https://docs.volcengine.com/docs/82379/2856957?lang=zh](https://docs.volcengine.com/docs/82379/2856957?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sandbox_instances`

列出当前账号、项目内的独立沙箱实例。支持按状态过滤和分页查询。查询操作不会影响实例运行状态，已暂停的实例仍出现在列表中。

> **说明**

* > `status` 为空时返回全部状态的实例。

* > 查询不会恢复已暂停的实例，仅返回当前快照。

* > 分页使用服务端返回的 `next_page` 游标，与当前账号、项目及过滤条件绑定。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**instance_name** `string`  |  实例名称

按实例名称子串筛选；省略或空值不筛选，与 `sandbox_id` 同时传入时取交集。

**limit** `integer` `默认值 20`  |  每页条数

每页条数。范围 1～100，省略使用。

**取值范围**：`[1, 100]`

**page** `string`  |  分页游标

分页游标。首次查询时省略；后续查询将上一页响应中的 `next_page` 原样传入，不要解析或修改。`next_page` 为空字符串时表示没有更多结果。

**sandbox_id** `string`  |  实例 ID

按实例 ID 子串筛选。例如传 `sbi-abc` 可匹配 `sbi-abc123def456`。可与 `instance_name` 同时使用。

**status** `string`  |  生命周期状态

按生命周期状态过滤。支持的值：`restoring`、`creating`、`ready`、`error`、`deleting`、`deleted`。空值表示返回全部。

## 响应参数

**data** `object[]`  |  实例列表

当前页的沙箱实例列表。无结果时为空数组。每个元素为独立沙箱实例的完整信息。

**config_snapshot** `object`  |  配置快照

`data.config_snapshot`

创建时冻结的配置快照。后续模板变更不影响已有实例。

**type** `string`  |  环境类型

`data.config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`data.config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`data.config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`data.config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`data.config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`data.config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`data.config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`data.config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**prefix** `string`  |  前缀

`data.config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。未以 `/` 结尾时服务端自动补齐。

**region** `string`  |  区域

`data.config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**type** `string`  |  挂载类型

`data.config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`data.config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`data.config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`data.config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`data.config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`data.config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`data.config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`data.config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`data.config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`data.config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`data.config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`data.config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`data.config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`data.config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`data.config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`data.config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`data.config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`data.config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`data.config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

`data.created_at`

实例创建时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境 ID

`data.environment_id`

来源 Environment ID。从 Environment 创建时填写对应 ID；从模板创建时为空字符串。

**expires_at** `string`  |  过期时间

`data.expires_at`

实例过期时间，采用 RFC 3339 格式的 UTC 时间。到期后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**id** `string`  |  实例 ID

`data.id`

实例 ID，格式为 `sbi-` 开头的字符串。

**max_expires_at** `string`  |  最长过期时间

`data.max_expires_at`

实例最长可延期的时间，采用 RFC 3339 格式的 UTC 时间。

**name** `string`  |  实例名称

`data.name`

实例名称，创建时指定，在账号下唯一。

**runtime_status** `string`  |  运行状态

`data.runtime_status`

物理运行状态。可能的值：

* `initializing`：实例正在初始化，尚未就绪。

* `running`：实例正常运行中。

* `pausing`：正在执行暂停操作。

* `paused`：已暂停，不占用运行资源。

* `resuming`：正在执行恢复操作。

* `failed`：运行异常。

* `deleting`：正在执行删除操作。

* `deleted`：已删除。

**status** `string`  |  生命周期状态

`data.status`

实例生命周期状态。`restoring` 表示从快照恢复中，`creating` 表示创建中，`ready` 表示就绪，`error` 表示失败，`deleting` 表示删除中，`deleted` 表示已删除。

**ttl_seconds** `integer`  |  静默超时

`data.ttl_seconds`

无活跃会话后连续静默的秒数。达到该时长后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**type** `string`  |  对象类型

`data.type`

响应对象的类型标识，固定为 `sandbox_instance`。

**updated_at** `string`  |  更新时间

`data.updated_at`

实例最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**description** `string`  |  实例描述

`data.description`

实例的用途说明。

**error** `object`  |  错误信息

`data.error`

实例异步创建、运行或回收的失败原因。仅在实例进入 `error` 状态时返回。

**code** `string`  |  错误码

`data.error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`data.error.message`

错误详情描述。

**expiration_policy** `string`  |  到期策略

`data.expiration_policy`

业务 TTL 到期后的处理方式。`pause`（默认）暂停实例，`delete` 删除实例及共享文件。

**metadata** `object`  |  自定义元数据

`data.metadata`

自定义元数据，以字符串键值对形式返回。

**pause_reason** `string`  |  暂停原因

`data.pause_reason`

暂停原因。仅暂停中或已暂停时返回。可能的值：`manual`（手动暂停）、`ttl`（超时自动暂停）、`platform`（平台触发）。

**runtime** `string`  |  运行时类型

`data.runtime`

沙箱运行时类型。`loop` 为默认运行时；旧实例未记录运行时类型时，该字段可能不返回。

**template_id** `string`  |  模板 ID

`data.template_id`

来源模板 ID。从模板创建时返回对应 ID。

**template_version** `string`  |  模板版本

`data.template_version`

冻结的模板版本号。

**next_page** `string`  |  下一页游标

下一页游标。空字符串表示没有更多结果。

---

<a id="doc-2856958"></a>

## Environments / 沙箱实例 / 查询沙箱实例详情

> 来源：[https://docs.volcengine.com/docs/82379/2856958?lang=zh](https://docs.volcengine.com/docs/82379/2856958?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/{id}`

按创建或列表返回的实例 ID 查询当前状态和配置。返回实例的完整信息，包括当前生命周期状态、运行状态、到期时间和冻结配置快照。

> **说明**

* > 实例状态包括 `restoring`、`creating`、`ready`、`error`、`deleting`、`deleted`。

* > `runtime_status` 表示物理运行态（`initializing` / `running` / `paused` 等），可能与 `status` 不一致。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**id** `string` `必选`  |  沙箱实例 ID

沙箱实例 ID，如 `sbi-` 开头。可从创建实例或实例列表的响应中获取。

## 响应参数

**config_snapshot** `object`  |  配置快照

创建时冻结的配置快照。后续模板变更不影响已有实例。

**type** `string`  |  环境类型

`config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**prefix** `string`  |  前缀

`config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。未以 `/` 结尾时服务端自动补齐。

**region** `string`  |  区域

`config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**type** `string`  |  挂载类型

`config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

实例创建时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境 ID

来源 Environment ID。从 Environment 创建时填写对应 ID；从模板创建时为空字符串。

**expires_at** `string`  |  过期时间

实例过期时间，采用 RFC 3339 格式的 UTC 时间。到期后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**id** `string`  |  实例 ID

实例 ID，格式为 `sbi-` 开头的字符串。

**max_expires_at** `string`  |  最长过期时间

实例最长可延期的时间，采用 RFC 3339 格式的 UTC 时间。

**name** `string`  |  实例名称

实例名称，创建时指定，在账号下唯一。

**runtime_status** `string`  |  运行状态

物理运行状态。可能的值：

* `initializing`：实例正在初始化，尚未就绪。

* `running`：实例正常运行中。

* `pausing`：正在执行暂停操作。

* `paused`：已暂停，不占用运行资源。

* `resuming`：正在执行恢复操作。

* `failed`：运行异常。

* `deleting`：正在执行删除操作。

* `deleted`：已删除。

**status** `string`  |  生命周期状态

实例生命周期状态。`restoring` 表示从快照恢复中，`creating` 表示创建中，`ready` 表示就绪，`error` 表示失败，`deleting` 表示删除中，`deleted` 表示已删除。

**ttl_seconds** `integer`  |  静默超时

无活跃会话后连续静默的秒数。达到该时长后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**type** `string`  |  对象类型

响应对象的类型标识，固定为 `sandbox_instance`。

**updated_at** `string`  |  更新时间

实例最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**description** `string`  |  实例描述

实例的用途说明。

**error** `object`  |  错误信息

实例异步创建、运行或回收的失败原因。仅在实例进入 `error` 状态时返回。

**code** `string`  |  错误码

`error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`error.message`

错误详情描述。

**expiration_policy** `string`  |  到期策略

业务 TTL 到期后的处理方式。`pause`（默认）暂停实例，`delete` 删除实例及共享文件。

**metadata** `object`  |  自定义元数据

自定义元数据，以字符串键值对形式返回。

**pause_reason** `string`  |  暂停原因

暂停原因。仅暂停中或已暂停时返回。可能的值：`manual`（手动暂停）、`ttl`（超时自动暂停）、`platform`（平台触发）。

**runtime** `string`  |  运行时类型

沙箱运行时类型。`loop` 为默认运行时；旧实例未记录运行时类型时，该字段可能不返回。

**template_id** `string`  |  模板 ID

来源模板 ID。从模板创建时返回对应 ID。

**template_version** `string`  |  模板版本

冻结的模板版本号。

---

<a id="doc-2856960"></a>

## Environments / 沙箱实例 / 删除沙箱实例

> 来源：[https://docs.volcengine.com/docs/82379/2856960?lang=zh](https://docs.volcengine.com/docs/82379/2856960?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/{id}`

请求回收指定实例及其托管文件。仍在释放时返回 202 和实例对象，可查询回收进度；已释放时返回 204，无响应体。删除是不可逆操作，请确认实例不再需要。

> **说明**

* > 可选 `force` 参数强制执行删除。

* > 删除成功后实例状态变为 `deleted`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**id** `string` `必选`  |  沙箱实例 ID

沙箱实例 ID，如 `sbi-` 开头。

### Query 参数

> 在 URL Query String 中传入。

**force** `boolean` `默认值 false`  |  强制删除

是否强制删除。为 `true` 时跳过安全确认，直接回收实例及托管文件。

## 响应参数

**config_snapshot** `object`  |  配置快照

创建时冻结的配置快照。后续模板变更不影响已有实例。

**type** `string`  |  环境类型

`config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**prefix** `string`  |  前缀

`config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。未以 `/` 结尾时服务端自动补齐。

**region** `string`  |  区域

`config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**type** `string`  |  挂载类型

`config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

实例创建时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境 ID

来源 Environment ID。从 Environment 创建时填写对应 ID；从模板创建时为空字符串。

**expires_at** `string`  |  过期时间

实例过期时间，采用 RFC 3339 格式的 UTC 时间。到期后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**id** `string`  |  实例 ID

实例 ID，格式为 `sbi-` 开头的字符串。

**max_expires_at** `string`  |  最长过期时间

实例最长可延期的时间，采用 RFC 3339 格式的 UTC 时间。

**name** `string`  |  实例名称

实例名称，创建时指定，在账号下唯一。

**runtime_status** `string`  |  运行状态

物理运行状态。可能的值：

* `initializing`：实例正在初始化，尚未就绪。

* `running`：实例正常运行中。

* `pausing`：正在执行暂停操作。

* `paused`：已暂停，不占用运行资源。

* `resuming`：正在执行恢复操作。

* `failed`：运行异常。

* `deleting`：正在执行删除操作。

* `deleted`：已删除。

**status** `string`  |  生命周期状态

实例生命周期状态。`restoring` 表示从快照恢复中，`creating` 表示创建中，`ready` 表示就绪，`error` 表示失败，`deleting` 表示删除中，`deleted` 表示已删除。

**ttl_seconds** `integer`  |  静默超时

无活跃会话后连续静默的秒数。达到该时长后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**type** `string`  |  对象类型

响应对象的类型标识，固定为 `sandbox_instance`。

**updated_at** `string`  |  更新时间

实例最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**description** `string`  |  实例描述

实例的用途说明。

**error** `object`  |  错误信息

实例异步创建、运行或回收的失败原因。仅在实例进入 `error` 状态时返回。

**code** `string`  |  错误码

`error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`error.message`

错误详情描述。

**expiration_policy** `string`  |  到期策略

业务 TTL 到期后的处理方式。`pause`（默认）暂停实例，`delete` 删除实例及共享文件。

**metadata** `object`  |  自定义元数据

自定义元数据，以字符串键值对形式返回。

**pause_reason** `string`  |  暂停原因

暂停原因。仅暂停中或已暂停时返回。可能的值：`manual`（手动暂停）、`ttl`（超时自动暂停）、`platform`（平台触发）。

**runtime** `string`  |  运行时类型

沙箱运行时类型。`loop` 为默认运行时；旧实例未记录运行时类型时，该字段可能不返回。

**template_id** `string`  |  模板 ID

来源模板 ID。从模板创建时返回对应 ID。

**template_version** `string`  |  模板版本

冻结的模板版本号。

---

<a id="doc-2856961"></a>

## Environments / 沙箱实例 / 暂停沙箱实例

> 来源：[https://docs.volcengine.com/docs/82379/2856961?lang=zh](https://docs.volcengine.com/docs/82379/2856961?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/{id}/pause`

暂停指定独立沙箱实例。暂停后只保留磁盘文件，不保留内存和进程——已启动的程序和网络连接在恢复后不会自动续接。暂停中返回 202，已暂停返回 200。

暂停指定独立沙箱实例。暂停中返回 202，已暂停返回 200。使用同一幂等键重试后可查询运行状态。

> **说明**

* > `Idempotency-Key` 保证幂等；相同幂等键重试不会重复暂停。

* > 可选 `force` 请求体参数强制执行暂停。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**id** `string` `必选`  |  沙箱实例 ID

沙箱实例 ID，如 `sbi-` 开头。

### Header 参数

> 在 HTTP 请求头中传入。

**Idempotency\-Key** `string` `必选`  |  幂等键

幂等键，保证重复请求不会执行多次。键长度 1～128 个字符，仅允许 ASCII 可打印字符。

### Body 参数

**force** `boolean` `默认值 false`  |  强制暂停

是否强制暂停。`true` 时忽略未完成的进程直接暂停；省略或 `false` 时，如果实例有运行或排队中的任务，返回 409 Conflict。默认 `false`。

## 响应参数

**config_snapshot** `object`  |  配置快照

创建时冻结的配置快照。后续模板变更不影响已有实例。

**type** `string`  |  环境类型

`config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**prefix** `string`  |  前缀

`config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。未以 `/` 结尾时服务端自动补齐。

**region** `string`  |  区域

`config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**type** `string`  |  挂载类型

`config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

实例创建时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境 ID

来源 Environment ID。从 Environment 创建时填写对应 ID；从模板创建时为空字符串。

**expires_at** `string`  |  过期时间

实例过期时间，采用 RFC 3339 格式的 UTC 时间。到期后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**id** `string`  |  实例 ID

实例 ID，格式为 `sbi-` 开头的字符串。

**max_expires_at** `string`  |  最长过期时间

实例最长可延期的时间，采用 RFC 3339 格式的 UTC 时间。

**name** `string`  |  实例名称

实例名称，创建时指定，在账号下唯一。

**runtime_status** `string`  |  运行状态

物理运行状态。可能的值：

* `initializing`：实例正在初始化，尚未就绪。

* `running`：实例正常运行中。

* `pausing`：正在执行暂停操作。

* `paused`：已暂停，不占用运行资源。

* `resuming`：正在执行恢复操作。

* `failed`：运行异常。

* `deleting`：正在执行删除操作。

* `deleted`：已删除。

**status** `string`  |  生命周期状态

实例生命周期状态。`restoring` 表示从快照恢复中，`creating` 表示创建中，`ready` 表示就绪，`error` 表示失败，`deleting` 表示删除中，`deleted` 表示已删除。

**ttl_seconds** `integer`  |  静默超时

无活跃会话后连续静默的秒数。达到该时长后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**type** `string`  |  对象类型

响应对象的类型标识，固定为 `sandbox_instance`。

**updated_at** `string`  |  更新时间

实例最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**description** `string`  |  实例描述

实例的用途说明。

**error** `object`  |  错误信息

实例异步创建、运行或回收的失败原因。仅在实例进入 `error` 状态时返回。

**code** `string`  |  错误码

`error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`error.message`

错误详情描述。

**expiration_policy** `string`  |  到期策略

业务 TTL 到期后的处理方式。`pause`（默认）暂停实例，`delete` 删除实例及共享文件。

**metadata** `object`  |  自定义元数据

自定义元数据，以字符串键值对形式返回。

**pause_reason** `string`  |  暂停原因

暂停原因。仅暂停中或已暂停时返回。可能的值：`manual`（手动暂停）、`ttl`（超时自动暂停）、`platform`（平台触发）。

**runtime** `string`  |  运行时类型

沙箱运行时类型。`loop` 为默认运行时；旧实例未记录运行时类型时，该字段可能不返回。

**template_id** `string`  |  模板 ID

来源模板 ID。从模板创建时返回对应 ID。

**template_version** `string`  |  模板版本

冻结的模板版本号。

---

<a id="doc-2856962"></a>

## Environments / 沙箱实例 / 恢复沙箱实例

> 来源：[https://docs.volcengine.com/docs/82379/2856962?lang=zh](https://docs.volcengine.com/docs/82379/2856962?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/{id}/resume`

恢复已暂停的独立沙箱实例。恢复后重新启动运行服务，磁盘文件保留，但不恢复原进程和内存——原命令不续跑，旧连接需重建。恢复中返回 202，已运行返回 200。

恢复已暂停的独立沙箱实例。恢复中返回 202，已运行返回 200。查询运行状态为 `running` 后再使用实例。

> **说明**

* > `Idempotency-Key` 保证幂等；相同幂等键重试不会重复恢复。

* > 可选 `ttl_seconds` 参数更改恢复后的空闲期限。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**id** `string` `必选`  |  沙箱实例 ID

沙箱实例 ID，如 `sbi-` 开头。

### Header 参数

> 在 HTTP 请求头中传入。

**Idempotency\-Key** `string` `必选`  |  幂等键

幂等键，保证重复请求不会执行多次。键长度 1～128 个字符，仅允许 ASCII 可打印字符。

### Body 参数

**ttl_seconds** `integer`  |  空闲期限

恢复后的空闲期限（秒），范围 60～604800（1 分钟～7 天）。省略时沿用暂停前的期限。

**取值范围**：`[60, 604800]`

## 响应参数

**config_snapshot** `object`  |  配置快照

创建时冻结的配置快照。后续模板变更不影响已有实例。

**type** `string`  |  环境类型

`config_snapshot.type`

运行环境类型。沙箱实例固定为 `cloud`。

**build_script** `string`  |  构建脚本

`config_snapshot.build_script`

在依赖包安装后执行的构建脚本。空字符串表示清空。

**env** `object`  |  环境变量

`config_snapshot.env`

容器启动时注入的环境变量，键值对形式。key 不得为空、不含 `=` 或 NUL 字符。

**mounts** `object[]`  |  挂载配置

`config_snapshot.mounts`

独立实例当前生效的挂载规格。空列表表示未挂载客户 TOS。

**access** `string`  |  访问权限

`config_snapshot.mounts.access`

挂载访问权限。`read_only` 表示容器内只读，`read_write` 表示容器内可读写。

**bucket** `string`  |  Bucket

`config_snapshot.mounts.bucket`

TOS Bucket 名称，长度 3～63 个字符，仅支持小写字母、数字和连字符，首尾必须是字母或数字，且需与实例接入地域一致。

**mount_id** `string`  |  挂载 ID

`config_snapshot.mounts.mount_id`

挂载 ID，用于标识实例内的挂载配置，多个挂载时通过它区分。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。

**mount_path** `string`  |  挂载路径

`config_snapshot.mounts.mount_path`

容器内的挂载路径，必须是规范化的绝对目录，例如 `/mnt/data`。不能包含 `..`、`//` 或控制字符。

**prefix** `string`  |  前缀

`config_snapshot.mounts.prefix`

挂载对象前缀，必须是相对目录，不能包含反斜杠、控制字符、空路径段、`.` 或 `..` 路径段。未以 `/` 结尾时服务端自动补齐。

**region** `string`  |  区域

`config_snapshot.mounts.region`

TOS 区域，例如 `cn-beijing`。必须与实例接入地域一致。

**type** `string`  |  挂载类型

`config_snapshot.mounts.type`

挂载类型。固定为 `tos`，可省略。

**networking** `object`  |  出网策略

`config_snapshot.networking`

出网策略配置。

**type** `string`  |  出网策略类型

`config_snapshot.networking.type`

出网方式。`unrestricted` 允许访问所有外部网络；`limited` 只允许访问平台运行必需的域名、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

**allow_package_managers** `boolean`  |  允许包管理器

`config_snapshot.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源（pip、npm、apt 等）。

**allowed_hosts** `string[]`  |  放行域名

`config_snapshot.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表，每项为域名或 IP，不含协议前缀。

**packages** `object`  |  依赖包

`config_snapshot.packages`

启动时预装的依赖包，支持 pip、apt、npm、cargo、gem、go 等包管理器。

**apt** `string[]`  |  apt 包

`config_snapshot.packages.apt`

通过 apt 安装的系统包列表。

**cargo** `string[]`  |  cargo 包

`config_snapshot.packages.cargo`

通过 cargo 安装的 Rust 包列表。

**gem** `string[]`  |  gem 包

`config_snapshot.packages.gem`

通过 gem 安装的 Ruby 包列表。

**go** `string[]`  |  go 包

`config_snapshot.packages.go`

通过 go install 安装的 Go 包列表。

**npm** `string[]`  |  npm 包

`config_snapshot.packages.npm`

通过 npm 安装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`config_snapshot.packages.pip`

通过 pip 安装的 Python 包列表。版本按包管理器语义指定，例如 `requests==2.31.0`；不指定版本时安装最新版。

**type** `string`  |  配置类型

`config_snapshot.packages.type`

固定为 `packages`，表示依赖包配置。

**setup_script** `string`  |  启动脚本

`config_snapshot.setup_script`

沙箱启动阶段执行的初始化脚本。留空或省略表示不执行。

**spec** `string`  |  运行规格

`config_snapshot.spec`

冻结的运行规格，如 `1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`config_snapshot.template_id`

镜像类别，取值为 `base` 或 `browser`。不是 `env_preset_*` 来源模板 ID。

**tos** `object`  |  产物存储

`config_snapshot.tos`

产物存储配置。省略时使用火山方舟默认存储，默认存储中的文件按平台 TTL 临时保留。

**bucket** `string`  |  Bucket

`config_snapshot.tos.bucket`

TOS Bucket 名称，长度不超过 63 个字符。

**prefix** `string`  |  前缀

`config_snapshot.tos.prefix`

对象前缀，长度不超过 512 个字符。产物写入 `{prefix}outputs/{env-id}/{session-id}/`。

**created_at** `string`  |  创建时间

实例创建时间，采用 RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  环境 ID

来源 Environment ID。从 Environment 创建时填写对应 ID；从模板创建时为空字符串。

**expires_at** `string`  |  过期时间

实例过期时间，采用 RFC 3339 格式的 UTC 时间。到期后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**id** `string`  |  实例 ID

实例 ID，格式为 `sbi-` 开头的字符串。

**max_expires_at** `string`  |  最长过期时间

实例最长可延期的时间，采用 RFC 3339 格式的 UTC 时间。

**name** `string`  |  实例名称

实例名称，创建时指定，在账号下唯一。

**runtime_status** `string`  |  运行状态

物理运行状态。可能的值：

* `initializing`：实例正在初始化，尚未就绪。

* `running`：实例正常运行中。

* `pausing`：正在执行暂停操作。

* `paused`：已暂停，不占用运行资源。

* `resuming`：正在执行恢复操作。

* `failed`：运行异常。

* `deleting`：正在执行删除操作。

* `deleted`：已删除。

**status** `string`  |  生命周期状态

实例生命周期状态。`restoring` 表示从快照恢复中，`creating` 表示创建中，`ready` 表示就绪，`error` 表示失败，`deleting` 表示删除中，`deleted` 表示已删除。

**ttl_seconds** `integer`  |  静默超时

无活跃会话后连续静默的秒数。达到该时长后按 `expiration_policy` 处理：`pause` 暂停实例并保留磁盘，`delete` 删除实例及共享文件。

**type** `string`  |  对象类型

响应对象的类型标识，固定为 `sandbox_instance`。

**updated_at** `string`  |  更新时间

实例最后更新时间，采用 RFC 3339 格式的 UTC 时间。

**description** `string`  |  实例描述

实例的用途说明。

**error** `object`  |  错误信息

实例异步创建、运行或回收的失败原因。仅在实例进入 `error` 状态时返回。

**code** `string`  |  错误码

`error.code`

错误码，标识失败原因，例如 `InternalServiceError`。

**message** `string`  |  错误信息

`error.message`

错误详情描述。

**expiration_policy** `string`  |  到期策略

业务 TTL 到期后的处理方式。`pause`（默认）暂停实例，`delete` 删除实例及共享文件。

**metadata** `object`  |  自定义元数据

自定义元数据，以字符串键值对形式返回。

**pause_reason** `string`  |  暂停原因

暂停原因。仅暂停中或已暂停时返回。可能的值：`manual`（手动暂停）、`ttl`（超时自动暂停）、`platform`（平台触发）。

**runtime** `string`  |  运行时类型

沙箱运行时类型。`loop` 为默认运行时；旧实例未记录运行时类型时，该字段可能不返回。

**template_id** `string`  |  模板 ID

来源模板 ID。从模板创建时返回对应 ID。

**template_version** `string`  |  模板版本

冻结的模板版本号。

---

<a id="doc-2856964"></a>

## Environments / 沙箱实例 / 查询沙箱实例事件

> 来源：[https://docs.volcengine.com/docs/82379/2856964?lang=zh](https://docs.volcengine.com/docs/82379/2856964?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/{id}/events`

查询实例生命周期事件，按事件时间倒序，时间相同时按事件 ID 倒序。后续页沿用首次查询的时间范围。

> **说明**

* > `start_time` 和 `end_time` 为 RFC 3339 格式，分页时保持时间范围不变。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**id** `string` `必选`  |  沙箱实例 ID

沙箱实例 ID，如 `sbi-` 开头。

### Query 参数

> 在 URL Query String 中传入。

**end_time** `string`  |  结束时间

结束时间，采用 RFC 3339 格式，不包含该时间点。

**limit** `integer`  |  每页条数

每页返回的事件数量，范围 1～100。

**取值范围**：`[1, 100]`

**page** `string`  |  分页游标

分页游标。首次查询时省略；后续查询将上一页响应中的 `next_page` 原样传入，不要解析或修改。`next_page` 为空字符串时表示没有更多结果。

**start_time** `string`  |  起始时间

起始时间，采用 RFC 3339 格式，包含该时间点。

## 响应参数

**data** `object[]`  |  结果列表

当前页事件列表。每个元素为一条生命周期事件记录。

**event** `string`  |  事件内容

`data.event`

事件内容，描述本次生命周期变化。

**id** `string`  |  事件 ID

`data.id`

事件 ID，格式为 `sbe-` 开头的字符串。

**time** `string`  |  事件时间

`data.time`

事件发生时间，采用 RFC 3339 格式的 UTC 时间。

**event_type** `string`  |  事件类型

`data.event_type`

事件类型，表示触发该事件的生命周期阶段或操作，例如 `creating`、`initializing`、`running`、`paused`、`resuming`。历史事件可能返回 `unknown`。

**next_page** `string`  |  下一页游标

下一页游标。空字符串表示没有更多结果。

---

<a id="doc-2856963"></a>

## Environments / 沙箱实例 / 获取沙箱终端

> 来源：[https://docs.volcengine.com/docs/82379/2856963?lang=zh](https://docs.volcengine.com/docs/82379/2856963?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/{id}/terminal`

为运行中的沙箱实例获取临时 WebSocket 连接地址。访问终端不会恢复已暂停实例或续期。返回值包含一次性访问凭证，请勿记录或缓存。

> **说明**

* > 终端 URL 含临时凭证，不应硬编码或持久存储，每次使用前重新获取。

* > 仅运行中的实例可获取终端。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**id** `string` `必选`  |  沙箱实例 ID

沙箱实例 ID，如 `sbi-` 开头。

## 响应参数

**url** `string`  |  终端 URL

临时终端 WebSocket 连接地址，含访问凭证，不应持久存储。

---

<a id="doc-2856976"></a>

## Environments / 环境构建 / 构建环境

> 来源：[https://docs.volcengine.com/docs/82379/2856976?lang=zh](https://docs.volcengine.com/docs/82379/2856976?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/environments/{environmentId}/builds`

按当前自定义环境或预置环境配置异步构建快照。`environmentId` 可传入 Environment ID（如 `env-` 开头）或预置环境 ID（如 `env_preset_` 开头）。传入预置环境 ID 时，构建使用该预置环境当前最新已发布配置；构建来源不影响后续创建实例或更新 Environment。

> **说明**

* > `environmentId` 传入预置环境 ID 时，构建使用该预置环境当前最新已发布配置。

* > `Idempotency-Key` 保证幂等：相同幂等键返回原记录，新键受理独立构建。

* > 失败不撤销旧成功快照。

* > 受限网络环境无法预构建时返回 400 `InvalidParameter.LimitedNetworkSnapshotUnsupported`。

* > 受理后通过 [查询构建历史](https://ark.volcengine.com/region:cn-beijing/docs/list-environment-builds-api) 跟踪进度，直到状态变为 `succeeded` 或 `failed`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environmentId** `string` `必选`  |  环境或模板 ID

自定义环境 ID（如 `env-` 开头）或预置环境 ID（如 `env_preset_` 开头）。传入预置环境 ID 时按预置环境配置构建。

### Header 参数

> 在 HTTP 请求头中传入。

**Idempotency\-Key** `string` `必选`  |  幂等键

幂等键，保证重复请求不会创建多个构建。键长度 1～128 个字符，仅允许非空字符。

## 响应参数

**config_hash** `string`  |  配置哈希

构建配置的哈希值。

**created_at** `string`  |  创建时间

构建创建时间，RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  来源 ID

构建来源 ID，可为自定义环境 ID 或预置环境 ID。

**id** `string`  |  构建 ID

**status** `string`  |  构建状态

构建状态。`succeeded` 表示构建成功，`failed` 表示构建失败。

**completed_at** `string`  |  完成时间

构建完成时间，RFC 3339 格式的 UTC 时间。构建未完成时不返回。

**error_code** `string`  |  错误码

构建失败时的错误码。

**error_message** `string`  |  错误信息

构建失败原因的描述信息。

**expires_at** `string`  |  预计失效时间

构建快照的预计失效时间，RFC 3339 格式的 UTC 时间。服务端按快照保留策略计算；无法确定起算时间时不返回。

---

<a id="doc-2856977"></a>

## Environments / 环境构建 / 查询环境构建历史

> 来源：[https://docs.volcengine.com/docs/82379/2856977?lang=zh](https://docs.volcengine.com/docs/82379/2856977?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/environments/{environmentId}/builds`

查询当前账号和项目下的自定义环境或预置环境的构建历史记录，按构建时间倒序排列。`environmentId` 传入自定义环境 ID 或预置环境 ID，传入预置环境 ID 时返回该预置环境的构建历史。

> **说明**

* > 首次查询省略 `before`，后续传回上一页返回的 `next_cursor`。

* > 末页省略 `next_cursor`。

* > `limit` 省略时使用默认值 20，范围为 1～100。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environmentId** `string` `必选`  |  环境或模板 ID

自定义环境 ID（如 `env-` 开头）或预置环境 ID（如 `env_preset_` 开头）。传入预置环境 ID 时返回该预置环境的构建历史。

### Query 参数

> 在 URL Query String 中传入。

**before** `string`  |  分页游标

分页游标。首次查询时省略；后续查询将上一页响应中的 `next_cursor` 原样传入，不要解析或修改。响应未返回 `next_cursor` 时表示没有更多结果。

**limit** `integer` `默认值 20`  |  每页条数

每页条数。范围 1～100，省略使用。

**取值范围**：`[1, 100]`

## 响应参数

**items** `object[]`  |  构建记录列表

当前页的构建记录列表。无结果时为空数组。

**config_hash** `string`  |  配置哈希

`items.config_hash`

构建配置的哈希值。

**created_at** `string`  |  创建时间

`items.created_at`

构建创建时间，RFC 3339 格式的 UTC 时间。

**environment_id** `string`  |  来源 ID

`items.environment_id`

构建来源 ID，可为自定义环境 ID 或预置环境 ID。

**id** `string`  |  构建 ID

`items.id`

**status** `string`  |  构建状态

`items.status`

构建状态。`succeeded` 表示构建成功，`failed` 表示构建失败。

**completed_at** `string`  |  完成时间

`items.completed_at`

构建完成时间，RFC 3339 格式的 UTC 时间。构建未完成时不返回。

**error_code** `string`  |  错误码

`items.error_code`

构建失败时的错误码。

**error_message** `string`  |  错误信息

`items.error_message`

构建失败原因的描述信息。

**expires_at** `string`  |  预计失效时间

`items.expires_at`

构建快照的预计失效时间，RFC 3339 格式的 UTC 时间。服务端按快照保留策略计算；无法确定起算时间时不返回。

**next_cursor** `string`  |  下一页游标

下一页游标。省略或空字符串表示没有更多结果。

---

<a id="doc-2650665"></a>

## Environments / 自建 Worker / 长轮询拉取待执行 Work

> 来源：[https://docs.volcengine.com/docs/82379/2650665?lang=zh](https://docs.volcengine.com/docs/82379/2650665?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/environments/{environment_id}/work/poll`

自托管 Worker 按以下顺序处理 Work：

1. 拉取待执行 Work。

2. 调用认领 Work 接口。

3. 执行期间定期续租 Work。

4. 完成或终止任务时停止 Work。

本接口负责长轮询拉取待执行 Work：

* 命中时，返回仍为 `queued` 的 Work。

* 未命中、长轮询到期或请求在等待期间结束时，返回 HTTP 200 和空对象 `{}`。

* 客户端根据响应中是否存在 `id` 判断是否获取到 Work。

拉取到 Work 仅表示临时获取。请立即调用认领 Work 接口。

超过认领超时阈值（`reclaim_older_than_ms`）仍未认领时，该 Work 可被其他 Worker 再次获取。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environment_id** `string` `必选`  |  环境 ID

要操作的 Environment ID，以 `env-` 开头。填写创建环境或查询环境列表接口取得的 ID。

### Query 参数

> 在 URL Query String 中传入。

**block_ms** `integer` `默认值 0`  |  长轮询等待时间

没有可分配 Work 时服务端继续等待的最长时间，单位为毫秒；省略或传非正数时不等待，无 Work 则返回 HTTP 200 和空对象 `{}`。取值 1～999，大于 999 按 999 处理。

**reclaim_older_than_ms** `integer` `默认值 5000`  |  认领超时阈值

拉取 Work 后等待完成认领的时长，单位为毫秒；超时未认领时，其他 Worker 可再次获取该 Work。

> **说明**

> 省略或传入非正数时，服务端按 5000 毫秒计算认领超时。

### Header 参数

> 在 HTTP 请求头中传入。

**Ark\-Worker\-ID** `string`  |  Worker 实例 ID

发起本次 Work 拉取请求的 Worker 实例 ID。认领完成前，同一 ID 再次发起请求时，服务端会优先返回此前获取的 Work。

> **说明**

> 非空值还用于统计 `workers_polling`。建议每个 Worker 实例使用一个稳定值；省略或传空字符串仍可获取 Work，但重复拉取 Work 不会被识别为同一 Worker，活跃 Worker 数也可能低于实际值。

## 响应参数

**acknowledged_at** `string`  |  认领时间

Work 被 Worker 成功认领的时间，格式为 RFC 3339；尚未认领时不返回该字段。

**created_at** `string`  |  创建时间

服务端创建 Work 时记录的时间，格式为 RFC 3339。

**data** `object`  |  工作载荷

Work 对应的 Session 信息。

**id** `string`  |  Session ID

`data.id`

Work 对应的 Session ID，可用于调用 Session 相关接口。

**type** `string`  |  载荷类型

`data.type`

当前固定为 `session`，表示 `data.id` 指向一个 Session。

**environment_id** `string`  |  环境 ID

Work 所属的环境 ID，以 `env-` 开头。

**id** `string`  |  Work 标识符

Work ID，以 `sesn-` 开头。

**latest_heartbeat_at** `string`  |  最近心跳时间

服务端最近一次接受 Work 心跳的时间，格式为 RFC 3339；尚未收到心跳时不返回该字段。

**started_at** `string`  |  开始时间

Work 开始执行的时间，格式为 RFC 3339；尚未开始执行时不返回该字段。

**state** `string`  |  当前状态

命中 Work 时固定为 `queued`，表示该 Work 正在等待完成认领。

**stop_reason** `string`  |  停止原因

Work 最近一次停止的原因。仅当 Work 进入 `stopped` 状态后返回；历史停止记录未保存原因时按 `others` 处理。

* `lease_expired`：心跳租约到期。

* `worker_abnormal`：Worker 发生异常。

* `user_cancelled`：任务由用户取消。

* `admin_stopped`：任务由管理员停止。

* `completed`：Worker 已正常完成执行。

* `others`：其他停止原因。

**stop_requested_at** `string`  |  停止请求时间

服务端首次处理停止 Work 请求的时间，格式为 RFC 3339。未调用停止 Work 接口，或 Work 因心跳租约超时停止时，不返回该字段。

**stopped_at** `string`  |  停止时间

Work 进入 `stopped` 状态的时间，格式为 RFC 3339；尚未停止时不返回该字段。

**tags** `object[]`  |  资源标签

与当前 Work 关联的资源标签列表。

**key** `string`  |  标签键

`tags.key`

资源标签的键，用于标识当前 Work 关联的标签。

**value** `string`  |  标签值

`tags.value`

资源标签的值，用于描述当前 Work 在该标签键下的取值；未设置值时不返回该字段。

**type** `string`  |  对象类型

类型标识，固定为 `work`。

**updated_at** `string`  |  更新时间

Work 最近一次状态迁移的时间，格式为 RFC 3339。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"长轮询拉取待执行 Work\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/environments/<ENVIRONMENT_ID>/work/poll?block_ms=999&reclaim_older_than_ms=5000\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Ark-Worker-ID: worker-01\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"queued\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:30:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"AjzAIUQR\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"arkruntime\",\"packageVersion\":\"\"}],\"value\":[1,2]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nwork = client.environments.work.poll(\\n    \\\"<ENVIRONMENT_ID>\\\",\\n    worker_id=\\\"worker-01\\\",\\n    block_ms=999,\\n    reclaim_older_than_ms=5000,\\n)\\nprint(work)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"queued\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:30:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"4tenR1x9\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"com.volcengine:ark-runtime\",\"packageVersion\":\"0.9.0\"}],\"value\":[1,2]}},\"inputCode\":\"import com.volcengine.ark.runtime.models.environment.EnvironmentWorkPoll200Response;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        EnvironmentWorkPoll200Response work = service.pollEnvironmentWork(\\n                \\\"<ENVIRONMENT_ID>\\\", \\\"worker-01\\\", 999, 5000);\\n        System.out.println(work);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"queued\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:30:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"RBeCLuG8\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"github.com/volcengine/ark-runtime-go\",\"packageVersion\":\"v0.8.0\"}],\"value\":[1,2]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime/model/environment\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n\\tclient := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n\\t\\tarkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\twork, err := client.PollWork(ctx, &environment.PollWorkRequest{\\n\\t\\tEnvironmentID:      \\\"<ENVIRONMENT_ID>\\\",\\n\\t\\tWorkerID:           \\\"worker-01\\\",\\n\\t\\tBlockMS:            999,\\n\\t\\tReclaimOlderThanMS: 5000,\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(work)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"queued\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:30:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"DyuB9OqQ\"}],\"key\":\"pX5kpM4d\"}]}"} />);
```

---

<a id="doc-2650666"></a>

## Environments / 自建 Worker / 认领 Work

> 来源：[https://docs.volcengine.com/docs/82379/2650666?lang=zh](https://docs.volcengine.com/docs/82379/2650666?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/environments/{environment_id}/work/{work_id}/ack`

向服务端确认由当前 Worker 执行拉取 Work 接口返回的 Work。认领成功后，Work 状态从 `queued` 更新为 `starting`，并且不会再分配给其他 Worker。

认领 Work 时，请注意：

* 只有 `queued` 状态的 Work 可以被认领。

* 多个 Worker 并发认领同一个 Work 时，只有一个请求成功。

* 其余请求返回 HTTP 409 `Conflict`，错误消息包含当前状态。收到 409 后不要执行该 Work，应继续轮询其他 Work。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environment_id** `string` `必选`  |  环境 ID

要操作的 Environment ID，以 `env-` 开头。填写创建环境或查询环境列表接口取得的 ID。

**work_id** `string` `必选`  |  Work 标识符

要认领的 Work 唯一标识，取自拉取 Work 接口响应中的 `id`，以 `sesn-` 开头。

### Header 参数

> 在 HTTP 请求头中传入。

**Ark\-Worker\-ID** `string`  |  Worker 实例 ID

执行该 Work 的 Worker 实例 ID。建议传入拉取 Work 时使用的实例 ID。省略或传空字符串时，服务端按匿名 Worker 处理认领请求。

## 响应参数

**acknowledged_at** `string`  |  认领时间

本次成功认领 Work 的时间，格式为 RFC 3339。

**created_at** `string`  |  创建时间

服务端创建 Work 时记录的时间，格式为 RFC 3339。

**data** `object`  |  工作载荷

Work 对应的 Session 信息。

**id** `string`  |  Session ID

`data.id`

Work 对应的 Session ID，可用于调用 Session 相关接口。

**type** `string`  |  载荷类型

`data.type`

当前固定为 `session`，表示 `data.id` 指向一个 Session。

**environment_id** `string`  |  环境 ID

Work 所属的环境 ID，以 `env-` 开头。

**id** `string`  |  Work 标识符

Work ID，以 `sesn-` 开头。

**state** `string`  |  当前状态

认领成功后的 Work 状态，固定为 `starting`。

**type** `string`  |  对象类型

类型标识，固定为 `work`。

**updated_at** `string`  |  更新时间

Work 最近一次状态迁移的时间，格式为 RFC 3339。

**latest_heartbeat_at** `string`  |  最近心跳时间

服务端最近一次接受 Work 心跳的时间，格式为 RFC 3339；尚未收到心跳时不返回该字段。

**started_at** `string`  |  开始时间

Work 开始执行的时间，格式为 RFC 3339；尚未开始执行时不返回该字段。

**stop_reason** `string`  |  停止原因

Work 最近一次停止的原因。仅当 Work 进入 `stopped` 状态后返回；历史停止记录未保存原因时按 `others` 处理。

* `lease_expired`：心跳租约到期。

* `worker_abnormal`：Worker 发生异常。

* `user_cancelled`：任务由用户取消。

* `admin_stopped`：任务由管理员停止。

* `completed`：Worker 已正常完成执行。

* `others`：其他停止原因。

**stop_requested_at** `string`  |  停止请求时间

服务端首次处理停止 Work 请求的时间，格式为 RFC 3339。未调用停止 Work 接口，或 Work 因心跳租约超时停止时，不返回该字段。

**stopped_at** `string`  |  停止时间

Work 进入 `stopped` 状态的时间，格式为 RFC 3339；尚未停止时不返回该字段。

**tags** `object[]`  |  资源标签

与当前 Work 关联的资源标签列表。

**key** `string`  |  标签键

`tags.key`

资源标签的键，用于标识当前 Work 关联的标签。

**value** `string`  |  标签值

`tags.value`

资源标签的值，用于描述当前 Work 在该标签键下的取值；未设置值时不返回该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"认领 Work\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X POST \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/environments/<ENVIRONMENT_ID>/work/<WORK_ID>/ack\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Ark-Worker-ID: worker-01\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"starting\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:30:02Z\\\",\\n  \\\"acknowledged_at\\\": \\\"2026-10-19T08:30:02Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"8uCCBwUt\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"arkruntime\",\"packageVersion\":\"\"}],\"value\":[1,2]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nwork = client.environments.work.ack(\\n    \\\"<ENVIRONMENT_ID>\\\",\\n    \\\"<WORK_ID>\\\",\\n    worker_id=\\\"worker-01\\\",\\n)\\nprint(work)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"starting\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:30:02Z\\\",\\n  \\\"acknowledged_at\\\": \\\"2026-10-19T08:30:02Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"RswMMhtV\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"com.volcengine:ark-runtime\",\"packageVersion\":\"0.9.0\"}],\"value\":[1,2]}},\"inputCode\":\"import com.volcengine.ark.runtime.models.environment.WorkItem;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        WorkItem work = service.ackEnvironmentWork(\\n                \\\"<ENVIRONMENT_ID>\\\", \\\"<WORK_ID>\\\", \\\"worker-01\\\");\\n        System.out.println(work);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"starting\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:30:02Z\\\",\\n  \\\"acknowledged_at\\\": \\\"2026-10-19T08:30:02Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"GvbyNWhb\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"github.com/volcengine/ark-runtime-go\",\"packageVersion\":\"v0.8.0\"}],\"value\":[1,2]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime/model/environment\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n\\tclient := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n\\t\\tarkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\terr := client.AckWork(ctx, &environment.AckWorkRequest{\\n\\t\\tEnvironmentID: \\\"<ENVIRONMENT_ID>\\\",\\n\\t\\tWorkID:        \\\"<WORK_ID>\\\",\\n\\t\\tWorkerID:      environment.NewOptString(\\\"worker-01\\\"),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(\\\"Work acknowledged.\\\")\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"starting\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:30:02Z\\\",\\n  \\\"acknowledged_at\\\": \\\"2026-10-19T08:30:02Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"l3cofZIq\"}],\"key\":\"rvAsP5yu\"}]}"} />);
```

---

<a id="doc-2650670"></a>

## Environments / 自建 Worker / 续租 Work

> 来源：[https://docs.volcengine.com/docs/82379/2650670?lang=zh](https://docs.volcengine.com/docs/82379/2650670?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/environments/{environment_id}/work/{work_id}/heartbeat`

执行 Work 期间，Worker 应每 30～60 秒调用本接口续租。

认领后的第一次心跳会将 Work 状态从 `starting` 更新为 `active`。

Worker 应在认领和续租时传入同一个非空 `Ark-Worker-ID`。省略该请求头可兼容未设置 Worker ID 的旧客户端，但不能恢复已停止的 Work。

后续请求应将上一次响应的 `last_heartbeat` 原样传入 `expected_last_heartbeat`。

`Ark-Worker-ID` 与认领该 Work 的 Worker 不一致、多个 Worker 同时续租，或 `expected_last_heartbeat` 不是最近一次返回值时，服务端返回 HTTP 412 `PreconditionFailed`。

收到该错误后，应先查询 Work 的最新状态。

确认仍由当前 Worker 执行后，再发送心跳。

若心跳中断，Work 会在最近一次成功心跳的租约到期并经过 60 秒宽限期后进入 `stopped`。

因租约到期停止后，认领该 Work 的原 Worker 可以携带相同的非空 `Ark-Worker-ID` 再次发送心跳。服务端校验所有权后，将 Work 直接恢复为 `active` 并续租，不会重新排队，也不会转交其他 Worker。处于 `stopping` 状态或因其他原因停止的 Work 不能通过心跳恢复。

若响应的 `lease_extended` 为 `false`，Worker 应停止执行并退出心跳循环。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environment_id** `string` `必选`  |  环境 ID

要操作的 Environment ID，以 `env-` 开头。填写创建环境或查询环境列表接口取得的 ID。

**work_id** `string` `必选`  |  Work 标识符

要续租的 Work 唯一标识，取自拉取 Work 接口响应中的 `id`，以 `sesn-` 开头。

### Query 参数

> 在 URL Query String 中传入。

**desired_ttl_seconds** `integer` `默认值 300`  |  期望租约 TTL

Worker 期望本次续租采用的租约 TTL，单位为秒。

> **说明**

> 传入正数时使用请求值；省略或传入非正数时，服务端按 300 秒处理。

**expected_last_heartbeat** `string`  |  乐观并发校验值

用于防止多个 Worker 同时续租同一 Work。第一次心跳可省略，也可传 `NO_HEARTBEAT`；后续请求必须原样传入上一次响应的 `last_heartbeat`。默认值：`NO_HEARTBEAT`

### Header 参数

> 在 HTTP 请求头中传入。

**Ark\-Worker\-ID** `string`  |  Worker 实例 ID

执行该 Work 的 Worker 实例 ID。应与认领 Work 时传入的非空 `Ark-Worker-ID` 完全一致。省略或传空字符串时，服务端按匿名 Worker 处理心跳，但不能恢复已停止的 Work。

## 响应参数

**last_heartbeat** `string`  |  最近心跳时间

服务端记录的本次心跳时间，格式为 RFC 3339。发送下一次心跳时，将该值原样传入 `expected_last_heartbeat`。

**lease_extended** `boolean`  |  租约是否续上

本次心跳是否延长 Work 租约。`true` 表示已正常续租，或原 Worker 已将因租约到期停止的 Work 恢复为 `active` 并续租；`false` 表示当前状态不允许续租。是否继续执行需结合 `state` 判断。

**state** `string`  |  当前状态

Work 当前状态。可选值：`queued`、`active`、`stopping`、`stopped`。

> **说明**

* > `queued`：Work 仍处于待认领状态，应先调用认领 Work 接口，不应开始执行。

* > `active`：Work 正在执行，或已由原 Worker 从租约到期导致的停止状态恢复，可以继续发送心跳。

* > `stopping`：已收到停止请求，应停止当前任务。

* > `stopped`：本次心跳未恢复 Work，不应继续执行或发送心跳。

**ttl_seconds** `integer`  |  实际生效 TTL

服务端为当前 Work 记录的租约 TTL，单位为秒。

**type** `string`  |  对象类型

类型标识，固定为 `work_heartbeat`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"续租 Work\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X POST \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/environments/<ENVIRONMENT_ID>/work/<WORK_ID>/heartbeat?desired_ttl_seconds=300&expected_last_heartbeat=NO_HEARTBEAT\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"last_heartbeat\\\": \\\"2026-10-19T08:30:35Z\\\",\\n  \\\"lease_extended\\\": true,\\n  \\\"state\\\": \\\"active\\\",\\n  \\\"ttl_seconds\\\": 300,\\n  \\\"type\\\": \\\"work_heartbeat\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"2GjOfBGj\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"arkruntime\",\"packageVersion\":\"\"}],\"value\":[1,2]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nwork = client.environments.work.heartbeat(\\n    \\\"<ENVIRONMENT_ID>\\\",\\n    \\\"<WORK_ID>\\\",\\n    desired_ttl_seconds=300,\\n    expected_last_heartbeat=\\\"NO_HEARTBEAT\\\",\\n)\\nprint(work)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"last_heartbeat\\\": \\\"2026-10-19T08:30:35Z\\\",\\n  \\\"lease_extended\\\": true,\\n  \\\"state\\\": \\\"active\\\",\\n  \\\"ttl_seconds\\\": 300,\\n  \\\"type\\\": \\\"work_heartbeat\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"Vu85fS1I\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"com.volcengine:ark-runtime\",\"packageVersion\":\"0.9.0\"}],\"value\":[1,2]}},\"inputCode\":\"import com.volcengine.ark.runtime.models.environment.HeartbeatWorkResponse;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        HeartbeatWorkResponse work = service.heartbeatEnvironmentWork(\\n                \\\"<ENVIRONMENT_ID>\\\",\\n                \\\"<WORK_ID>\\\",\\n                \\\"NO_HEARTBEAT\\\",\\n                300);\\n        System.out.println(work);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"last_heartbeat\\\": \\\"2026-10-19T08:30:35Z\\\",\\n  \\\"lease_extended\\\": true,\\n  \\\"state\\\": \\\"active\\\",\\n  \\\"ttl_seconds\\\": 300,\\n  \\\"type\\\": \\\"work_heartbeat\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"lWUGOFtN\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"github.com/volcengine/ark-runtime-go\",\"packageVersion\":\"v0.8.0\"}],\"value\":[1,2]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime/model/environment\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n\\tclient := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n\\t\\tarkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\twork, err := client.HeartbeatWork(ctx, &environment.HeartbeatWorkRequest{\\n\\t\\tEnvironmentID:         \\\"<ENVIRONMENT_ID>\\\",\\n\\t\\tWorkID:                \\\"<WORK_ID>\\\",\\n\\t\\tDesiredTTLSeconds:     environment.NewOptInt64(300),\\n\\t\\tExpectedLastHeartbeat: environment.NewOptString(\\\"NO_HEARTBEAT\\\"),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(work)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"last_heartbeat\\\": \\\"2026-10-19T08:30:35Z\\\",\\n  \\\"lease_extended\\\": true,\\n  \\\"state\\\": \\\"active\\\",\\n  \\\"ttl_seconds\\\": 300,\\n  \\\"type\\\": \\\"work_heartbeat\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"IjD5S1yI\"}],\"key\":\"nUBcNknR\"}]}"} />);
```

---

<a id="doc-2650672"></a>

## Environments / 自建 Worker / 查询 Work 队列状态

> 来源：[https://docs.volcengine.com/docs/82379/2650672?lang=zh](https://docs.volcengine.com/docs/82379/2650672?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/environments/{environment_id}/work/stats`

查询自托管 Environment 中待拉取、待认领的 Work 数量、活跃 Worker 数及最早入队时间。

本接口仅用于观测 Work 队列，不执行 Work 的拉取、认领、续租或停止。

`queued` 状态的 Work 由以下两部分构成：

* `depth`：尚未被拉取的 Work 数量。

* `pending`：已被拉取但尚未认领的 Work 数量。

其他状态请通过查询 Work 列表查看。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environment_id** `string` `必选`  |  环境 ID

要操作的 Environment ID，以 `env-` 开头。填写创建环境或查询环境列表接口取得的 ID。

## 响应参数

**depth** `integer`  |  待拉取条数

尚未被任何 Worker 通过拉取 Work 接口获取的 `queued` 状态 Work 数量。

**pending** `integer`  |  待认领条数

已由拉取接口返回给 Worker、但尚未通过认领接口确认的 `queued` 状态 Work 数量。

**type** `string`  |  对象类型

类型标识，固定为 `work_queue_stats`。

**workers_polling** `integer`  |  活跃 Worker 数

最近 30 秒内携带非空 `Ark-Worker-ID` 发起过 Work 拉取请求的 Worker 数。未携带该请求头的 Worker 不计入本字段，因此该值可能低于实际运行的 Worker 数。

**oldest_queued_at** `string`  |  最早入队时间

最早一条 `queued` 状态 Work 的创建时间，采用 UTC RFC 3339 格式。队列无待处理 Work 时不返回该字段。

---

<a id="doc-2650671"></a>

## Environments / 自建 Worker / 停止 Work

> 来源：[https://docs.volcengine.com/docs/82379/2650671?lang=zh](https://docs.volcengine.com/docs/82379/2650671?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/environments/{environment_id}/work/{work_id}/stop`

请求停止指定 Work。`force` 取值决定停止方式：

* `false`：服务端先将 Work 状态更新为 `stopping`，让 Worker 在约 60 秒内停止当前任务；等待结束后，Work 状态变为 `stopped`。

* `true`：服务端不等待 Worker 结束任务，直接将 Work 状态更新为 `stopped`。

`force` 为 `true` 时，可以通过 `reason` 上报停止原因。

本接口支持幂等调用。重复停止不会重置已记录的停止状态和时间，接口返回该 Work 的最新状态。

Work 仍处于 `stopping` 时，可以再次传入 `force=true` 立即停止。

正在执行的 Worker 会在后续心跳响应中看到 `state` 为 `stopping` 或 `stopped`，且 `lease_extended` 为 `false`。

收到该结果后，应终止当前任务进程，并释放该任务占用的本地资源。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environment_id** `string` `必选`  |  环境 ID

要操作的 Environment ID，以 `env-` 开头。填写创建环境或查询环境列表接口取得的 ID。

**work_id** `string` `必选`  |  Work 标识符

要停止的 Work 唯一标识，取自拉取 Work 接口响应中的 `id`，以 `sesn-` 开头。

### Body 参数

**force** `boolean` `默认值 false`  |  是否强制停止

是否要求服务端立即停止 Work。`false` 表示先进入 `stopping`，约 60 秒后停止；`true` 表示立即进入 `stopped`。

**reason** `string` `默认值 others`  |  停止原因

Work 的停止原因。

* `lease_expired`：心跳租约到期。

* `worker_abnormal`：Worker 发生异常。

* `user_cancelled`：任务由用户取消。

* `admin_stopped`：任务由管理员停止。

* `completed`：Worker 已正常完成执行。

* `others`：其他停止原因。

> **说明**

> 仅当 `force` 为 `true` 时可以传入。Worker 正常完成 Work 时传入 `completed`。

## 响应参数

**created_at** `string`  |  创建时间

服务端创建 Work 时记录的时间，格式为 RFC 3339。

**data** `object`  |  工作载荷

Work 对应的 Session 信息。

**id** `string`  |  Session ID

`data.id`

Work 对应的 Session ID，可用于调用 Session 相关接口。

**type** `string`  |  载荷类型

`data.type`

当前固定为 `session`，表示 `data.id` 指向一个 Session。

**environment_id** `string`  |  环境 ID

Work 所属的环境 ID，以 `env-` 开头。

**id** `string`  |  Work 标识符

Work ID，以 `sesn-` 开头。

**state** `string`  |  当前状态

Work 当前状态。`stopping` 表示停止请求处理中；`stopped` 表示已停止。

**type** `string`  |  对象类型

类型标识，固定为 `work`。

**updated_at** `string`  |  更新时间

Work 最近一次状态迁移的时间，格式为 RFC 3339。

**acknowledged_at** `string`  |  认领时间

Work 被 Worker 成功认领的时间，格式为 RFC 3339；尚未认领时不返回该字段。

**latest_heartbeat_at** `string`  |  最近心跳时间

服务端最近一次接受 Work 心跳的时间，格式为 RFC 3339；尚未收到心跳时不返回该字段。

**started_at** `string`  |  开始时间

Work 开始执行的时间，格式为 RFC 3339；尚未开始执行时不返回该字段。

**stop_reason** `string`  |  停止原因

Work 最近一次停止的原因。仅当 Work 进入 `stopped` 状态后返回；历史停止记录未保存原因时按 `others` 处理。

* `lease_expired`：心跳租约到期。

* `worker_abnormal`：Worker 发生异常。

* `user_cancelled`：任务由用户取消。

* `admin_stopped`：任务由管理员停止。

* `completed`：Worker 已正常完成执行。

* `others`：其他停止原因。

**stop_requested_at** `string`  |  停止请求时间

第一次停止请求的时间，格式为 RFC 3339。重复调用不会覆盖该值。

**stopped_at** `string`  |  停止时间

Work 进入 `stopped` 状态的时间，格式为 RFC 3339。`force` 为 `true` 时立即返回；`force` 为 `false` 的首次响应不返回该字段，Work 停止后再次查询时返回。

**tags** `object[]`  |  资源标签

与当前 Work 关联的资源标签列表。

**key** `string`  |  标签键

`tags.key`

资源标签的键，用于标识当前 Work 关联的标签。

**value** `string`  |  标签值

`tags.value`

资源标签的值，用于描述当前 Work 在该标签键下的取值；未设置值时不返回该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"停止 Work\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/environments/<ENVIRONMENT_ID>/work/<WORK_ID>/stop\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d '{\\\"force\\\": false}'\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"stopping\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:31:00Z\\\",\\n  \\\"acknowledged_at\\\": \\\"2026-10-19T08:30:02Z\\\",\\n  \\\"started_at\\\": \\\"2026-10-19T08:30:05Z\\\",\\n  \\\"latest_heartbeat_at\\\": \\\"2026-10-19T08:30:35Z\\\",\\n  \\\"stop_requested_at\\\": \\\"2026-10-19T08:31:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"gShbaz4H\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"arkruntime\",\"packageVersion\":\"\"}],\"value\":[1,2]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nwork = client.environments.work.stop(\\n    \\\"<ENVIRONMENT_ID>\\\",\\n    \\\"<WORK_ID>\\\",\\n    force=False,\\n)\\nprint(work)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"stopping\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:31:00Z\\\",\\n  \\\"acknowledged_at\\\": \\\"2026-10-19T08:30:02Z\\\",\\n  \\\"started_at\\\": \\\"2026-10-19T08:30:05Z\\\",\\n  \\\"latest_heartbeat_at\\\": \\\"2026-10-19T08:30:35Z\\\",\\n  \\\"stop_requested_at\\\": \\\"2026-10-19T08:31:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"gwMCcpLZ\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"com.volcengine:ark-runtime\",\"packageVersion\":\"0.9.0\"}],\"value\":[1,2]}},\"inputCode\":\"import com.volcengine.ark.runtime.models.environment.StopWorkBody;\\nimport com.volcengine.ark.runtime.models.environment.WorkItem;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        WorkItem work = service.stopEnvironmentWork(\\n                \\\"<ENVIRONMENT_ID>\\\",\\n                \\\"<WORK_ID>\\\",\\n                StopWorkBody.builder().force(false).build());\\n        System.out.println(work);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"stopping\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:31:00Z\\\",\\n  \\\"acknowledged_at\\\": \\\"2026-10-19T08:30:02Z\\\",\\n  \\\"started_at\\\": \\\"2026-10-19T08:30:05Z\\\",\\n  \\\"latest_heartbeat_at\\\": \\\"2026-10-19T08:30:35Z\\\",\\n  \\\"stop_requested_at\\\": \\\"2026-10-19T08:31:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"C5PpxNGr\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"github.com/volcengine/ark-runtime-go\",\"packageVersion\":\"v0.8.0\"}],\"value\":[1,2]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime/model/environment\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n\\tclient := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n\\t\\tarkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\terr := client.StopWork(ctx, &environment.StopWorkRequest{\\n\\t\\tEnvironmentID: \\\"<ENVIRONMENT_ID>\\\",\\n\\t\\tWorkID:        \\\"<WORK_ID>\\\",\\n\\t\\tForce:         environment.NewOptBool(false),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(\\\"Stop requested.\\\")\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"stopping\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:31:00Z\\\",\\n  \\\"acknowledged_at\\\": \\\"2026-10-19T08:30:02Z\\\",\\n  \\\"started_at\\\": \\\"2026-10-19T08:30:05Z\\\",\\n  \\\"latest_heartbeat_at\\\": \\\"2026-10-19T08:30:35Z\\\",\\n  \\\"stop_requested_at\\\": \\\"2026-10-19T08:31:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"T973xp7q\"}],\"key\":\"0tkm5xto\"}]}"} />);
```

---

<a id="doc-2650667"></a>

## Environments / 自建 Worker / 查询 Work 列表

> 来源：[https://docs.volcengine.com/docs/82379/2650667?lang=zh](https://docs.volcengine.com/docs/82379/2650667?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/environments/{environment_id}/work`

分页查询指定自托管 Environment 中的 Work，适用于查看 Work 状态和排查任务。结果按创建时间从新到旧排列。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environment_id** `string` `必选`  |  环境 ID

要操作的 Environment ID，以 `env-` 开头。填写创建环境或查询环境列表接口取得的 ID。

### Query 参数

> 在 URL Query String 中传入。

**limit** `integer` `默认值 50`  |  每页数量

单页返回的最大条数；大于 200 时按 200 处理。

> **说明**

> 省略或传入非正数时，服务端每页最多返回 50 条。

**page** `string`  |  下一页标识

分页游标。首次查询时省略；后续查询将上一页响应中的 `next_page` 原样传入，不要解析或修改。响应未返回 `next_page` 时表示没有更多结果。

> **说明**

1. > 首次请求不传 `page`，例如 `GET /api/v3/environments/{environment_id}/work?limit=20`。

2. > 响应包含 `next_page` 时，将其原样传入下一次请求，例如 `GET /api/v3/environments/{environment_id}/work?limit=20&page=<NEXT_PAGE>`。

3. > 响应不包含 `next_page` 时，表示没有更多结果。请勿自行生成或修改该值。

## 响应参数

**data** `object[]`  |  Work 列表

当前页的 Work 列表。

**created_at** `string`  |  创建时间

`data.created_at`

服务端创建 Work 时记录的时间，格式为 RFC 3339。

**data** `object`  |  工作载荷

`data.data`

Work 对应的 Session 信息。

**id** `string`  |  Session ID

`data.data.id`

Work 对应的 Session ID，可用于调用 Session 相关接口。

**type** `string`  |  载荷类型

`data.data.type`

当前固定为 `session`，表示 `data.id` 指向一个 Session。

**environment_id** `string`  |  环境 ID

`data.environment_id`

Work 所属的环境 ID，以 `env-` 开头。

**id** `string`  |  Work 标识符

`data.id`

Work ID，以 `sesn-` 开头。

**state** `string`  |  当前状态

`data.state`

Work 当前状态：`queued` 为已入队，`starting` 为启动中，`active` 为执行中，`stopping` 为停止中，`stopped` 为已停止。

**type** `string`  |  对象类型

`data.type`

类型标识，固定为 `work`。

**updated_at** `string`  |  更新时间

`data.updated_at`

Work 最近一次状态迁移的时间，格式为 RFC 3339。

**acknowledged_at** `string`  |  认领时间

`data.acknowledged_at`

Work 被 Worker 成功认领的时间，格式为 RFC 3339；尚未认领时不返回该字段。

**latest_heartbeat_at** `string`  |  最近心跳时间

`data.latest_heartbeat_at`

服务端最近一次接受 Work 心跳的时间，格式为 RFC 3339；尚未收到心跳时不返回该字段。

**started_at** `string`  |  开始时间

`data.started_at`

Work 开始执行的时间，格式为 RFC 3339；尚未开始执行时不返回该字段。

**stop_reason** `string`  |  停止原因

`data.stop_reason`

Work 最近一次停止的原因。仅当 Work 进入 `stopped` 状态后返回；历史停止记录未保存原因时按 `others` 处理。

* `lease_expired`：心跳租约到期。

* `worker_abnormal`：Worker 发生异常。

* `user_cancelled`：任务由用户取消。

* `admin_stopped`：任务由管理员停止。

* `completed`：Worker 已正常完成执行。

* `others`：其他停止原因。

**stop_requested_at** `string`  |  停止请求时间

`data.stop_requested_at`

服务端收到 Work 停止请求的时间，格式为 RFC 3339；尚未收到停止请求时不返回该字段。

**stopped_at** `string`  |  停止时间

`data.stopped_at`

Work 进入 `stopped` 状态的时间，格式为 RFC 3339；尚未停止时不返回该字段。

**tags** `object[]`  |  资源标签

`data.tags`

与当前 Work 关联的资源标签列表。

**key** `string`  |  标签键

`data.tags.key`

资源标签的键，用于标识当前 Work 关联的标签。

**value** `string`  |  标签值

`data.tags.value`

资源标签的值，用于描述当前 Work 在该标签键下的取值；未设置值时不返回该字段。

**next_page** `string`  |  下一页标识

服务端生成的下一页标识。返回该字段表示还有更多结果；不返回表示已到最后一页。

> **说明**

> 将该值原样传入下一次请求的 `page` 参数。

---

<a id="doc-2650668"></a>

## Environments / 自建 Worker / 查询 Work 详情

> 来源：[https://docs.volcengine.com/docs/82379/2650668?lang=zh](https://docs.volcengine.com/docs/82379/2650668?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/environments/{environment_id}/work/{work_id}`

查询指定 Work 的详细信息，包括当前状态、关联的 Session、资源标签和生命周期时间。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**environment_id** `string` `必选`  |  环境 ID

要操作的 Environment ID，以 `env-` 开头。填写创建环境或查询环境列表接口取得的 ID。

**work_id** `string` `必选`  |  Work 标识符

要查询的 Work 唯一标识，取自拉取 Work 接口或查询 Work 列表接口响应中的 `id`，以 `sesn-` 开头。

## 响应参数

**created_at** `string`  |  创建时间

服务端创建 Work 时记录的时间，格式为 RFC 3339。

**data** `object`  |  载荷

Work 对应的 Session 信息。

**id** `string`  |  Session ID

`data.id`

Work 对应的 Session ID，可用于调用 Session 相关接口。

**type** `string`  |  类型

`data.type`

当前固定为 `session`，表示 `data.id` 指向一个 Session。

**environment_id** `string`  |  环境 ID

Work 所属的环境 ID，以 `env-` 开头。

**id** `string`  |  Work 标识符

Work ID，以 `sesn-` 开头。

**state** `string`  |  当前状态

Work 当前状态：`queued` 表示已入队，`starting` 表示启动中，`active` 表示执行中，`stopping` 表示停止中，`stopped` 表示已停止。

**type** `string`  |  对象类型

类型标识，固定为 `work`。

**updated_at** `string`  |  更新时间

Work 最近一次状态迁移的时间，格式为 RFC 3339。

**acknowledged_at** `string`  |  认领时间

Work 被 Worker 成功认领的时间，格式为 RFC 3339；Work 尚未被认领时不返回该字段。

**latest_heartbeat_at** `string`  |  最近心跳时间

服务端最近一次收到 Work 心跳的时间，格式为 RFC 3339；尚未收到心跳时不返回该字段。

**started_at** `string`  |  开始时间

Work 开始执行的时间，格式为 RFC 3339；尚未开始执行时不返回该字段。

**stop_reason** `string`  |  停止原因

Work 最近一次停止的原因。仅当 Work 进入 `stopped` 状态后返回；历史停止记录未保存原因时按 `others` 处理。

* `lease_expired`：心跳租约到期。

* `worker_abnormal`：Worker 发生异常。

* `user_cancelled`：任务由用户取消。

* `admin_stopped`：任务由管理员停止。

* `completed`：Worker 已正常完成执行。

* `others`：其他停止原因。

**stop_requested_at** `string`  |  停止请求时间

服务端首次处理停止 Work 请求的时间，格式为 RFC 3339。以下任一情况不返回该字段：未调用停止 Work 接口；Work 因心跳租约超时停止。

**stopped_at** `string`  |  停止时间

Work 进入 `stopped` 状态的时间，格式为 RFC 3339；尚未停止时不返回该字段。

**tags** `object[]`  |  资源标签

与当前 Work 关联的资源标签列表。

**key** `string`  |  标签键

`tags.key`

资源标签的键，用于标识当前 Work 关联的标签。

**value** `string`  |  标签值

`tags.value`

资源标签的值，用于描述当前 Work 在该标签键下的取值；未设置值时不返回该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询 Work 详情\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/environments/<ENVIRONMENT_ID>/work/<WORK_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"active\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:30:05Z\\\",\\n  \\\"acknowledged_at\\\": \\\"2026-10-19T08:30:02Z\\\",\\n  \\\"started_at\\\": \\\"2026-10-19T08:30:05Z\\\",\\n  \\\"latest_heartbeat_at\\\": \\\"2026-10-19T08:30:35Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"mhkxc2VF\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"arkruntime\",\"packageVersion\":\"\"}],\"value\":[1,2]}},\"inputCode\":\"import json\\nimport os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nresult = client.get(\\n    \\\"/environments/<ENVIRONMENT_ID>/work/<WORK_ID>\\\",\\n    cast_to=object,\\n)\\nprint(json.dumps(result, ensure_ascii=False, indent=2))\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"active\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:30:05Z\\\",\\n  \\\"acknowledged_at\\\": \\\"2026-10-19T08:30:02Z\\\",\\n  \\\"started_at\\\": \\\"2026-10-19T08:30:05Z\\\",\\n  \\\"latest_heartbeat_at\\\": \\\"2026-10-19T08:30:35Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"xb6eWqSq\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"github.com/volcengine/ark-runtime-go\",\"packageVersion\":\"v0.8.0\"}],\"value\":[1,2]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"encoding/json\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"net/http\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime/model\\\"\\n)\\n\\ntype jsonResponse struct {\\n\\tmodel.HttpHeader\\n\\tvalue map[string]interface{}\\n}\\n\\nfunc (response *jsonResponse) UnmarshalJSON(data []byte) error {\\n\\treturn json.Unmarshal(data, &response.value)\\n}\\n\\nfunc main() {\\n\\tclient := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n\\t\\tarkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\tresponse := &jsonResponse{}\\n\\terr := client.Do(\\n\\t\\tcontext.Background(),\\n\\t\\thttp.MethodGet,\\n\\t\\t\\\"https://ark.cn-beijing.volces.com/api/v3/environments/<ENVIRONMENT_ID>/work/<WORK_ID>\\\",\\n\\t\\t\\\"\\\",\\n\\t\\t\\\"\\\",\\n\\t\\tresponse,\\n\\t)\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\n\\toutput, err := json.MarshalIndent(response.value, \\\"\\\", \\\"  \\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(string(output))\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<WORK_ID>\\\",\\n  \\\"environment_id\\\": \\\"<ENVIRONMENT_ID>\\\",\\n  \\\"state\\\": \\\"active\\\",\\n  \\\"type\\\": \\\"work\\\",\\n  \\\"data\\\": {\\n    \\\"id\\\": \\\"<SESSION_ID>\\\",\\n    \\\"type\\\": \\\"session\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-10-19T08:30:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-19T08:30:05Z\\\",\\n  \\\"acknowledged_at\\\": \\\"2026-10-19T08:30:02Z\\\",\\n  \\\"started_at\\\": \\\"2026-10-19T08:30:05Z\\\",\\n  \\\"latest_heartbeat_at\\\": \\\"2026-10-19T08:30:35Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"uWtQeCZr\"}],\"key\":\"Ot8YUtdR\"}]}"} />);
```

---

<a id="doc-2555932"></a>

## Sessions / 创建会话

> 来源：[https://docs.volcengine.com/docs/82379/2555932?lang=zh](https://docs.volcengine.com/docs/82379/2555932?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sessions`

创建会话并绑定指定的智能体与环境。创建时可引用已有资源、为本次会话覆写部分配置，或内联创建新的 Agent 和 Environment。创建成功后，可使用返回的会话 ID 发送事件、查询状态、升级配置、归档或删除会话。已归档的智能体和 Environment 不能用于创建新会话。

可引用已创建的智能体和 Environment，也可在请求中内联创建新的 Agent 和 Environment。挂载文件、记忆库或凭证时，仍需先创建对应资源并取得其 ID。如需在创建会话的同时提交首批任务，传入 `initial_events`；服务端会在会话创建后按顺序投递事件并启动智能体循环。

选择资源输入方式时：

* **引用已有智能体和环境**：已有可复用的 Agent 或 Environment，直接传入 ID，适用于常规创建。

* **引用并覆写已有智能体和环境**：单次任务需要不同的模型、系统提示词、工具或环境配置，但不想修改原资源，传入 `agent_with_overrides` 或 `environment` 覆写对象。

* **内联创建智能体和环境**：账号下还没有可复用的智能体和环境，或需要随会话创建可长期复用的智能体和环境，可在创建会话时传入 `agent` 和 `environment` 的创建配置。

根据目标选择接口：

* 需要新会话或更换绑定的智能体、环境时，使用本接口。

* **只修改标题或标签**：使用 [更新会话标题和标签](https://ark.volcengine.com/region:cn-beijing/docs/update-session-api)。

* **保留同一会话并刷新配置**：使用 [升级会话](https://ark.volcengine.com/region:cn-beijing/docs/upgrade-session-api)。

单个智能体默认最多可同时拥有 10000 个活跃会话（活跃状态指非 `archived`、`terminated` 状态）；达到配额时，创建会话接口返回 HTTP 429 `SessionQuotaExceeded`。实际配额可能因账号配置而不同。

> **说明**

* > `resources` 中可通过 `file_id` 挂载 Files API 已上传的文件，`purpose` 为 `agent` 或 `user_data` 的文件均可使用；文件能否直接进入模型上下文，由后续 `user.message` 内容块和模型能力决定。

* > 传入 `agent_with_overrides` 对象可在本次会话中临时调整所引用 Agent 的模型、系统提示词、工具、MCP 服务、技能或多智能体协作配置。覆写不会创建新的 Agent 版本。

* > 传入 `environment` 覆写对象可在本次会话中临时调整所引用 Environment 的部分运行配置。覆写不会修改原 Environment，也不影响其他会话。

* > 直接在 `agent` 中填写 `name` 和 `model`，并在 `environment` 中填写 `name` 和 `config` 时，服务端会先创建新的 Agent 和 Environment，再使用这些资源创建会话。响应通过 `created_resources` 返回新资源 ID。

* > 传入非空 `initial_events` 时，会话创建后立即投递事件并启动智能体循环，创建响应可能为 `running`；省略或传入空数组时以 `idle` 创建。

> **内联创建与失败处理**

* > 内联创建会先完成参数、权限、配额和 `initial_events` 校验，再创建 Agent、Environment 和 Session；校验失败时不会创建任何资源。

* > 创建过程中失败时，服务端会清理本次请求已创建的资源，不会将其作为成功创建的资源返回。

* > 非空 `initial_events` 已受理并启动智能体循环后，后续运行失败不会删除已创建的 Agent、Environment 和 Session。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Body 参数

**sandbox** `object`  |  独立沙箱绑定

将本会话绑定到已有的独立沙箱实例，后续请求只校验同一 `sandbox_id`。指定 `sandbox` 时，不能再同时传入 `environment` 或 `environment_id`；同时传入时，服务端返回 400 `InvalidParameter`。

绑定实例后，`resources` 仍可传入 `file` 和 `memory_store` 类型的资源；不能传入 TOS 类型，TOS 挂载在创建沙箱实例时通过 `config_overrides.mounts` 配置。

Session 不拥有沙箱实例的私有挂载或生命周期。绑定的独立沙箱实例不因 Session 归档暂停或删除。

**sandbox_id** `string` `必选`  |  沙箱实例 ID

`sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。

**agent** `string / object` `必选`  |  智能体标识

指定会话使用的智能体。根据资源来源选择传参方式：

* **引用已有 Agent**：直接传入智能体 ID；需要固定版本时，传入智能体引用对象并设置 `id` 和 `version`。适用于已有可复用 Agent 的常规创建。

* **引用并覆写已有 Agent**：传入 `agent_with_overrides` 对象，临时调整本次会话的模型、系统提示词、工具、MCP 服务或技能。适用于单次任务需要不同配置、但不想修改基础 Agent 的场景。覆写仅写入会话的智能体快照，不修改基础 Agent。

* **内联创建 Agent**：传入包含 `name` 和 `model` 的创建对象。适用于账号下还没有可复用 Agent，或需要随会话创建可长期复用的标准 Agent 的场景。

内联创建对象不得同时包含 `id`、`version`、`agent_id`、`agent_version` 或任何 `type` 字段；混用时请求会失败，具体错误码以服务端返回为准。内联创建的 Agent 与独立创建的 Agent 具有相同能力，可在 Agent 列表中查询，也可用于创建其他会话；删除本会话不会删除该 Agent。

智能体 ID `string`

直接传入智能体 ID，会话启动时使用该智能体的最新版本。

智能体引用 `object`

智能体引用对象。通过 `id` 指定智能体，通过 `version` 指定会话使用的智能体版本；省略 `version` 时使用最新版本。

**id** `string` `必选`  |  智能体 ID

`agent.id`

要用于创建会话的智能体 ID。

**type** `string` `必选`  |  引用类型

`agent.type`

引用类型，固定为 `agent`

**version** `integer`  |  版本号

`agent.version`

智能体版本号；省略时使用最新版本

内联创建 Agent `object`

创建会话时同时创建新的 Agent。内联创建使用创建智能体的参数结构，当前公开 `name`、`model`、`system`、`description`、`display_name`、`metadata`、`tags`、`tools`、`mcp_servers`、`skills`、`base_agent`、`context_management`、`multiagent` 和 `scene`；`name` 和 `model` 必填。更多字段参见创建智能体 API。

**model** `object` `必选`  |  模型配置

`agent.model`

新 Agent 使用的模型。

**id** `string` `必选`  |  模型 ID

`agent.model.id`

新 Agent 使用的模型 ID 或推理接入点 ID。

**name** `string` `必选`  |  Agent 名称

`agent.name`

新 Agent 的名称，用于识别和管理该资源。

**base_agent** `string` `默认值 ark_agent_preview`  |  基础 Agent 类型

`agent.base_agent`

新 Agent 的基础类型。

* `ark_agent_preview`：创建通用 Agent。

* `ultra_vision_agent_preview`：创建 Seedance Managed Agent。

该字段在创建后不能修改。

**context_management** `object[]`  |  上下文管理

`agent.context_management`

配置新 Agent 的自定义上下文管理策略，最多传入一项。

省略、传 `null` 或 `[]` 时不保存自定义策略，由运行时使用默认行为，不表示关闭自动压缩。

**type** `string` `必选`  |  策略类型

`agent.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.context_management.compact_threshold`

用户配置的自动压缩触发阈值，单位为 token。省略或传 `null` 时不保存自定义阈值，由运行时使用默认行为。

**最小值**：`50000`

**instructions** `string`  |  摘要指令

`agent.context_management.instructions`

生成压缩摘要时使用的自定义指令。省略、传 `null` 或空字符串时不保存自定义指令；非空值不能仅包含空白字符。

**description** `string`  |  Agent 描述

`agent.description`

新 Agent 的描述，说明其用途和能力。

**display_name** `string`  |  展示名称

`agent.display_name`

新 Agent 的展示名称，最多 256 个字符。

**mcp_servers** `object[]`  |  MCP 服务配置

`agent.mcp_servers`

新 Agent 使用的 MCP 服务列表，最多 20 项。

**type** `string` `必选`  |  接入方式

`agent.mcp_servers.type`

MCP 服务的接入方式。

取值固定为 `url`。

**url** `string` `必选`  |  服务地址

`agent.mcp_servers.url`

MCP 服务的访问地址。同一智能体内不能配置重复的 MCP 服务地址。

**name** `string`  |  MCP 服务名称

`agent.mcp_servers.name`

MCP 服务名称，最长 255 个字符，用于在当前 Agent 中识别该服务；配置 MCP 工具集时，`tools[].mcp_server_name` 必须填写此名称。

* 省略名称或名称不符合命名规则时，服务端根据 `url` 生成名称。

* 服务端会将符合命名规则的名称转换为小写。

* 多个名称冲突时，服务端为后续名称添加数字后缀。

**metadata** `object`  |  自定义元数据

`agent.metadata`

新 Agent 的自定义元数据，键值对形式，最多支持 16 个键；key 长度不超过 64 字符，value 长度不超过 512 字符。

**multiagent** `object`  |  多智能体配置

`agent.multiagent`

新 Agent 的多智能体协作配置，最多支持 20 个子智能体。

**type** `string` `必选`  |  协作模式

`agent.multiagent.type`

多智能体协作模式：

* `multiagent_20261001`：使用 `subagents` 配置预定义 Agent、Self（`type` 为 `self`）和 Inline Agent。

* `coordinator`：使用 `agents` 配置预定义 Agent 或 Self（`type` 为 `self`）；预定义 Agent 按叶子 Agent 处理。

**agents** `object[]`  |  子智能体列表

`agent.multiagent.agents`

`coordinator` 使用该字段配置子智能体列表，支持预定义 Agent 和 Self，最多 20 项。`multiagent_20261001` 不使用该字段，此时必须省略或传空数组。

**type** `string` `必选`  |  子智能体来源

`agent.multiagent.agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不填写 `id` 和 `version`。

**id** `string`  |  智能体 ID

`agent.multiagent.agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`agent.multiagent.agents.version`

被引用智能体的版本号。

**subagents** `object`  |  Subagent 配置

`agent.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，使用该字段配置 Subagent。`type` 为 `coordinator` 时省略。

**type** `string` `必选`  |  Subagent 开关

`agent.multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。`enabled` 表示允许，`disabled` 表示关闭。

**inline_agents** `object`  |  Inline Agent 配置

`agent.multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。省略时由服务端使用当前默认策略。

**type** `string` `必选`  |  Inline Agent 开关

`agent.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`agent.multiagent.subagents.predefined_agents`

预定义 Agent 和 Self 列表，最多 20 项。省略或传空数组表示不配置预定义成员。

**type** `string` `必选`  |  子智能体来源

`agent.multiagent.subagents.predefined_agents.type`

子智能体的来源。`agent` 表示引用已存在的 Agent；`self` 表示复用拥有当前成员列表的智能体配置，但不继承其成员列表。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不填写 `id` 和 `version`。

**id** `string`  |  智能体 ID

`agent.multiagent.subagents.predefined_agents.id`

被引用智能体的 ID。

**version** `integer`  |  智能体版本

`agent.multiagent.subagents.predefined_agents.version`

被引用智能体的版本号。

**scene** `string` `默认值 default`  |  场景标记

`agent.scene`

新 Agent 所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

省略时视为 `default`；传入其他值会被拒绝。

**skills** `object[]`  |  技能配置

`agent.skills`

绑定到新 Agent 的技能列表，最多支持 50 个技能。未指定技能版本时，使用该技能的最新版本。

**skill_id** `string` `必选`  |  技能 ID

`agent.skills.skill_id`

要绑定到智能体的技能 ID。

**type** `string` `必选`  |  技能来源

`agent.skills.type`

技能来源。

* `ark`：方舟预置技能。

* `skill_hub`：来自 SkillHub 的公共技能。

* `custom`：当前账号通过 Skills API 创建的自定义技能。

**version** `string`  |  技能版本

`agent.skills.version`

要绑定的技能版本号。省略时使用该技能的最新版本。

**system** `string`  |  系统提示词

`agent.system`

新 Agent 使用的系统提示词。

**tags** `object[]`  |  标签列表

`agent.tags`

新 Agent 的标签列表，最多 50 项；同一请求中的标签键不能重复。

**key** `string` `必选`  |  标签键

`agent.tags.key`

标签键，用于分类和检索。必填，最长 128 个字符；支持字母、数字、空格及 `_ . : / = + - @`。

**value** `string`  |  标签值

`agent.tags.value`

用于记录该标签分类的具体内容。

**tools** `object[]`  |  工具配置

`agent.tools`

新 Agent 使用的工具列表，最多支持 128 个工具。

> **说明**

> 省略 `tools` 时，服务端为新 Agent 启用默认工具集 `agent_toolset_20260701`；传入 `[]` 时不启用任何工具。

**type** `string` `必选`  |  工具类型

`agent.tools.type`

工具类型。

* `agent_toolset_20260916`：使用方舟内置的 `bash`、`edit`、`read`、`write`、`glob`、`grep`、`web_fetch` 和 `web_search` 工具。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：使用指定 MCP 服务提供的工具。

* `custom`：使用由客户端执行的自定义工具。

   可选值：`agent_toolset_20260401`、`agent_toolset_20260701`、`agent_toolset_20260916`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置列表

`agent.tools.configs`

按工具名称设置工具的启用状态和权限策略。

**name** `string` `必选`  |  工具名称

`agent.tools.configs.name`

工具配置对应的工具名称。

**enabled** `boolean`  |  是否启用

`agent.tools.configs.enabled`

是否启用此工具。

**models** `object[]`  |  工具模型列表

`agent.tools.configs.models`

图片生成或视频生成工具使用的模型 ID 或推理接入点 ID 列表。

> **说明**

> 最多填写 10 项，且同一工具配置内的模型 ID 或推理接入点 ID 不能重复。配置多项时，必须且只能将一项的 `default` 设置为 `true`。

**id** `string` `必选`  |  模型或接入点 ID

`agent.tools.configs.models.id`

图片生成或视频生成工具调用的模型 ID 或推理接入点 ID。

**default** `boolean` `默认值 false`  |  是否为默认模型

`agent.tools.configs.models.default`

是否作为该工具的默认模型。配置多个模型或推理接入点时，必须且只能将一项设置为 `true`。

**permission_policy** `object`  |  权限策略

`agent.tools.configs.permission_policy`

该工具使用的权限策略。

**type** `string` `必选`  |  策略类型

`agent.tools.configs.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**default_config** `object`  |  默认工具配置

`agent.tools.default_config`

未在 `configs` 中单独配置的工具所使用的默认启用状态和权限策略。

**enabled** `boolean`  |  是否启用

`agent.tools.default_config.enabled`

是否默认启用未在 `configs` 中单独配置的工具。

* `true`：表示默认启用。

* `false`：表示默认禁用。

**permission_policy** `object`  |  权限策略

`agent.tools.default_config.permission_policy`

未在 `configs` 中单独配置的工具所使用的默认权限策略。

**type** `string` `必选`  |  策略类型

`agent.tools.default_config.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**description** `string`  |  自定义工具描述

`agent.tools.description`

说明自定义工具的功能和适用场景，供模型判断何时调用该工具。

> **说明**

> `type` 为 `custom` 时必填，长度为 1～10000 个字符。

**input_schema** `object`  |  输入参数定义

`agent.tools.input_schema`

定义自定义工具的输入参数及其约束。

> **注意**

* > 创建 Agent 时，服务端会确认 `input_schema.type` 为 `object`，并确认 `input_schema.properties` 是 JSON 对象，但不会逐项检查其中的属性定义。

* > 运行 Session 时，服务端会检查完整的 `input_schema` 是否为合法 JSON Schema。创建 Agent 成功不代表该 Schema 一定可以正常运行。

* > 模型生成的工具调用参数只会校验是否为合法 JSON。执行自定义工具前，你的应用应按 `input_schema` 再次校验参数。

**properties** `object`  |  参数属性定义

`agent.tools.input_schema.properties`

自定义工具输入参数的 JSON Schema `properties` 对象。键为参数名，值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.tools.input_schema.required`

自定义工具输入中必填的参数名称列表。列表中的每个名称必须与 `properties` 中定义的参数名称一致。

**type** `string` `默认值 object`  |  Schema 类型

`agent.tools.input_schema.type`

指定 JSON Schema 的顶层类型，仅支持 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.tools.mcp_server_name`

MCP 工具所属的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.tools.name`

自定义工具的名称。

> **说明**

> `type` 为 `custom` 时必填。长度为 1～128 个字符，只能包含字母、数字、下划线和连字符，且同一 Agent 内的自定义工具名称不能重复。

智能体配置覆写 `object`

智能体配置覆写对象。以 `id` 指定的智能体版本为基础，覆写仅影响本次会话，不会创建新版本或修改基础 Agent。

* 省略字段时，沿用基础 Agent 的对应配置。

* 传入 `system` 时，替换本次会话中的系统提示词。

* 传入 `model` 时，仅覆写其中已提供的子字段；省略的模型子字段沿用基础 Agent 的配置。

* `tools`、`mcp_servers` 或 `skills` 传入 `[]` 时清空对应列表，传入非空数组时整体替换，不与基础配置合并。

* 传入 `multiagent` 时，整体替换多智能体协作配置；其中 `agents` 传入 `[]` 时清空子智能体列表。

**id** `string` `必选`  |  智能体 ID

`agent.id`

基础智能体 ID。缺失或为空时返回 HTTP 400 `MissingParameter`。

**type** `string` `必选`  |  覆写类型

`agent.type`

覆写类型，固定为 `agent_with_overrides`

**context_management** `object[]`  |  上下文管理覆写

`agent.context_management`

仅对本次会话保存的自定义上下文管理策略，最多传入一项。

* **省略或传 ** **`null`**：沿用基础智能体版本的配置。

* **传 **  **`[]`** ：清除自定义策略并改用运行时默认行为，不表示关闭自动压缩。

* **传入一项**：整体替换基础智能体版本的配置。

**type** `string` `必选`  |  策略类型

`agent.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.context_management.compact_threshold`

用户配置的自动压缩触发阈值，单位为 token。省略或传 `null` 时不保存自定义阈值，由运行时使用默认行为。

**最小值**：`50000`

**instructions** `string`  |  摘要指令

`agent.context_management.instructions`

生成压缩摘要时使用的自定义指令。省略、传 `null` 或空字符串时不保存自定义指令；非空值不能仅包含空白字符。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.mcp_servers`

本次会话使用的 MCP 服务列表。省略时保留原配置，传入 `[]` 时清空，传入非空数组时整体替换。

**type** `string` `必选`  |  接入方式

`agent.mcp_servers.type`

MCP 服务的接入方式。

取值固定为 `url`。

**url** `string` `必选`  |  服务地址

`agent.mcp_servers.url`

MCP 服务的访问地址。同一智能体内不能配置重复的 MCP 服务地址。

**name** `string`  |  MCP 服务名称

`agent.mcp_servers.name`

MCP 服务名称，最长 255 个字符，用于在当前 Agent 中识别该服务；配置 MCP 工具集时，`tools[].mcp_server_name` 必须填写此名称。

* 省略名称或名称不符合命名规则时，服务端根据 `url` 生成名称。

* 服务端会将符合命名规则的名称转换为小写。

* 多个名称冲突时，服务端为后续名称添加数字后缀。

**model** `object`  |  模型运行参数覆写

`agent.model`

仅对本次会话生效的模型配置。支持设置 `id`、`speed`、`service_tier`、`thinking` 和 `reasoning_effort`；省略子字段时沿用基础智能体的对应配置。

**id** `string`  |  模型 ID 覆写

`agent.model.id`

本次会话使用的模型 ID。省略时沿用基础智能体的模型；指定时仅影响本次会话，不修改基础智能体。

模型必须已在当前项目中开通，并支持用于智能体。模型 ID 无效或不支持用于智能体时返回 HTTP 400；模型未开通时返回 HTTP 403 `ModelNotOpen`。

**reasoning_effort** `string`  |  推理投入档位

`agent.model.reasoning_effort`

推理投入档位。省略时沿用基础智能体的配置；传空字符串时使用当前模型的默认配置。

传入不支持的取值时返回 HTTP 400 `InvalidParameter`。各模型支持的取值和默认值，请参见 [模型支持的参数列表](https://ark.volcengine.com/region:cn-beijing/docs/model-parameter-support) 。取值：`none` / `minimal` / `low` / `medium` / `high` / `xhigh` / `max`。

**service_tier** `string`  |  推理服务档位

`agent.model.service_tier`

推理服务档位。省略时沿用基础智能体的配置；传空字符串时使用当前模型的默认配置。

传入不支持的取值时返回 HTTP 400 `InvalidParameter`。各模型支持的取值和默认值，请参见 [模型支持的参数列表](https://ark.volcengine.com/region:cn-beijing/docs/model-parameter-support) 。取值：`auto` / `default` / `fast`。

**speed** `string`  |  推理速度

`agent.model.speed`

模型推理速度档位。省略时沿用基础智能体的配置；传空字符串时使用模型服务的默认配置。

并非所有模型都支持 `fast`，传入不支持的取值时返回 HTTP 400 `InvalidParameter`。取值：`standard` / `fast`。

**thinking** `string`  |  思考模式

`agent.model.thinking`

思考模式。`auto` 表示由模型判断是否启用思考；省略时沿用基础智能体的配置；传空字符串时使用当前模型的默认配置。

传入不支持的取值时返回 HTTP 400 `InvalidParameter`。各模型支持的取值和默认值，请参见 [模型支持的参数列表](https://ark.volcengine.com/region:cn-beijing/docs/model-parameter-support) 。取值：`enabled` / `disabled` / `auto`。

**multiagent** `object`  |  多智能体配置

`agent.multiagent`

本次会话使用的多智能体协作配置。省略时保留基础 Agent 的配置；提供时整体替换，`agents` 传入 `[]` 时清空子智能体列表。

**type** `string` `必选`  |  协作模式

`agent.multiagent.type`

多智能体协作模式。`multiagent_20261001` 使用 `subagents`；`coordinator` 使用 `agents`。

**agents** `object[]`  |  子智能体列表

`agent.multiagent.agents`

当 `type` 为 `coordinator` 时，使用该子智能体列表配置预定义 Agent 和 Self，最多 20 项。传入 `[]` 时清空基础 Agent 的 `agents` 成员列表。

**type** `string` `必选`  |  子智能体来源

`agent.multiagent.agents.type`

子智能体来源。`agent` 表示引用当前账号和项目中的已有 Agent；`self` 表示复用当前主 Agent 的配置。两种来源都可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不填写 `id` 和 `version`。

**id** `string`  |  子智能体 ID

`agent.multiagent.agents.id`

子智能体 ID。当 `type` 为 `agent` 时必填；当 `type` 为 `self` 时省略。

**version** `integer`  |  子智能体版本

`agent.multiagent.agents.version`

子智能体版本号，仅当 `type` 为 `agent` 时生效。省略时使用该子智能体的最新版本。

**subagents** `object`  |  Subagent 配置

`agent.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，使用该字段配置 Subagent。

**type** `string` `必选`  |  Subagent 开关

`agent.multiagent.subagents.type`

是否允许创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`agent.multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string` `必选`  |  Inline Agent 开关

`agent.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`agent.multiagent.subagents.predefined_agents`

预定义 Agent 和 Self 列表，最多 20 项。

* 被引用 Agent 使用 `multiagent_20261001` 时，可以在 Session 深度限制内继续冻结其下级成员。

* 被引用 Agent 使用 `coordinator` 时，按叶子成员处理。

**type** `string` `必选`  |  子智能体来源

`agent.multiagent.subagents.predefined_agents.type`

子智能体来源。`agent` 表示引用当前账号和项目中的已有 Agent；`self` 表示复用当前主 Agent 的配置。两种来源都可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不填写 `id` 和 `version`。

**id** `string`  |  子智能体 ID

`agent.multiagent.subagents.predefined_agents.id`

子智能体 ID。当 `type` 为 `agent` 时必填；当 `type` 为 `self` 时省略。

**version** `integer`  |  子智能体版本

`agent.multiagent.subagents.predefined_agents.version`

子智能体版本号，仅当 `type` 为 `agent` 时生效。省略时使用该子智能体的最新版本。

**skills** `object[]`  |  技能列表

`agent.skills`

本次会话使用的技能列表。省略时保留原配置，传入 `[]` 时清空，传入非空数组时整体替换。

**skill_id** `string` `必选`  |  技能 ID

`agent.skills.skill_id`

要绑定到智能体的技能 ID。

**type** `string` `必选`  |  技能来源

`agent.skills.type`

技能来源。

* `ark`：方舟预置技能。

* `skill_hub`：来自 SkillHub 的公共技能。

* `custom`：当前账号通过 Skills API 创建的自定义技能。

**version** `string`  |  技能版本

`agent.skills.version`

要绑定的技能版本号。省略时使用该技能的最新版本。

**system** `string`  |  系统提示词覆写

`agent.system`

本次会话使用的系统提示词。省略时沿用基础智能体的配置。

**tools** `object[]`  |  工具列表

`agent.tools`

本次会话使用的工具列表。省略时保留原配置，传入 `[]` 时清空，传入非空数组时整体替换。

**type** `string` `必选`  |  工具类型

`agent.tools.type`

工具类型。

* `agent_toolset_20260916`：使用方舟内置的 `bash`、`edit`、`read`、`write`、`glob`、`grep`、`web_fetch` 和 `web_search` 工具。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：使用指定 MCP 服务提供的工具。

* `custom`：使用由客户端执行的自定义工具。

   可选值：`agent_toolset_20260401`、`agent_toolset_20260701`、`agent_toolset_20260916`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置列表

`agent.tools.configs`

按工具名称设置工具的启用状态和权限策略。

**name** `string` `必选`  |  工具名称

`agent.tools.configs.name`

工具配置对应的工具名称。

**enabled** `boolean`  |  是否启用

`agent.tools.configs.enabled`

是否启用此工具。

**models** `object[]`  |  工具模型列表

`agent.tools.configs.models`

图片生成或视频生成工具使用的模型 ID 或推理接入点 ID 列表。

> **说明**

> 最多填写 10 项，且同一工具配置内的模型 ID 或推理接入点 ID 不能重复。配置多项时，必须且只能将一项的 `default` 设置为 `true`。

**id** `string` `必选`  |  模型或接入点 ID

`agent.tools.configs.models.id`

图片生成或视频生成工具调用的模型 ID 或推理接入点 ID。

**default** `boolean` `默认值 false`  |  是否为默认模型

`agent.tools.configs.models.default`

是否作为该工具的默认模型。配置多个模型或推理接入点时，必须且只能将一项设置为 `true`。

**permission_policy** `object`  |  权限策略

`agent.tools.configs.permission_policy`

该工具使用的权限策略。

**type** `string` `必选`  |  策略类型

`agent.tools.configs.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**default_config** `object`  |  默认工具配置

`agent.tools.default_config`

未在 `configs` 中单独配置的工具所使用的默认启用状态和权限策略。

**enabled** `boolean`  |  是否启用

`agent.tools.default_config.enabled`

是否默认启用未在 `configs` 中单独配置的工具。

* `true`：表示默认启用。

* `false`：表示默认禁用。

**permission_policy** `object`  |  权限策略

`agent.tools.default_config.permission_policy`

未在 `configs` 中单独配置的工具所使用的默认权限策略。

**type** `string` `必选`  |  策略类型

`agent.tools.default_config.permission_policy.type`

工具调用许可策略。

* `always_allow`：表示总是允许调用。

* `always_ask`：表示每次使用前需要确认。

**description** `string`  |  自定义工具描述

`agent.tools.description`

说明自定义工具的功能和适用场景，供模型判断何时调用该工具。

> **说明**

> `type` 为 `custom` 时必填，长度为 1～10000 个字符。

**input_schema** `object`  |  输入参数定义

`agent.tools.input_schema`

定义自定义工具的输入参数及其约束。

> **注意**

* > 创建 Agent 时，服务端会确认 `input_schema.type` 为 `object`，并确认 `input_schema.properties` 是 JSON 对象，但不会逐项检查其中的属性定义。

* > 运行 Session 时，服务端会检查完整的 `input_schema` 是否为合法 JSON Schema。创建 Agent 成功不代表该 Schema 一定可以正常运行。

* > 模型生成的工具调用参数只会校验是否为合法 JSON。执行自定义工具前，你的应用应按 `input_schema` 再次校验参数。

**properties** `object`  |  参数属性定义

`agent.tools.input_schema.properties`

自定义工具输入参数的 JSON Schema `properties` 对象。键为参数名，值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.tools.input_schema.required`

自定义工具输入中必填的参数名称列表。列表中的每个名称必须与 `properties` 中定义的参数名称一致。

**type** `string` `默认值 object`  |  Schema 类型

`agent.tools.input_schema.type`

指定 JSON Schema 的顶层类型，仅支持 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.tools.mcp_server_name`

MCP 工具所属的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.tools.name`

自定义工具的名称。

> **说明**

> `type` 为 `custom` 时必填。长度为 1～128 个字符，只能包含字母、数字、下划线和连字符，且同一 Agent 内的自定义工具名称不能重复。

**version** `integer`  |  版本号

`agent.version`

基础智能体版本号。省略时使用最新版本；指定版本时，以该版本保存的配置为基础应用本次覆写。

**environment_id** `string`  |  环境 ID

直接使用已创建的自定义环境或预置环境运行会话时，填写统一目录中的 ID：可以传自定义环境 ID（如 `env-` 开头），也可以传预置环境 ID（如 `env_preset_` 开头）。传入自定义环境 ID 时使用对应环境配置；传入预置环境 ID 时按预置环境解析，并冻结实际版本与配置。需要为本次会话临时调整已开放的运行配置时，改用 `environment`。

**environment** `object`  |  环境覆写

本次会话使用的 Environment。根据资源来源选择传参方式：

* **引用已有 Environment**：通过 `environment_id` 传入已有自定义环境 ID 或预置环境 ID。适用于已有可复用 Environment 的常规创建。

* **引用并覆写已有 Environment**：传入 `environment_with_overrides` 对象，临时调整本次会话的运行配置。适用于单次任务需要不同依赖包、环境变量、初始化脚本或产物存储、但不想修改原 Environment 的场景。覆写仅对本次会话生效。

* **内联创建 Environment**：传入包含 `name` 和 `config` 的创建对象。适用于账号下还没有可复用 Environment，或需要随会话创建可长期复用的标准 Environment 的场景。

> **说明**

> 通过 `id` 指定基础 Environment 时，配置仅对本次会话生效，不修改原 Environment。若同时提供 `environment_id`，两者的环境 ID 必须相同。

> 内联创建 Environment 时，仅传入 `name` 和 `config`，不要传 `type` 字段，也不能同时传入 `environment_id`；违反时请求会失败，具体错误码以服务端返回为准。内联创建的 Environment 与独立创建的 Environment 具有相同能力，可在 Environment 列表中查询，也可用于创建其他会话；删除本会话不会删除该 Environment。

环境配置覆写 `object`

以 `id` 指定的 Environment 为基础，仅调整本次会话使用的环境配置。

**id** `string` `必选`  |  环境 ID

`environment.id`

要作为本次配置覆写基础的 Environment ID。

**type** `string` `必选`  |  对象类型

`environment.type`

Environment 输入方式，固定为 `environment_with_overrides`，表示基于已有 Environment 覆写本次会话的运行配置。

**config** `object`  |  运行配置覆写

`environment.config`

本次会话使用的 Environment 运行配置覆写；省略时沿用原 Environment 的配置。

**type** `string` `必选`  |  环境类型

`environment.config.type`

运行环境类型：`cloud` 表示平台托管的云端运行环境，`self_hosted` 表示用户自托管环境。覆写时必须与基础 Environment 保持一致。

**build_script** `string`  |  构建脚本

`environment.config.build_script`

本次会话使用的构建脚本，在依赖包安装后执行；省略时沿用原配置，传入空字符串可清除。

**env** `object`  |  环境变量

`environment.config.env`

本次 Session 使用的环境变量，以变量名和变量值组成的字符串键值对形式传入。

> **说明**

* > 省略 *env* 时沿用基础 Environment 的环境变量；传入对象时整体替换；传入空对象 `{}` 时清空全部环境变量。

* > 最多包含 64 个键值对，所有键和值合计不超过 32 KiB。键不能为空且不能包含 `=` 或 NUL 字符，值不能包含 NUL 字符。

**packages** `object`  |  依赖包配置

`environment.config.packages`

本次 Session 启动时预装的依赖包。

> **说明**

* > 省略 *packages* 时沿用基础 Environment 的依赖包配置；传入对象时整体替换；传入空对象 `{}` 时清空全部依赖包配置。

* > 每个依赖包名称去除首尾空白后不能为空，不能包含 NUL 字符，也不能以连字符开头。

**apt** `string[]`  |  APT 软件包

`environment.config.packages.apt`

apt 依赖。

**cargo** `string[]`  |  Cargo 包

`environment.config.packages.cargo`

cargo 依赖。

**gem** `string[]`  |  Ruby Gem 包

`environment.config.packages.gem`

gem 依赖。

**go** `string[]`  |  Go 模块

`environment.config.packages.go`

go module 依赖。

**npm** `string[]`  |  npm 包

`environment.config.packages.npm`

npm 依赖。

**pip** `string[]`  |  Python 包

`environment.config.packages.pip`

pip 依赖。

**type** `string`  |  配置类型

`environment.config.packages.type`

固定为 `packages`。

**setup_script** `string`  |  初始化脚本

`environment.config.setup_script`

本次 Session 启动时执行的初始化脚本。

> **说明**

> 省略 *setup_script* 时沿用基础 Environment 的初始化脚本；传入非空字符串时替换原值；传入空字符串 `""` 时清空。

> **注意**

* > 脚本以 Bash 在 `/workspace` 目录中执行，内容不能超过 256 KiB（262144 字节）。超过限制时，脚本不会执行，但 Session 仍可能继续运行。

* > 脚本以非零状态码退出时，退出前已完成的文件写入等操作不会自动回滚，Session 仍可能继续运行。创建后应检查脚本准备的依赖、目录或标记文件，不要只根据 Session 状态判断初始化是否成功。

**spec** `string`  |  运行规格

`environment.config.spec`

本次会话使用的运行规格；省略时沿用基础 Environment 的规格。可选值：`1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`environment.config.template_id`

本次会话使用的逻辑模板 ID。`base` 适用于常规命令行和代码执行任务，`browser` 适用于网页访问、页面解析和浏览器自动化任务；省略时沿用基础 Environment 的模板 ID。

> **说明**

> 环境模板、运行规格和构建脚本属于构建期配置。覆写只在本次会话的环境快照中生效，不会修改基础 Environment。

**tos** `object`  |  产物存储覆写

`environment.config.tos`

会话级产物存储覆写，`tos` 对象整体生效。

省略 `tos` 时保留基础 Environment 的配置；传入 `{}` 时清空配置并使用默认存储；传入非空对象时，必须同时提供 `bucket` 和 `prefix`。

**bucket** `string`  |  TOS 桶

`environment.config.tos.bucket`

用户 TOS 存储桶名称。Bucket 必须与当前方舟 API 接入地域一致，否则请求会被拒绝。

**prefix** `string`  |  对象前缀

`environment.config.tos.prefix`

智能体产物在用户 Bucket 中的存储目录前缀。

内联创建 Environment `object`

创建会话时同时创建新的云托管 Environment。

**config** `object` `必选`  |  Environment 配置

`environment.config`

新 Environment 的云端运行配置。

**networking** `object` `必选`  |  出网策略

`environment.config.networking`

新 Environment 的出网策略。

**type** `string` `必选`  |  出网策略类型

`environment.config.networking.type`

会话当前使用的出网策略。可选值：`unrestricted`、`limited`。

**allow_package_managers** `boolean`  |  允许包管理器

`environment.config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

**allowed_hosts** `string[]`  |  允许的主机

`environment.config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。最多 64 个域名。

**type** `string` `必选`  |  环境类型

`environment.config.type`

新建 Environment 的运行形态，固定为 `cloud`，表示由火山方舟托管的云环境。

**name** `string` `必选`  |  Environment 名称

`environment.name`

新 Environment 的名称，用于在当前项目中识别和管理该资源。

**resources** `object[]`  |  初始资源

会话启动时挂载到运行环境的文件、记忆库或 TOS 目录。指定 `sandbox` 时只支持 `file` 和 `memory_store` 类型，不支持 TOS 类型；TOS 挂载在创建沙箱实例时通过 `config_overrides.mounts` 配置。

> **说明**

> 当会话所用 Environment 的 `config.type` 为 `self_hosted` 时，不能传入 `resources`。

文件资源 `object`

通过 Files API 上传并挂载到会话的文件。

**type** `string` `必选`  |  资源类型

`resources.type`

资源类型，固定为 `file`。

**file_id** `string` `必选`  |  文件 ID

`resources.file_id`

要挂载到会话的文件 ID，通过 Files API 上传文件后获得。

> **说明**

> 同一请求中，`file_id` 和最终生效的 `mount_path` 均相同的文件资源视为重复，不能同时挂载。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

文件在会话运行环境中的挂载路径。省略或传入空值时，使用文件上传时的原始文件名，最终路径为 `/mnt/session/uploads/<filename>`。

> **说明**

> 路径开头的 `/` 会自动移除。路径不得包含 `..`、`.` 路径段、反斜杠、连续的 `//` 或控制字符，也不得以 `/` 结尾。

记忆库资源 `object`

挂载到会话的记忆库。

**type** `string` `必选`  |  资源类型

`resources.type`

资源类型，固定为 `memory_store`。

**memory_store_id** `string` `必选`  |  记忆库 ID

`resources.memory_store_id`

要挂载到会话的记忆库 ID，由创建记忆库接口返回，形如 `memstore-...`。

> **说明**

* > 同一请求中，同一个 `memory_store_id` 只能挂载一次。

* > `memory_store` 类型的资源最多添加 10 项。

**instructions** `string`  |  使用指导

`resources.instructions`

会话使用该记忆库时遵循的指导，最多 4096 个字符。

**access** `string` `默认值 read_write`  |  访问权限

`resources.access`

会话对记忆库的访问权限：

* `read_only`：智能体可以读取记忆库，但不能写入。

* `read_write`：智能体可以读取和写入记忆库。

TOS 资源 `object`

挂载到会话的 TOS 对象目录。

**type** `string` `必选`  |  资源类型

`resources.type`

资源类型，固定为 `tos`。

**tos_bucket** `string` `必选`  |  TOS 存储桶

`resources.tos_bucket`

待挂载目录所在的 TOS 存储桶名称。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

源存储桶所在地域的 Region ID。省略时使用当前服务地域；显式提供时必须与当前服务地域一致。

**tos_key** `string` `必选`  |  TOS 目录前缀

`resources.tos_key`

TOS 中待挂载目录的对象前缀。

> **说明**

* > 前缀必须以 `/` 结尾，不能为 `/` 或以 `/` 开头，也不能包含反斜杠、连续的 `//`、`.` 或 `..` 路径段以及控制字符。

* > 同一请求中，`tos_bucket`、`tos_key` 和 `tos_region` 三项组合相同的 TOS 资源视为重复，不能同时挂载。

**access** `string` `默认值 read_only`  |  访问权限

`resources.access`

会话对 TOS 目录的访问权限：

* `read_only`：智能体可以读取目录内容，但不能修改。

* `read_write`：智能体可以读取和修改目录内容。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

TOS 目录在会话运行环境中的挂载路径。默认值：`/mnt/session/storage`

**tags** `object[]`  |  标签列表

会话关联的标签列表，用于分类检索，最多 20 项。同一请求中的标签键不可重复。

**key** `string` `必选`  |  标签键

`tags.key`

标签键，用于分类和检索。必填，最长 128 个字符；支持字母、数字、空格及 `_ . : / = + - @`。

**value** `string`  |  标签值

`tags.value`

用于记录该标签分类的具体内容。

**title** `string`  |  会话标题

会话标题，便于用户识别和管理，最长 255 个字符

**vault_ids** `string[]`  |  保管库 ID 列表

绑定到会话的保管库 ID 列表

**scene** `string` `默认值 default`  |  会话场景

会话场景标记。

* `default`：普通会话。

* `dreams`：用于 Dream 记忆整理任务的会话。

**initial_events** `object[]`  |  初始事件列表

创建会话时一并发送的初始事件列表，最多 50 条。传入非空列表时，服务端在会话创建后立即按请求顺序投递事件并启动智能体循环，无需再调用发送事件接口。

当前仅支持 `user.message`，事件字段和内容块格式与发送事件接口一致，详见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

> **说明**

> 省略该字段或传入 `[]` 时，会话以 `idle` 状态创建，不会启动智能体循环。创建响应不回显 `initial_events`；需要确认事件是否已持久化时，使用 [获取会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api) 查询。

> 服务端在创建会话前校验全部初始事件。只要有一条不合法，请求就会失败，不会创建 Session，也不会留下事件记录。数量超过 50 条、`type` 不是 `user.message`、事件内容不符合发送事件接口的校验规则，都会导致创建失败。

**type** `string` `必选`  |  事件类型

`initial_events.type`

事件类型，当前仅支持 `user.message`。

## 响应参数

**agent** `object`  |  智能体信息

创建会话时保存的智能体配置快照，包含该会话实际使用的模型、系统提示词、工具、MCP 服务和技能等配置。后续更新智能体不会影响该会话中的快照。

**created_at** `string`  |  创建时间

`agent.created_at`

智能体创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  智能体 ID

`agent.id`

会话当前使用的智能体 ID。

**name** `string`  |  智能体名称

`agent.name`

会话当前使用的智能体名称。

**type** `string`  |  对象类型

`agent.type`

对象类型，固定为 `agent`。

**updated_at** `string`  |  更新时间

`agent.updated_at`

智能体配置最后更新的时间，采用 RFC 3339 格式。

**version** `integer`  |  版本号

`agent.version`

会话当前使用的智能体版本号。

**base_agent** `string`  |  基础智能体类型

`agent.base_agent`

会话当前使用的基础 Agent 类型。

* `ark_agent_preview`：通用 Agent。

* `ultra_vision_agent_preview`：Seedance Managed Agent。

**context_management** `object[]`  |  上下文管理

`agent.context_management`

创建会话时冻结的上下文管理策略。Session 响应会在快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.description`

会话当前使用的智能体说明。

**display_name** `string`  |  显示名称

`agent.display_name`

会话当前使用的智能体显示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.mcp_servers`

会话当前使用的 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**metadata** `object`  |  自定义元数据

`agent.metadata`

创建智能体时设置的自定义键值对，服务端不定义固定子字段。

**model** `object`  |  模型配置

`agent.model`

会话当前使用的模型配置。

**id** `string`  |  模型或接入点 ID

`agent.model.id`

会话当前使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.model.reasoning_effort`

会话当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.model.service_tier`

会话当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.model.speed`

模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.model.thinking`

会话当前使用的思考模式。

**multiagent** `object`  |  多智能体配置

`agent.multiagent`

会话当前使用的多智能体配置。

**type** `string`  |  协作模式

`agent.multiagent.type`

多智能体协作模式。`multiagent_20261001` 使用 `subagents`；`coordinator` 使用 `agents`。

**agents** `object[]`  |  成员智能体

`agent.multiagent.agents`

当 `type` 为 `coordinator` 时，返回会话创建时冻结的成员智能体列表。

**type** `string`  |  引用类型

`agent.multiagent.agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.agents.version`

会话创建时冻结的成员智能体版本号。

**subagents** `object`  |  Subagent 配置

`agent.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回会话创建时冻结的 Subagent 配置。

**type** `string`  |  Subagent 开关

`agent.multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`agent.multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`agent.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`agent.multiagent.subagents.predefined_agents`

会话创建时为 `multiagent_20261001` 冻结的预定义 Agent 和 Self 列表。

* 被引用 Agent 使用 `multiagent_20261001` 时，可以在 Session 深度限制内继续冻结其下级成员。

* 被引用 Agent 使用 `coordinator` 时，按叶子成员处理。

**type** `string`  |  引用类型

`agent.multiagent.subagents.predefined_agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.subagents.predefined_agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.subagents.predefined_agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.subagents.predefined_agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.subagents.predefined_agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.subagents.predefined_agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.subagents.predefined_agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.subagents.predefined_agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.subagents.predefined_agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.subagents.predefined_agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.subagents.predefined_agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.subagents.predefined_agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.subagents.predefined_agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.subagents.predefined_agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.subagents.predefined_agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.subagents.predefined_agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.subagents.predefined_agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.subagents.predefined_agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.subagents.predefined_agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.subagents.predefined_agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.subagents.predefined_agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.subagents.predefined_agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.subagents.predefined_agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.subagents.predefined_agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.subagents.predefined_agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.subagents.predefined_agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.subagents.predefined_agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.subagents.predefined_agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.subagents.predefined_agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.subagents.predefined_agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.subagents.predefined_agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.subagents.predefined_agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.subagents.predefined_agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.subagents.predefined_agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.subagents.predefined_agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.subagents.predefined_agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.subagents.predefined_agents.version`

会话创建时冻结的成员智能体版本号。

**scene** `string`  |  场景标记

`agent.scene`

会话智能体快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  Skill 列表

`agent.skills`

会话当前使用的 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.system`

会话当前使用的系统提示词。

**tools** `object[]`  |  工具列表

`agent.tools`

会话当前使用的工具配置列表。

**type** `string`  |  工具类型

`agent.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.tools.name`

会话创建时冻结的自定义工具名称。

**created_at** `string`  |  创建时间

会话创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  会话 ID

会话唯一标识符，格式为 `sesn-` 开头的字符串

**stats** `object`  |  时长统计

会话的累计运行时长与生命周期总时长。

**active_seconds** `number`  |  累计运行时长

`stats.active_seconds`

会话处于运行状态的累计秒数，与 `usage.active_seconds` 相同。

仅统计已结束的运行区间；当前尚未结束的 `running` 区间暂不计入。

**duration_seconds** `number`  |  会话总时长

`stats.duration_seconds`

会话从创建到当前查询时刻的总时长，单位为秒。会话终止后，返回从创建到终止的时长。

**status** `string`  |  会话状态

会话运行状态。未传 `initial_events` 或传入空数组时，创建成功后初始状态为 `idle`，可继续发送事件。

传入非空 `initial_events` 时，服务端会投递事件并启动智能体循环；响应中的状态取决于事件受理后的状态同步进度，可能为 `running`，也可能仍为 `idle`。`running` 表示任务已受理并启动，不表示任务已经完成。取值：`idle` / `running` / `terminated` / `rescheduling` / `initializing` / `failed` / `upgrading`。

**type** `string`  |  对象类型

对象类型，固定为`session`

**updated_at** `string`  |  更新时间

会话信息最后更新的时间，采用 RFC 3339 格式。

**archived_at** `string`  |  归档时间

会话首次归档的时间，采用 RFC 3339 格式的 UTC 时间。调用归档接口时，服务端会将 `idle` 会话转为 `terminated`。

> **说明**

> 对于归档功能上线前已经终止的历史会话，服务端无法还原原始终止时间，因此可能不返回该字段。

**created_resources** `object`  |  新建资源

创建会话时内联创建的资源。请求只引用已有资源时不返回。

> **说明**

> 返回的 Agent 和 Environment 可在 Agent 列表、Environment 列表和控制台中查询，也可用于创建其他会话。删除本会话不会删除这些资源。请求只内联创建其中一种资源时，仅返回实际创建的子项。

**agent** `object`  |  新建 Agent

`created_resources.agent`

创建会话时内联创建的 Agent。请求只引用已有 Agent 时不返回。

**id** `string`  |  Agent ID

`created_resources.agent.id`

内联创建的 Agent ID。

**version** `integer`  |  Agent 版本

`created_resources.agent.version`

内联创建的 Agent 版本号。

**environment** `object`  |  新建 Environment

`created_resources.environment`

创建会话时内联创建的 Environment。请求只引用已有 Environment 时不返回。

**id** `string`  |  Environment ID

`created_resources.environment.id`

内联创建的 Environment ID。

**deployment_id** `string`  |  部署 ID

创建该会话的 Deployment ID。仅由 Deployment 创建的会话返回；其他方式创建的会话不返回该字段。

**environment** `object`  |  环境信息

会话实际使用的环境配置快照。后续修改原 Environment 不会改变该快照。

**created_at** `string`  |  创建时间

`environment.created_at`

环境创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  环境 ID

`environment.id`

环境唯一标识符

**name** `string`  |  环境名称

`environment.name`

环境名称，用于在环境列表和会话配置中区分该环境。

**type** `string`  |  对象类型

`environment.type`

会话环境快照类型。`environment` 表示直接使用基础 Environment；`environment_with_overrides` 表示当前会话使用了环境配置覆写。

**updated_at** `string`  |  更新时间

`environment.updated_at`

环境配置最后更新的时间，采用 RFC 3339 格式。

**config** `object`  |  环境配置

`environment.config`

环境运行配置，包含运行类型、网络策略、依赖包与环境变量

**type** `string`  |  环境类型

`environment.config.type`

运行环境类型：`cloud` 表示平台托管环境，`self_hosted` 表示用户自托管环境。

**build_script** `string`  |  构建脚本

`environment.config.build_script`

在依赖包安装后执行的构建脚本；为空表示未配置构建脚本。

**env** `object`  |  环境变量

`environment.config.env`

会话运行环境中的环境变量键值对

**networking** `object`  |  出网策略

`environment.config.networking`

容器出网策略配置

**type** `string`  |  出网策略类型

`environment.config.networking.type`

会话当前使用的出网策略。可选值：`unrestricted`、`limited`。

**allow_package_managers** `boolean`  |  允许包管理器

`environment.config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

**allowed_hosts** `string[]`  |  允许的主机

`environment.config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。最多 64 个域名。

**packages** `object`  |  依赖包配置

`environment.config.packages`

启动时预装的依赖包配置

**apt** `string[]`  |  apt 包

`environment.config.packages.apt`

会话环境启动时通过 apt 预装的系统包列表。

**cargo** `string[]`  |  Cargo 包

`environment.config.packages.cargo`

会话环境启动时通过 Cargo 预装的 Rust crate 列表。

**gem** `string[]`  |  gem 包

`environment.config.packages.gem`

会话环境启动时通过 RubyGems 预装的 Ruby 包列表。

**go** `string[]`  |  Go 模块

`environment.config.packages.go`

会话环境启动时通过 Go 工具链预装的模块依赖列表。

**npm** `string[]`  |  npm 包

`environment.config.packages.npm`

会话环境启动时通过 npm 预装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`environment.config.packages.pip`

会话环境启动时通过 pip 预装的 Python 包列表。

**type** `string`  |  配置类型

`environment.config.packages.type`

依赖包配置的类型标识，固定为 `packages`。

**setup_script** `string`  |  启动脚本

`environment.config.setup_script`

会话运行环境启动时执行的初始化脚本；留空或未设置表示不执行任何脚本

**spec** `string` `默认值 1x`  |  运行规格

`environment.config.spec`

会话使用的运行规格，控制沙箱的 CPU 与内存配置。可选值：`1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`environment.config.template_id`

会话环境当前使用的逻辑模板 ID。`base` 表示常规执行模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`environment.config.tos`

智能体产物持久化存储配置。为空表示未配置用户 Bucket，产物落到方舟公共 TOS

**bucket** `string`  |  TOS 桶

`environment.config.tos.bucket`

会话环境快照中保存的用户 TOS 存储桶名称。

**prefix** `string`  |  对象前缀

`environment.config.tos.prefix`

会话环境快照中保存的对象存储目录前缀。

**description** `string`  |  环境描述

`environment.description`

环境描述，用于说明环境的用途、网络策略、依赖包等配置

**metadata** `object`  |  自定义元数据

`environment.metadata`

用户自定义元数据

**overridden_fields** `string[]`  |  覆写字段

`environment.overridden_fields`

当前会话相对基础 Environment 实际覆写的 `config` 子字段名称列表。仅在 *type* 为 `environment_with_overrides` 且存在覆写字段时返回。

**scene** `string`  |  场景标记

`environment.scene`

环境快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**tag** `string`  |  资源来源

`environment.tag`

会话环境快照的来源类型。`template` 表示会话使用了平台预置模板，`environment` 表示使用了账号下创建的 Environment。

**template_version** `string`  |  模板版本

`environment.template_version`

会话环境快照对应的模板版本号；使用预置模板时返回，使用普通 Environment 时不返回。

**environment_id** `string`  |  环境 ID

会话实际使用的 Environment ID。独立沙箱模式下不返回此字段。

**resources** `object[]`  |  资源列表

会话创建后实际挂载到运行环境的资源列表。

文件资源 `object`

通过 Files API 上传并挂载到会话的文件。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `file`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

文件访问权限，固定为 `read_only`。

**file_id** `string`  |  文件 ID

`resources.file_id`

当前可用的文件 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

文件在会话运行环境中的完整挂载路径。

记忆库资源 `object`

挂载到会话的记忆库。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对记忆库的访问权限。

* `read_only`：智能体只能读取记忆库。

* `read_write`：智能体可以读取和修改记忆库。

**instructions** `string`  |  使用指导

`resources.instructions`

会话当前用于该记忆库的使用指导。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

挂载到会话的记忆库 ID。

TOS 资源 `object`

挂载到会话的 TOS 对象目录。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `tos`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对 TOS 目录的访问权限。可选值：`read_only`、`read_write`。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

TOS 目录在会话运行环境中的挂载路径。创建会话时未指定挂载路径，则不返回该字段。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

TOS 挂载源所在的存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

TOS 中已挂载目录的对象前缀。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

TOS 挂载源所在地域的 Region ID。

**sandbox** `object`  |  独立沙箱绑定

创建时绑定的独立沙箱实例信息。仅当请求中指定了 `sandbox` 时返回。

**sandbox_id** `string`  |  沙箱实例 ID

`sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。

**scene** `string`  |  会话场景

会话场景标记。

* `default`：普通会话。

* `dreams`：用于 Dream 记忆整理任务的会话。

**tags** `object[]`  |  标签列表

会话关联的标签列表，用于分类检索

**key** `string`  |  标签键

`tags.key`

标签键，用于分类和检索。必填，最长 128 个字符；支持字母、数字、空格及 `_ . : / = + - @`。

**value** `string`  |  标签值

`tags.value`

用于记录该标签分类的具体内容。

**title** `string`  |  会话标题

会话标题，便于用户在会话列表中识别

**vault_ids** `string[] / null`  |  保管库 ID 列表

会话可访问的保管库 ID 列表。智能体可在运行过程中使用其中的凭证。

---

<a id="doc-2555934"></a>

## Sessions / 查询会话列表

> 来源：[https://docs.volcengine.com/docs/82379/2555934?lang=zh](https://docs.volcengine.com/docs/82379/2555934?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions`

分页查询当前账号下的会话列表，支持按归档状态、智能体、状态、标签和创建时间过滤。每条结果包含该会话当前可见的智能体、环境、资源和标签信息。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**agent_id** `string`  |  智能体 ID

按智能体 ID 过滤，只返回指定智能体的会话

**created_at_gt** `string`  |  创建时间下界(不含)

创建时间大于此值（RFC 3339 格式的 UTC 时间），不含边界

**created_at_gte** `string`  |  创建时间下界(含)

创建时间大于等于此值（RFC 3339 格式的 UTC 时间），含边界

**created_at_lt** `string`  |  创建时间上界(不含)

创建时间小于此值（RFC 3339 格式的 UTC 时间），不含边界

**created_at_lte** `string`  |  创建时间上界(含)

创建时间小于等于此值（RFC 3339 格式的 UTC 时间），含边界

**deployment_id** `string`  |  部署 ID

按部署 ID 过滤，只返回由该 Deployment 创建的会话。普通会话不命中该条件。

**ids** `string`  |  会话 ID 列表

按会话 ID 过滤，多个 ID 用逗号分隔，最多 100 个。与其他筛选项取交集。

**include_archived** `boolean` `默认值 false`  |  包含已归档会话

是否在结果中包含已归档的会话。

* **省略或设为 ** **`false`**：只返回 `archived_at` 未返回且 `status` 不为 `terminated`（已终止）的会话。

* **设为 ** **`true`**：不按终止状态和 `archived_at` 排除会话。历史上已经终止但无法恢复终止时间的会话可能不返回 `archived_at`。

**limit** `integer` `默认值 20`  |  每页数量

单页返回的会话数量。

**取值范围**：`[1, 100]`

**memory_store_id** `string`  |  记忆库 ID

按已挂载的记忆库筛选，仅返回资源列表中包含指定 `memory_store_id` 的会话。

**order** `string` `默认值 desc`  |  排序方向

排序方向。`asc` 表示按创建时间升序，`desc` 表示按创建时间降序。

**page** `string`  |  下一页标识

下一页标识。首次请求时省略；后续将上一次响应的 `next_page` 原样传入，并保持 `order` 与过滤条件不变。

**sandbox** `object`  |  独立沙箱绑定

用于标识与会话绑定的独立沙箱实例的查询参数。

**sandbox_id** `string`  |  沙箱实例 ID

`sandbox.sandbox_id`

按会话创建时绑定的独立沙箱实例 ID 过滤，只返回绑定到该实例的会话。

用于在沙箱实例上下文中列出其会话；不传时不按沙箱实例过滤。

**scene** `string`  |  会话场景

按会话场景标记过滤。省略或传空值时不过滤。

常用值为 `default` 和 `dreams`。传入其他值不会报错，但会返回空列表。

**status** `string[]`  |  会话状态

按会话运行状态过滤。可重复传入该参数；服务端返回匹配任一状态的会话。可选值：`idle`、`running`、`terminated`、`rescheduling`、`initializing`、`failed`、`upgrading`。

**tags** `object[]`  |  标签过滤

按标签过滤，格式为 `tags[<KEY>]=<VALUE>`，例如 `tags[team]=agent-infra`。多个不同标签之间取交集；值为空时仅按标签键匹配。

**key** `string` `必选`  |  标签键

`tags.key`

标签键，用于分类和检索

**value** `string`  |  标签值

`tags.value`

用于记录该标签分类的具体内容。

## 响应参数

**data** `object[]`  |  会话列表

匹配查询条件的会话列表，按 `order` 指定的方向排序。默认按创建时间降序返回，即最新创建的会话在前；无匹配结果时返回空数组 `[]`。

**agent** `object`  |  智能体信息

`data.agent`

会话创建时保存的智能体配置快照。后续更新智能体不会影响该会话中的快照。

**created_at** `string`  |  创建时间

`data.agent.created_at`

智能体创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  智能体 ID

`data.agent.id`

智能体唯一标识符

**name** `string`  |  智能体名称

`data.agent.name`

智能体名称，用于用户识别和管理

**type** `string`  |  对象类型

`data.agent.type`

对象类型，固定为`agent`

**updated_at** `string`  |  更新时间

`data.agent.updated_at`

智能体配置最后更新的时间，采用 RFC 3339 格式。

**version** `integer`  |  版本号

`data.agent.version`

会话创建时冻结的智能体版本号。

**base_agent** `string`  |  基础智能体类型

`data.agent.base_agent`

会话当前使用的基础 Agent 类型。

* `ark_agent_preview`：通用 Agent。

* `ultra_vision_agent_preview`：Seedance Managed Agent。

**context_management** `object[]`  |  上下文管理

`data.agent.context_management`

创建会话时冻结的上下文管理策略。Session 响应会在快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`data.agent.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`data.agent.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`data.agent.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体描述

`data.agent.description`

智能体描述，用于说明智能体的用途、能力范围、适用场景等

**display_name** `string`  |  显示名称

`data.agent.display_name`

会话当前使用的智能体显示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

`data.agent.mcp_servers`

已配置的 MCP 服务列表

**name** `string`  |  MCP 服务名称

`data.agent.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`data.agent.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`data.agent.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**metadata** `object`  |  自定义元数据

`data.agent.metadata`

创建智能体时设置的自定义键值对，服务端不定义固定子字段。

**model** `object`  |  模型配置

`data.agent.model`

智能体使用的模型配置，包含模型或推理接入点 ID 与推理速度档位。

**id** `string`  |  模型或接入点 ID

`data.agent.model.id`

智能体调用的模型 ID 或推理接入点 ID。例如模型 ID `doubao-seed-2-1-pro-260628`，或推理接入点 ID `ep-20260907123456-abcd1`。

**reasoning_effort** `string`  |  推理投入档位

`data.agent.model.reasoning_effort`

会话当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`data.agent.model.service_tier`

会话当前使用的推理服务档位。

**speed** `string` `默认值 standard`  |  推理速度

`data.agent.model.speed`

推理速度模式。可选值：`standard`、`fast`。

**thinking** `string`  |  思考模式

`data.agent.model.thinking`

会话当前使用的思考模式。

**multiagent** `object`  |  多智能体配置

`data.agent.multiagent`

会话当前使用的多智能体配置。

**type** `string`  |  协作模式

`data.agent.multiagent.type`

多智能体协作模式。`multiagent_20261001` 使用 `subagents`；`coordinator` 使用 `agents`。

**agents** `object[]`  |  成员智能体

`data.agent.multiagent.agents`

当 `type` 为 `coordinator` 时，返回会话创建时冻结的成员智能体列表。

**type** `string`  |  引用类型

`data.agent.multiagent.agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`data.agent.multiagent.agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`data.agent.multiagent.agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`data.agent.multiagent.agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`data.agent.multiagent.agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`data.agent.multiagent.agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`data.agent.multiagent.agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`data.agent.multiagent.agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`data.agent.multiagent.agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`data.agent.multiagent.agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`data.agent.multiagent.agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`data.agent.multiagent.agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`data.agent.multiagent.agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`data.agent.multiagent.agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`data.agent.multiagent.agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`data.agent.multiagent.agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`data.agent.multiagent.agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`data.agent.multiagent.agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`data.agent.multiagent.agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`data.agent.multiagent.agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`data.agent.multiagent.agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`data.agent.multiagent.agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`data.agent.multiagent.agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`data.agent.multiagent.agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`data.agent.multiagent.agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`data.agent.multiagent.agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`data.agent.multiagent.agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`data.agent.multiagent.agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`data.agent.multiagent.agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`data.agent.multiagent.agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`data.agent.multiagent.agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`data.agent.multiagent.agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`data.agent.multiagent.agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`data.agent.multiagent.agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`data.agent.multiagent.agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`data.agent.multiagent.agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`data.agent.multiagent.agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`data.agent.multiagent.agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`data.agent.multiagent.agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`data.agent.multiagent.agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`data.agent.multiagent.agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`data.agent.multiagent.agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`data.agent.multiagent.agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`data.agent.multiagent.agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`data.agent.multiagent.agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`data.agent.multiagent.agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`data.agent.multiagent.agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`data.agent.multiagent.agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`data.agent.multiagent.agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`data.agent.multiagent.agents.version`

会话创建时冻结的成员智能体版本号。

**subagents** `object`  |  Subagent 配置

`data.agent.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回会话创建时冻结的 Subagent 配置。

**type** `string`  |  Subagent 开关

`data.agent.multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`data.agent.multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`data.agent.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`data.agent.multiagent.subagents.predefined_agents`

会话创建时为 `multiagent_20261001` 冻结的预定义 Agent 和 Self 列表。

* 被引用 Agent 使用 `multiagent_20261001` 时，可以在 Session 深度限制内继续冻结其下级成员。

* 被引用 Agent 使用 `coordinator` 时，按叶子成员处理。

**type** `string`  |  引用类型

`data.agent.multiagent.subagents.predefined_agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`data.agent.multiagent.subagents.predefined_agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`data.agent.multiagent.subagents.predefined_agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`data.agent.multiagent.subagents.predefined_agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`data.agent.multiagent.subagents.predefined_agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`data.agent.multiagent.subagents.predefined_agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`data.agent.multiagent.subagents.predefined_agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`data.agent.multiagent.subagents.predefined_agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`data.agent.multiagent.subagents.predefined_agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`data.agent.multiagent.subagents.predefined_agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`data.agent.multiagent.subagents.predefined_agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`data.agent.multiagent.subagents.predefined_agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`data.agent.multiagent.subagents.predefined_agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`data.agent.multiagent.subagents.predefined_agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`data.agent.multiagent.subagents.predefined_agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`data.agent.multiagent.subagents.predefined_agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`data.agent.multiagent.subagents.predefined_agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`data.agent.multiagent.subagents.predefined_agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`data.agent.multiagent.subagents.predefined_agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`data.agent.multiagent.subagents.predefined_agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`data.agent.multiagent.subagents.predefined_agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`data.agent.multiagent.subagents.predefined_agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`data.agent.multiagent.subagents.predefined_agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`data.agent.multiagent.subagents.predefined_agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`data.agent.multiagent.subagents.predefined_agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`data.agent.multiagent.subagents.predefined_agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`data.agent.multiagent.subagents.predefined_agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`data.agent.multiagent.subagents.predefined_agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`data.agent.multiagent.subagents.predefined_agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`data.agent.multiagent.subagents.predefined_agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`data.agent.multiagent.subagents.predefined_agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`data.agent.multiagent.subagents.predefined_agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`data.agent.multiagent.subagents.predefined_agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`data.agent.multiagent.subagents.predefined_agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`data.agent.multiagent.subagents.predefined_agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`data.agent.multiagent.subagents.predefined_agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`data.agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`data.agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`data.agent.multiagent.subagents.predefined_agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`data.agent.multiagent.subagents.predefined_agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`data.agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`data.agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`data.agent.multiagent.subagents.predefined_agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`data.agent.multiagent.subagents.predefined_agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`data.agent.multiagent.subagents.predefined_agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`data.agent.multiagent.subagents.predefined_agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`data.agent.multiagent.subagents.predefined_agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`data.agent.multiagent.subagents.predefined_agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`data.agent.multiagent.subagents.predefined_agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`data.agent.multiagent.subagents.predefined_agents.version`

会话创建时冻结的成员智能体版本号。

**scene** `string`  |  场景标记

`data.agent.scene`

会话智能体快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  技能列表

`data.agent.skills`

会话创建时冻结的 Skill 配置列表。

**type** `string`  |  Skill 类型

`data.agent.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`data.agent.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`data.agent.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`data.agent.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`data.agent.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`data.agent.system`

系统提示词，定义智能体的角色和行为规则

**tools** `object[]`  |  工具列表

`data.agent.tools`

已配置的工具列表

**type** `string`  |  工具类型

`data.agent.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`data.agent.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`data.agent.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`data.agent.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`data.agent.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`data.agent.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`data.agent.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`data.agent.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`data.agent.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`data.agent.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`data.agent.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`data.agent.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`data.agent.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`data.agent.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`data.agent.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`data.agent.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`data.agent.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`data.agent.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`data.agent.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`data.agent.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`data.agent.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`data.agent.tools.name`

会话创建时冻结的自定义工具名称。

**created_at** `string`  |  创建时间

`data.created_at`

会话创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  会话 ID

`data.id`

会话唯一标识符，格式为 `sesn-xxxxx`。

**stats** `object`  |  时长统计

`data.stats`

会话的累计运行时长与生命周期总时长。

**active_seconds** `number`  |  累计运行时长

`data.stats.active_seconds`

会话处于运行状态的累计秒数，与 `usage.active_seconds` 相同。

仅统计已结束的运行区间；当前尚未结束的 `running` 区间暂不计入。

**duration_seconds** `number`  |  会话总时长

`data.stats.duration_seconds`

会话从创建到当前查询时刻的总时长，单位为秒。会话终止后，返回从创建到终止的时长。

**status** `string`  |  会话状态

`data.status`

会话运行状态。可选值：`idle`、`running`、`terminated`、`rescheduling`、`initializing`、`failed`、`upgrading`。

**type** `string`  |  对象类型

`data.type`

对象类型，固定为`session`

**updated_at** `string`  |  更新时间

`data.updated_at`

会话信息最后更新的时间，采用 RFC 3339 格式。

**archived_at** `string`  |  归档时间

`data.archived_at`

会话首次归档的时间，采用 RFC 3339 格式的 UTC 时间。调用归档接口时，服务端会将 `idle` 会话转为 `terminated`。

> **说明**

> 对于归档功能上线前已经终止的历史会话，服务端无法还原原始终止时间，因此可能不返回该字段。

**deployment_id** `string`  |  部署 ID

`data.deployment_id`

创建该会话的 Deployment ID。仅由 Deployment 创建的会话返回；其他方式创建的会话不返回该字段。

**environment** `object`  |  环境信息

`data.environment`

会话实际使用的环境配置快照。后续修改原 Environment 不会改变该快照。

**created_at** `string`  |  创建时间

`data.environment.created_at`

环境创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  环境 ID

`data.environment.id`

环境唯一标识符

**name** `string`  |  环境名称

`data.environment.name`

环境名称，用于在环境列表和会话配置中区分该环境。

**type** `string`  |  对象类型

`data.environment.type`

会话环境快照类型。`environment` 表示直接使用基础 Environment；`environment_with_overrides` 表示当前会话使用了环境配置覆写。

**updated_at** `string`  |  更新时间

`data.environment.updated_at`

环境配置最后更新的时间，采用 RFC 3339 格式。

**config** `object`  |  环境配置

`data.environment.config`

环境运行配置，包含运行类型、网络策略、依赖包与环境变量

**type** `string`  |  环境类型

`data.environment.config.type`

运行环境类型：`cloud` 表示平台托管环境，`self_hosted` 表示用户自托管环境。

**build_script** `string`  |  构建脚本

`data.environment.config.build_script`

在依赖包安装后执行的构建脚本；为空表示未配置构建脚本。

**env** `object`  |  环境变量

`data.environment.config.env`

会话运行环境中的环境变量键值对

**networking** `object`  |  出网策略

`data.environment.config.networking`

容器出网策略配置

**type** `string`  |  出网策略类型

`data.environment.config.networking.type`

会话当前使用的出网策略。可选值：`unrestricted`、`limited`。

**allow_package_managers** `boolean`  |  允许包管理器

`data.environment.config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

**allowed_hosts** `string[]`  |  允许的主机

`data.environment.config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。最多 64 个域名。

**packages** `object`  |  依赖包配置

`data.environment.config.packages`

启动时预装的依赖包配置

**apt** `string[]`  |  apt 包

`data.environment.config.packages.apt`

会话环境启动时通过 apt 预装的系统包列表。

**cargo** `string[]`  |  Cargo 包

`data.environment.config.packages.cargo`

会话环境启动时通过 Cargo 预装的 Rust crate 列表。

**gem** `string[]`  |  gem 包

`data.environment.config.packages.gem`

会话环境启动时通过 RubyGems 预装的 Ruby 包列表。

**go** `string[]`  |  Go 模块

`data.environment.config.packages.go`

会话环境启动时通过 Go 工具链预装的模块依赖列表。

**npm** `string[]`  |  npm 包

`data.environment.config.packages.npm`

会话环境启动时通过 npm 预装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`data.environment.config.packages.pip`

会话环境启动时通过 pip 预装的 Python 包列表。

**type** `string`  |  配置类型

`data.environment.config.packages.type`

依赖包配置的类型标识，固定为 `packages`。

**setup_script** `string`  |  启动脚本

`data.environment.config.setup_script`

会话运行环境启动时执行的初始化脚本；留空或未设置表示不执行任何脚本

**spec** `string` `默认值 1x`  |  运行规格

`data.environment.config.spec`

会话使用的运行规格，控制沙箱的 CPU 与内存配置。可选值：`1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`data.environment.config.template_id`

会话环境当前使用的逻辑模板 ID。`base` 表示常规执行模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`data.environment.config.tos`

智能体产物持久化存储配置。为空表示未配置用户 Bucket，产物落到方舟公共 TOS

**bucket** `string`  |  TOS 桶

`data.environment.config.tos.bucket`

会话环境快照中保存的用户 TOS 存储桶名称。

**prefix** `string`  |  对象前缀

`data.environment.config.tos.prefix`

会话环境快照中保存的对象存储目录前缀。

**description** `string`  |  环境描述

`data.environment.description`

环境描述，用于说明环境的用途、网络策略、依赖包等配置

**metadata** `object`  |  自定义元数据

`data.environment.metadata`

用户自定义元数据

**overridden_fields** `string[]`  |  覆写字段

`data.environment.overridden_fields`

当前会话相对基础 Environment 实际覆写的 `config` 子字段名称列表。仅在 *type* 为 `environment_with_overrides` 且存在覆写字段时返回。

**scene** `string`  |  场景标记

`data.environment.scene`

环境快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**tag** `string`  |  资源来源

`data.environment.tag`

会话环境快照的来源类型。`template` 表示会话使用了平台预置模板，`environment` 表示使用了账号下创建的 Environment。

**template_version** `string`  |  模板版本

`data.environment.template_version`

会话环境快照对应的模板版本号；使用预置模板时返回，使用普通 Environment 时不返回。

**environment_id** `string`  |  环境 ID

`data.environment_id`

会话实际使用的 Environment ID。独立沙箱模式下不返回此字段。

**resources** `object[]`  |  资源列表

`data.resources`

会话当前挂载到运行环境的资源列表。

文件资源 `object`

通过 Files API 上传并挂载到会话的文件。

**created_at** `string`  |  挂载时间

`data.resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`data.resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`data.resources.type`

资源类型，固定为 `file`。

**updated_at** `string`  |  更新时间

`data.resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`data.resources.access`

文件访问权限，固定为 `read_only`。

**file_id** `string`  |  文件 ID

`data.resources.file_id`

当前可用的文件 ID。

**mount_path** `string`  |  挂载路径

`data.resources.mount_path`

文件在会话运行环境中的完整挂载路径。

记忆库资源 `object`

挂载到会话的记忆库。

**created_at** `string`  |  挂载时间

`data.resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`data.resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`data.resources.type`

资源类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

`data.resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`data.resources.access`

会话对记忆库的访问权限。

* `read_only`：智能体只能读取记忆库。

* `read_write`：智能体可以读取和修改记忆库。

**instructions** `string`  |  使用指导

`data.resources.instructions`

会话当前用于该记忆库的使用指导。

**memory_store_id** `string`  |  记忆库 ID

`data.resources.memory_store_id`

挂载到会话的记忆库 ID。

TOS 资源 `object`

挂载到会话的 TOS 对象目录。

**created_at** `string`  |  挂载时间

`data.resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`data.resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`data.resources.type`

资源类型，固定为 `tos`。

**updated_at** `string`  |  更新时间

`data.resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`data.resources.access`

会话对 TOS 目录的访问权限。可选值：`read_only`、`read_write`。

**mount_path** `string`  |  挂载路径

`data.resources.mount_path`

TOS 目录在会话运行环境中的挂载路径。创建会话时未指定挂载路径，则不返回该字段。

**tos_bucket** `string`  |  TOS 存储桶

`data.resources.tos_bucket`

TOS 挂载源所在的存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`data.resources.tos_key`

TOS 中已挂载目录的对象前缀。

**tos_region** `string`  |  TOS 地域

`data.resources.tos_region`

TOS 挂载源所在地域的 Region ID。

**sandbox** `object`  |  独立沙箱绑定

`data.sandbox`

创建时绑定的独立沙箱实例信息。仅当会话绑定了独立沙箱时返回。

**sandbox_id** `string`  |  沙箱实例 ID

`data.sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。

**scene** `string`  |  会话场景

`data.scene`

会话场景标记。

* `default`：普通会话。

* `dreams`：用于 Dream 记忆整理任务的会话。

**tags** `object[]`  |  标签列表

`data.tags`

会话标签列表，每项包含 `key` 和可选的 `value`。

**key** `string`  |  标签键

`data.tags.key`

标签键，用于分类和检索

**value** `string`  |  标签值

`data.tags.value`

用于记录该标签分类的具体内容。

**title** `string`  |  会话标题

`data.title`

会话标题，便于用户在会话列表中识别

**vault_ids** `string[] / null`  |  保管库 ID 列表

`data.vault_ids`

会话绑定的保管库 ID 列表，智能体可访问其中的凭据

**next_page** `string`  |  下一页标识

服务端返回的下一页标识。客户端无需解析，将此值原样作为下一次请求的 `page` 参数即可继续翻页；未返回此字段时表示已到最后一页。

---

<a id="doc-2555937"></a>

## Sessions / 查询会话详情

> 来源：[https://docs.volcengine.com/docs/82379/2555937?lang=zh](https://docs.volcengine.com/docs/82379/2555937?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}`

查询指定会话的详细信息，包括智能体、会话运行环境、资源、状态、累计用量、时长统计和标签等。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

要查询的会话 ID，来自创建会话响应的 `id`，或查询会话列表中某一项的 `id`。

### Query 参数

> 在 URL Query String 中传入。

**sandbox** `object`  |  独立沙箱绑定

用于标识与会话绑定的独立沙箱实例的查询参数。

**sandbox_id** `string`  |  沙箱实例 ID

`sandbox.sandbox_id`

已绑定独立沙箱的会话，查询时可传入当前绑定的 `sandbox_id` 以校验绑定关系。

校验规则：

* 传入值与会话创建时绑定的独立沙箱实例 ID 一致时，正常返回。

* 不一致时返回 400 `InvalidParameter`。

* 不传时跳过校验；未绑定独立沙箱的会话不应传入该参数。

## 响应参数

**agent** `object`  |  智能体信息

创建会话时保存的智能体配置快照，包含该会话实际使用的模型、系统提示词、工具、MCP 服务和技能等配置。后续更新智能体不会影响该会话中的快照。

**created_at** `string`  |  创建时间

`agent.created_at`

智能体创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  智能体 ID

`agent.id`

会话当前使用的智能体 ID。

**name** `string`  |  智能体名称

`agent.name`

会话当前使用的智能体名称。

**type** `string`  |  对象类型

`agent.type`

对象类型，固定为 `agent`。

**updated_at** `string`  |  更新时间

`agent.updated_at`

智能体配置最后更新的时间，采用 RFC 3339 格式。

**version** `integer`  |  版本号

`agent.version`

会话当前使用的智能体版本号。

**base_agent** `string`  |  基础智能体类型

`agent.base_agent`

会话当前使用的基础 Agent 类型。

* `ark_agent_preview`：通用 Agent。

* `ultra_vision_agent_preview`：Seedance Managed Agent。

**context_management** `object[]`  |  上下文管理

`agent.context_management`

创建会话时冻结的上下文管理策略。Session 响应会在快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.description`

会话当前使用的智能体说明。

**display_name** `string`  |  显示名称

`agent.display_name`

会话当前使用的智能体显示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.mcp_servers`

会话当前使用的 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**metadata** `object`  |  自定义元数据

`agent.metadata`

创建智能体时设置的自定义键值对，服务端不定义固定子字段。

**model** `object`  |  模型配置

`agent.model`

会话当前使用的模型配置。

**id** `string`  |  模型或接入点 ID

`agent.model.id`

会话当前使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.model.reasoning_effort`

会话当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.model.service_tier`

会话当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.model.speed`

模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.model.thinking`

会话当前使用的思考模式。

**multiagent** `object`  |  多智能体配置

`agent.multiagent`

会话当前使用的多智能体配置。

**type** `string`  |  协作模式

`agent.multiagent.type`

多智能体协作模式。`multiagent_20261001` 使用 `subagents`；`coordinator` 使用 `agents`。

**agents** `object[]`  |  成员智能体

`agent.multiagent.agents`

当 `type` 为 `coordinator` 时，返回会话创建时冻结的成员智能体列表。

**type** `string`  |  引用类型

`agent.multiagent.agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.agents.version`

会话创建时冻结的成员智能体版本号。

**subagents** `object`  |  Subagent 配置

`agent.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回会话创建时冻结的 Subagent 配置。

**type** `string`  |  Subagent 开关

`agent.multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`agent.multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`agent.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`agent.multiagent.subagents.predefined_agents`

会话创建时为 `multiagent_20261001` 冻结的预定义 Agent 和 Self 列表。

* 被引用 Agent 使用 `multiagent_20261001` 时，可以在 Session 深度限制内继续冻结其下级成员。

* 被引用 Agent 使用 `coordinator` 时，按叶子成员处理。

**type** `string`  |  引用类型

`agent.multiagent.subagents.predefined_agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.subagents.predefined_agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.subagents.predefined_agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.subagents.predefined_agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.subagents.predefined_agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.subagents.predefined_agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.subagents.predefined_agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.subagents.predefined_agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.subagents.predefined_agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.subagents.predefined_agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.subagents.predefined_agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.subagents.predefined_agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.subagents.predefined_agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.subagents.predefined_agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.subagents.predefined_agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.subagents.predefined_agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.subagents.predefined_agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.subagents.predefined_agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.subagents.predefined_agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.subagents.predefined_agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.subagents.predefined_agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.subagents.predefined_agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.subagents.predefined_agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.subagents.predefined_agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.subagents.predefined_agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.subagents.predefined_agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.subagents.predefined_agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.subagents.predefined_agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.subagents.predefined_agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.subagents.predefined_agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.subagents.predefined_agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.subagents.predefined_agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.subagents.predefined_agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.subagents.predefined_agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.subagents.predefined_agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.subagents.predefined_agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.subagents.predefined_agents.version`

会话创建时冻结的成员智能体版本号。

**scene** `string`  |  场景标记

`agent.scene`

会话智能体快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  Skill 列表

`agent.skills`

会话当前使用的 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.system`

会话当前使用的系统提示词。

**tools** `object[]`  |  工具列表

`agent.tools`

会话当前使用的工具配置列表。

**type** `string`  |  工具类型

`agent.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.tools.name`

会话创建时冻结的自定义工具名称。

**created_at** `string`  |  创建时间

会话创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  会话 ID

会话唯一标识符，格式为 `sesn-xxxxx`。

**stats** `object`  |  时长统计

会话的时长统计，包括累计运行时长和从创建到当前或终止时的总时长。

**active_seconds** `number`  |  累计运行时长

`stats.active_seconds`

会话实际处于运行状态的累计秒数，与 `usage.active_seconds` 相同。每次会话从 `running` 回到 `idle` 或 `terminated`，系统才把这次运行的时长累加进去；会话当前还在运行的时间暂不计入。

**duration_seconds** `number`  |  会话总时长

`stats.duration_seconds`

会话从创建到当前查询时刻的总时长，单位为秒。会话终止后，该值固定为从创建到终止的时长。

**status** `string`  |  会话状态

会话运行状态。可选值：`idle`、`running`、`terminated`、`rescheduling`、`initializing`、`failed`、`upgrading`。

**type** `string`  |  对象类型

对象类型，固定为`session`

**updated_at** `string`  |  更新时间

会话信息最后更新的时间，采用 RFC 3339 格式。

**archived_at** `string`  |  归档时间

会话首次归档的时间，采用 RFC 3339 格式的 UTC 时间。调用归档接口时，服务端会将 `idle` 会话转为 `terminated`。

> **说明**

> 对于归档功能上线前已经终止的历史会话，服务端无法还原原始终止时间，因此可能不返回该字段。

**deployment_id** `string`  |  部署 ID

创建该会话的 Deployment ID。仅由 Deployment 创建的会话返回；其他方式创建的会话不返回该字段。

**environment** `object`  |  环境信息

会话实际使用的环境配置。后续修改原环境不会自动改变该会话。

**created_at** `string`  |  创建时间

`environment.created_at`

环境创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  环境 ID

`environment.id`

环境唯一标识符

**name** `string`  |  环境名称

`environment.name`

环境名称，用于在环境列表和会话配置中区分该环境。

**type** `string`  |  对象类型

`environment.type`

会话环境快照类型。`environment` 表示直接使用基础 Environment；`environment_with_overrides` 表示当前会话使用了环境配置覆写。

**updated_at** `string`  |  更新时间

`environment.updated_at`

环境配置最后更新的时间，采用 RFC 3339 格式。

**config** `object`  |  环境配置

`environment.config`

环境运行配置，包含运行类型、网络策略、依赖包与环境变量

**type** `string`  |  环境类型

`environment.config.type`

会话运行环境类型：`cloud` 表示平台托管环境，`self_hosted` 表示用户自托管环境。

**build_script** `string`  |  构建脚本

`environment.config.build_script`

在依赖包安装后执行的构建脚本；为空表示未配置构建脚本。

**env** `object`  |  环境变量

`environment.config.env`

会话运行环境中的环境变量键值对

**networking** `object`  |  出网策略

`environment.config.networking`

容器出网策略配置

**type** `string`  |  出网策略类型

`environment.config.networking.type`

会话当前使用的出网策略。可选值：`unrestricted`、`limited`。

**allow_package_managers** `boolean`  |  允许包管理器

`environment.config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

**allowed_hosts** `string[]`  |  允许的主机

`environment.config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。最多 64 个域名。

**packages** `object`  |  依赖包配置

`environment.config.packages`

启动时预装的依赖包配置

**apt** `string[]`  |  apt 包

`environment.config.packages.apt`

会话环境启动时通过 apt 预装的系统包列表。

**cargo** `string[]`  |  Cargo 包

`environment.config.packages.cargo`

会话环境启动时通过 Cargo 预装的 Rust crate 列表。

**gem** `string[]`  |  gem 包

`environment.config.packages.gem`

会话环境启动时通过 RubyGems 预装的 Ruby 包列表。

**go** `string[]`  |  Go 模块

`environment.config.packages.go`

会话环境启动时通过 Go 工具链预装的模块依赖列表。

**npm** `string[]`  |  npm 包

`environment.config.packages.npm`

会话环境启动时通过 npm 预装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`environment.config.packages.pip`

会话环境启动时通过 pip 预装的 Python 包列表。

**type** `string`  |  配置类型

`environment.config.packages.type`

依赖包配置的类型标识，固定为 `packages`。

**setup_script** `string`  |  启动脚本

`environment.config.setup_script`

会话运行环境启动时执行的初始化脚本；留空或未设置表示不执行脚本

**spec** `string` `默认值 1x`  |  运行规格

`environment.config.spec`

会话使用的运行规格，控制沙箱的 CPU 与内存配置。可选值：`1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`environment.config.template_id`

会话环境当前使用的逻辑模板 ID。`base` 表示常规执行模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`environment.config.tos`

智能体产物持久化存储配置。为空表示未配置用户 Bucket，产物落到方舟公共 TOS

**bucket** `string`  |  TOS 桶

`environment.config.tos.bucket`

会话环境快照中保存的用户 TOS 存储桶名称。

**prefix** `string`  |  对象前缀

`environment.config.tos.prefix`

会话环境快照中保存的对象存储目录前缀。

**description** `string`  |  环境描述

`environment.description`

环境描述，用于说明环境的用途、网络策略、依赖包等配置

**metadata** `object`  |  自定义元数据

`environment.metadata`

用户自定义元数据

**overridden_fields** `string[]`  |  覆写字段

`environment.overridden_fields`

当前会话相对基础 Environment 实际覆写的 `config` 子字段名称列表。仅在 *type* 为 `environment_with_overrides` 且存在覆写字段时返回。

**scene** `string`  |  场景标记

`environment.scene`

环境快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**tag** `string`  |  资源来源

`environment.tag`

会话环境快照的来源类型。`template` 表示会话使用了平台预置模板，`environment` 表示使用了账号下创建的 Environment。

**template_version** `string`  |  模板版本

`environment.template_version`

会话环境快照对应的模板版本号；使用预置模板时返回，使用普通 Environment 时不返回。

**environment_id** `string`  |  环境 ID

会话创建时绑定的环境 ID。独立沙箱模式下不返回此字段。

**resources** `object[]`  |  资源列表

当前挂载的资源数组。资源 `type` 可为 `file`、`memory_store` 或 `tos`。

文件资源 `object`

通过 Files API 上传并挂载到会话的文件。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `file`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

文件访问权限，固定为 `read_only`。

**file_id** `string`  |  文件 ID

`resources.file_id`

当前可用的文件 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

文件在会话运行环境中的完整挂载路径。

记忆库资源 `object`

挂载到会话的记忆库。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对记忆库的访问权限。

* `read_only`：智能体只能读取记忆库。

* `read_write`：智能体可以读取和修改记忆库。

**instructions** `string`  |  使用指导

`resources.instructions`

会话当前用于该记忆库的使用指导。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

挂载到会话的记忆库 ID。

TOS 资源 `object`

挂载到会话的 TOS 对象目录。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `tos`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对 TOS 目录的访问权限。可选值：`read_only`、`read_write`。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

TOS 目录在会话运行环境中的挂载路径。创建会话时未指定挂载路径，则不返回该字段。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

TOS 挂载源所在的存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

TOS 中已挂载目录的对象前缀。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

TOS 挂载源所在地域的 Region ID。

**sandbox** `object`  |  独立沙箱绑定

创建时绑定的独立沙箱实例信息。仅当会话绑定了独立沙箱时返回。

**sandbox_id** `string`  |  沙箱实例 ID

`sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。

**scene** `string`  |  会话场景

会话场景标记。

* `default`：普通会话。

* `dreams`：用于 Dream 记忆整理任务的会话。

**tags** `object[]`  |  标签列表

会话标签数组，每项包含 `key` 和可选的 `value`。

**key** `string`  |  标签键

`tags.key`

标签的键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

用于记录该标签分类的具体内容。

**title** `string`  |  会话标题

会话标题，用于快速识别和检索

**usage** `object`  |  用量统计

会话运行期间累计的运行时长、模型 token 和服务端搜索请求统计。用量统计暂不可用时，服务端不返回该字段。

**active_seconds** `number`  |  累计运行时长

`usage.active_seconds`

会话实际处于运行状态的累计秒数。每次会话从 `running` 回到 `idle` 或 `terminated`，系统才把这次运行的时长累加进去；会话当前还在运行的时间暂不计入。

**cache_read_input_tokens** `integer`  |  缓存读取 token 数

`usage.cache_read_input_tokens`

会话累计从提示词缓存读取的输入 token 数，已包含在 `input_tokens` 内。

**input_tokens** `integer`  |  输入 token 数

`usage.input_tokens`

会话内所有模型请求累计消耗的输入 token 总数，包含缓存读取和缓存写入的部分。

**output_tokens** `integer`  |  输出 token 数

`usage.output_tokens`

会话内所有模型请求累计生成的输出 token 总数。

**server_tool_use** `object`  |  服务端工具用量

`usage.server_tool_use`

会话内服务端托管工具累计用量，包括搜索请求次数和视频生成用量。

**general_search_requests** `integer`  |  通用搜索请求次数

`usage.server_tool_use.general_search_requests`

服务端执行通用搜索的累计请求次数。

**visual_search_requests** `integer`  |  视觉搜索请求次数

`usage.server_tool_use.visual_search_requests`

服务端执行视觉搜索的累计请求次数。

**web_fetch_requests** `integer`  |  网页抓取请求次数

`usage.server_tool_use.web_fetch_requests`

服务端执行网页抓取的累计请求次数。

**web_search_requests** `integer`  |  联网搜索请求次数

`usage.server_tool_use.web_search_requests`

服务端执行联网搜索的累计请求次数。

**video_generate** `object[]`  |  生视频用量

`usage.server_tool_use.video_generate`

内置 `video_generate` 工具按模型分组的累计用量。没有生视频用量时，不返回该字段。

**id** `string`  |  模型 ID

`usage.server_tool_use.video_generate.id`

实际调用的模型或推理接入点 ID（`configs[].models[].id`，可为模型 ID 或推理接入点 ID）。

**name** `string`  |  模型名

`usage.server_tool_use.video_generate.name`

工具配置中的模型名（`configs[].models[].name`），例如 `doubao-seedance-2-5`。

**requests** `integer`  |  成功任务数

`usage.server_tool_use.video_generate.requests`

上游成功完成且返回用量的任务数。

**tokens** `integer`  |  累计 token 数

`usage.server_tool_use.video_generate.tokens`

视频生成消耗的 token 累计值，用于计费核算。

**cache_creation** `object`  |  缓存创建统计

`usage.cache_creation`

会话累计写入提示词缓存的输入 token 统计。累计值为 `0` 时，服务端不返回该字段；非 `0` 时通过 `ephemeral_5m_input_tokens` 返回。

**ephemeral_1h_input_tokens** `integer`  |  1 小时缓存输入 token 数

`usage.cache_creation.ephemeral_1h_input_tokens`

1 小时有效期缓存写入的输入 token 数。当前服务端不返回该字段。

**ephemeral_5m_input_tokens** `integer`  |  5 分钟缓存输入 token 数

`usage.cache_creation.ephemeral_5m_input_tokens`

会话累计写入提示词缓存的输入 token 总数，已包含在 `input_tokens` 内。累计值非 `0` 时通过该字段返回；累计值为 `0` 时不返回。

**vault_ids** `string[] / null`  |  保管库 ID 列表

会话可访问的保管库 ID 列表。智能体可在运行过程中使用其中的凭证。

---

<a id="doc-2555939"></a>

## Sessions / 更新会话标题和标签

> 来源：[https://docs.volcengine.com/docs/82379/2555939?lang=zh](https://docs.volcengine.com/docs/82379/2555939?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}`

修改会话的 `title` 和 `tags`：

* 省略字段时保留原值。

* `title` 传空白字符串时清空标题。

* `tags` 传 `[]` 时清空自定义标签，服务端维护的保留标签不受影响。

> **注意**

> `archived_at` 已有值（已归档）或 `status` 为 `terminated`（已终止）的会话不能调用本接口。

根据目标选择接口：

* 只修改标题或标签时，使用本接口。

* 保留同一会话并刷新当前智能体、环境或保管库配置时，使用 [升级会话](https://ark.volcengine.com/region:cn-beijing/docs/upgrade-session-api) 。

* 需要新会话或更换绑定的智能体、环境时，使用 [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api) 。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

要更新的会话 ID，格式为 `sesn-` 开头的字符串。

### Body 参数

**sandbox** `object`  |  独立沙箱绑定

已绑定独立沙箱的会话，更新时必须传入当前绑定的 `sandbox_id` 以校验绑定关系。本接口不支持 `environment`、`environment_id` 或 `resources` 参数。

**sandbox_id** `string` `必选`  |  沙箱实例 ID

`sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。一个 Session 同一时间只能绑定一个沙箱实例。

**tags** `object[]`  |  标签列表

更新后的会话标签列表，最多 20 项。省略时保留原值，传 `[]` 时清空自定义标签，传非空数组时整体替换自定义标签；服务端维护的保留标签不受影响。

**key** `string` `必选`  |  标签键

`tags.key`

标签的键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

用于记录该标签分类的具体内容。

**title** `string`  |  会话标题

新的会话标题，最长 255 个字符。省略时保留原值；传入去除首尾空白后为空的字符串时清空标题

## 响应参数

**agent** `object`  |  智能体信息

创建会话时保存的智能体配置快照，包含该会话实际使用的模型、系统提示词、工具、MCP 服务和技能等配置。后续更新智能体不会影响该会话中的快照。

**created_at** `string`  |  创建时间

`agent.created_at`

智能体创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  智能体 ID

`agent.id`

会话当前使用的智能体 ID。

**name** `string`  |  智能体名称

`agent.name`

会话当前使用的智能体名称。

**type** `string`  |  对象类型

`agent.type`

对象类型，固定为 `agent`。

**updated_at** `string`  |  更新时间

`agent.updated_at`

智能体配置最后更新的时间，采用 RFC 3339 格式。

**version** `integer`  |  版本号

`agent.version`

会话当前使用的智能体版本号。

**base_agent** `string`  |  基础智能体类型

`agent.base_agent`

会话当前使用的基础 Agent 类型。

* `ark_agent_preview`：通用 Agent。

* `ultra_vision_agent_preview`：Seedance Managed Agent。

**context_management** `object[]`  |  上下文管理

`agent.context_management`

创建会话时冻结的上下文管理策略。Session 响应会在快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.description`

会话当前使用的智能体说明。

**display_name** `string`  |  显示名称

`agent.display_name`

会话当前使用的智能体显示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.mcp_servers`

会话当前使用的 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**metadata** `object`  |  自定义元数据

`agent.metadata`

创建智能体时设置的自定义键值对，服务端不定义固定子字段。

**model** `object`  |  模型配置

`agent.model`

会话当前使用的模型配置。

**id** `string`  |  模型或接入点 ID

`agent.model.id`

会话当前使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.model.reasoning_effort`

会话当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.model.service_tier`

会话当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.model.speed`

模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.model.thinking`

会话当前使用的思考模式。

**multiagent** `object`  |  多智能体配置

`agent.multiagent`

会话当前使用的多智能体配置。

**type** `string`  |  协作模式

`agent.multiagent.type`

多智能体协作模式。`multiagent_20261001` 使用 `subagents`；`coordinator` 使用 `agents`。

**agents** `object[]`  |  成员智能体

`agent.multiagent.agents`

当 `type` 为 `coordinator` 时，返回会话创建时冻结的成员智能体列表。

**type** `string`  |  引用类型

`agent.multiagent.agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.agents.version`

会话创建时冻结的成员智能体版本号。

**subagents** `object`  |  Subagent 配置

`agent.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回会话创建时冻结的 Subagent 配置。

**type** `string`  |  Subagent 开关

`agent.multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`agent.multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`agent.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`agent.multiagent.subagents.predefined_agents`

会话创建时为 `multiagent_20261001` 冻结的预定义 Agent 和 Self 列表。

* 被引用 Agent 使用 `multiagent_20261001` 时，可以在 Session 深度限制内继续冻结其下级成员。

* 被引用 Agent 使用 `coordinator` 时，按叶子成员处理。

**type** `string`  |  引用类型

`agent.multiagent.subagents.predefined_agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.subagents.predefined_agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.subagents.predefined_agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.subagents.predefined_agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.subagents.predefined_agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.subagents.predefined_agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.subagents.predefined_agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.subagents.predefined_agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.subagents.predefined_agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.subagents.predefined_agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.subagents.predefined_agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.subagents.predefined_agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.subagents.predefined_agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.subagents.predefined_agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.subagents.predefined_agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.subagents.predefined_agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.subagents.predefined_agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.subagents.predefined_agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.subagents.predefined_agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.subagents.predefined_agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.subagents.predefined_agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.subagents.predefined_agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.subagents.predefined_agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.subagents.predefined_agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.subagents.predefined_agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.subagents.predefined_agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.subagents.predefined_agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.subagents.predefined_agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.subagents.predefined_agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.subagents.predefined_agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.subagents.predefined_agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.subagents.predefined_agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.subagents.predefined_agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.subagents.predefined_agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.subagents.predefined_agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.subagents.predefined_agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.subagents.predefined_agents.version`

会话创建时冻结的成员智能体版本号。

**scene** `string`  |  场景标记

`agent.scene`

会话智能体快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  Skill 列表

`agent.skills`

会话当前使用的 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.system`

会话当前使用的系统提示词。

**tools** `object[]`  |  工具列表

`agent.tools`

会话当前使用的工具配置列表。

**type** `string`  |  工具类型

`agent.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.tools.name`

会话创建时冻结的自定义工具名称。

**created_at** `string`  |  创建时间

会话创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  会话 ID

会话唯一标识符，格式为 `sesn-xxxxx`。

**stats** `object`  |  时长统计

会话的累计运行时长与生命周期总时长。

**active_seconds** `number`  |  累计运行时长

`stats.active_seconds`

会话处于运行状态的累计秒数，与 `usage.active_seconds` 相同。

仅统计已结束的运行区间；当前尚未结束的 `running` 区间暂不计入。

**duration_seconds** `number`  |  会话总时长

`stats.duration_seconds`

会话从创建到当前查询时刻的总时长，单位为秒。会话终止后，返回从创建到终止的时长。

**status** `string`  |  会话状态

会话运行状态。可选值：`idle`、`running`、`terminated`、`rescheduling`、`initializing`、`failed`、`upgrading`。

**type** `string`  |  对象类型

对象类型，固定为`session`

**updated_at** `string`  |  更新时间

会话信息最后更新的时间，采用 RFC 3339 格式。

**archived_at** `string`  |  归档时间

会话首次归档的时间，采用 RFC 3339 格式的 UTC 时间。调用归档接口时，服务端会将 `idle` 会话转为 `terminated`。

> **说明**

> 对于归档功能上线前已经终止的历史会话，服务端无法还原原始终止时间，因此可能不返回该字段。

**deployment_id** `string`  |  部署 ID

用于创建该会话的 Deployment ID。通过 Deployment 创建会话时返回；通过 Sessions API 直接创建时不返回。

**environment** `object`  |  环境信息

当前会话实际使用的环境配置。后续修改原环境不会自动改变该会话。

**created_at** `string`  |  创建时间

`environment.created_at`

环境创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  环境 ID

`environment.id`

环境唯一标识符

**name** `string`  |  环境名称

`environment.name`

环境名称，用于在环境列表和会话配置中区分该环境。

**type** `string`  |  对象类型

`environment.type`

会话环境快照类型。`environment` 表示直接使用基础 Environment；`environment_with_overrides` 表示当前会话使用了环境配置覆写。

**updated_at** `string`  |  更新时间

`environment.updated_at`

环境配置最后更新的时间，采用 RFC 3339 格式。

**config** `object`  |  环境配置

`environment.config`

环境运行配置，包含运行类型、网络策略、依赖包与环境变量

**type** `string`  |  环境类型

`environment.config.type`

会话运行环境类型：`cloud` 表示平台托管环境，`self_hosted` 表示用户自托管环境。

**build_script** `string`  |  构建脚本

`environment.config.build_script`

在依赖包安装后执行的构建脚本；为空表示未配置构建脚本。

**env** `object`  |  环境变量

`environment.config.env`

会话运行环境中的环境变量键值对

**networking** `object`  |  出网策略

`environment.config.networking`

容器出网策略配置

**type** `string`  |  出网策略类型

`environment.config.networking.type`

会话当前使用的出网策略。可选值：`unrestricted`、`limited`。

**allow_package_managers** `boolean`  |  允许包管理器

`environment.config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

**allowed_hosts** `string[]`  |  允许的主机

`environment.config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。最多 64 个域名。

**packages** `object`  |  依赖包配置

`environment.config.packages`

启动时预装的依赖包配置

**apt** `string[]`  |  apt 包

`environment.config.packages.apt`

会话环境启动时通过 apt 预装的系统包列表。

**cargo** `string[]`  |  Cargo 包

`environment.config.packages.cargo`

会话环境启动时通过 Cargo 预装的 Rust crate 列表。

**gem** `string[]`  |  gem 包

`environment.config.packages.gem`

会话环境启动时通过 RubyGems 预装的 Ruby 包列表。

**go** `string[]`  |  Go 模块

`environment.config.packages.go`

会话环境启动时通过 Go 工具链预装的模块依赖列表。

**npm** `string[]`  |  npm 包

`environment.config.packages.npm`

会话环境启动时通过 npm 预装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`environment.config.packages.pip`

会话环境启动时通过 pip 预装的 Python 包列表。

**type** `string`  |  配置类型

`environment.config.packages.type`

依赖包配置的类型标识，固定为 `packages`。

**setup_script** `string`  |  启动脚本

`environment.config.setup_script`

会话运行环境启动时执行的初始化脚本；留空或未设置表示不执行脚本

**spec** `string` `默认值 1x`  |  运行规格

`environment.config.spec`

会话使用的运行规格，控制沙箱的 CPU 与内存配置。可选值：`1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`environment.config.template_id`

会话环境当前使用的逻辑模板 ID。`base` 表示常规执行模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`environment.config.tos`

智能体产物持久化存储配置。为空表示未配置用户 Bucket，产物落到方舟公共 TOS

**bucket** `string`  |  TOS 桶

`environment.config.tos.bucket`

会话环境快照中保存的用户 TOS 存储桶名称。

**prefix** `string`  |  对象前缀

`environment.config.tos.prefix`

会话环境快照中保存的对象存储目录前缀。

**description** `string`  |  环境描述

`environment.description`

环境描述，用于说明环境的用途、网络策略、依赖包等配置

**metadata** `object`  |  自定义元数据

`environment.metadata`

用户自定义元数据

**overridden_fields** `string[]`  |  覆写字段

`environment.overridden_fields`

当前会话相对基础 Environment 实际覆写的 `config` 子字段名称列表。仅在 *type* 为 `environment_with_overrides` 且存在覆写字段时返回。

**scene** `string`  |  场景标记

`environment.scene`

环境快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**tag** `string`  |  资源来源

`environment.tag`

会话环境快照的来源类型。`template` 表示会话使用了平台预置模板，`environment` 表示使用了账号下创建的 Environment。

**template_version** `string`  |  模板版本

`environment.template_version`

会话环境快照对应的模板版本号；使用预置模板时返回，使用普通 Environment 时不返回。

**environment_id** `string`  |  环境 ID

会话实际使用的 Environment ID。独立沙箱模式下不返回此字段。

**resources** `object[]`  |  资源列表

更新后会话当前挂载到运行环境的资源列表。

文件资源 `object`

通过 Files API 上传并挂载到会话的文件。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `file`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

文件访问权限，固定为 `read_only`。

**file_id** `string`  |  文件 ID

`resources.file_id`

当前可用的文件 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

文件在会话运行环境中的完整挂载路径。

记忆库资源 `object`

挂载到会话的记忆库。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对记忆库的访问权限。

* `read_only`：智能体只能读取记忆库。

* `read_write`：智能体可以读取和修改记忆库。

**instructions** `string`  |  使用指导

`resources.instructions`

会话当前用于该记忆库的使用指导。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

挂载到会话的记忆库 ID。

TOS 资源 `object`

挂载到会话的 TOS 对象目录。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `tos`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对 TOS 目录的访问权限。可选值：`read_only`、`read_write`。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

TOS 目录在会话运行环境中的挂载路径。创建会话时未指定挂载路径，则不返回该字段。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

TOS 挂载源所在的存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

TOS 中已挂载目录的对象前缀。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

TOS 挂载源所在地域的 Region ID。

**sandbox** `object`  |  独立沙箱绑定

创建时绑定的独立沙箱实例信息。仅当会话绑定了独立沙箱时返回。

**sandbox_id** `string`  |  沙箱实例 ID

`sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。一个 Session 同一时间只能绑定一个沙箱实例。

**scene** `string`  |  会话场景

会话场景标记。

* `default`：普通会话。

* `dreams`：用于 Dream 记忆整理任务的会话。

**tags** `object[]`  |  标签列表

当前完整标签数组，每项包含 `key` 和可选的 `value`。

**key** `string`  |  标签键

`tags.key`

标签的键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

用于记录该标签分类的具体内容。

**title** `string`  |  会话标题

会话标题，用于快速识别和检索

**vault_ids** `string[] / null`  |  保管库 ID 列表

会话可访问的保管库 ID 数组

---

<a id="doc-2673930"></a>

## Sessions / 升级会话

> 来源：[https://docs.volcengine.com/docs/82379/2673930?lang=zh](https://docs.volcengine.com/docs/82379/2673930?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/upgrades`

保留同一会话并刷新其当前使用的智能体、环境或保管库配置。升级会保留原会话 ID 和已有会话内容，不能换绑其他智能体、环境或保管库。

会话必须满足以下条件才能升级：

* 当前状态为 `idle`。

* 上一轮以 `end_turn` 结束。

* 所有线程都已结束当前工作，没有处于 `running` 或 `rescheduling` 状态的线程。

* 没有等待处理的跨线程任务、结果回调、工具授权或工具结果。

* 当前没有其他升级请求。

* 会话和要刷新的智能体、Environment 均未归档。

会话中冻结的 `context_management` 不能通过本接口修改，升级其他 Agent 配置时仍保留原策略。需要使用新的上下文管理策略时，请更新 Agent 后创建新会话。

刷新 Environment 配置时，本接口不会修改环境模板、资源规格或预构建脚本。需要切换这些配置时，先更新或新建 Environment，再创建新的 Session。

请求受理后，会话状态变为 `upgrading`。请轮询 [查询会话详情](https://ark.volcengine.com/region:cn-beijing/docs/get-session-api)，等待状态恢复为 `idle` 后再继续发送事件。多智能体会话还可以通过 [查询线程列表](https://ark.volcengine.com/region:cn-beijing/docs/list-threads-api) 检查各线程状态。

根据目标选择接口：

* 保留同一会话并刷新当前智能体、环境或保管库配置时，使用本接口。

* **只修改标题或标签**：使用 [更新会话标题和标签](https://ark.volcengine.com/region:cn-beijing/docs/update-session-api)。

* **需要新会话或更换绑定资源**：使用 [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api)。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

要升级的会话 ID，形如 `sesn-...`。

### Body 参数

**agent** `object`  |  智能体配置

会话升级后使用的智能体配置。`id` 必须与当前会话的智能体 ID 相同，形如 `agent-...`。

**id** `string` `必选`  |  智能体 ID

`agent.id`

智能体 ID，形如 `agent-...`；必须与当前会话的智能体 ID 一致。

**type** `string` `必选`  |  对象类型

`agent.type`

固定为 `agent_with_upgrades`。

**display_name** `string`  |  显示名称

`agent.display_name`

升级后使用的智能体展示名称。省略时保留当前值。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.mcp_servers`

升级后使用的 MCP 服务列表。省略时保留当前配置，传入 `[]` 时清空，传入非空数组时整体替换。

**name** `string` `必选`  |  MCP 服务名称

`agent.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string` `必选`  |  MCP 接入方式

`agent.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string` `必选`  |  MCP 服务地址

`agent.mcp_servers.url`

MCP 服务访问地址。同一智能体内不能配置重复的地址。

**model** `object`  |  模型配置

`agent.model`

会话升级后使用的模型配置。支持切换模型或推理接入点，以及调整运行参数和自定义模型服务配置；省略子字段时保留当前值。

**id** `string`  |  模型或接入点 ID

`agent.model.id`

目标模型 ID 或推理接入点 ID，例如 `doubao-seed-2-0-pro-260215` 或 `ep-20260907123456-abcd1`。

目标模型或推理接入点必须属于当前项目，并支持用于智能体。以下情况返回 400：

* ID 为空。

* 资源不可用、元信息缺失或不属于当前项目。

* 目标模型不支持用于智能体。

目标模型未开通时返回 403 `ModelNotOpen`。

变更 `id` 时，服务端会重新校验模型参数。未指定的参数继续使用升级前的值。

**reasoning_effort** `string`  |  推理努力程度

`agent.model.reasoning_effort`

升级后模型使用的推理努力程度。

**service_tier** `string`  |  服务档位

`agent.model.service_tier`

升级后模型调用使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.model.speed`

模型推理速度档位。省略时保留当前值。可选值：`standard`、`fast`。

**thinking** `string`  |  思考配置

`agent.model.thinking`

升级后模型使用的思考模式配置。

**multiagent** `object`  |  多 Agent 配置

`agent.multiagent`

升级后使用的多 Agent 配置：

* 省略：保留当前配置。

* 传 `null`：清空配置，切换为单 Agent。

* 传对象：更新当前配置。已使用 `multiagent_20261001` 的 Session 可以更新该配置，单 Agent 或 `coordinator` 可以切换为 `multiagent_20261001`；不允许 `multiagent_20261001` 切换回 `coordinator`。

**type** `string` `必选`  |  协作模式

`agent.multiagent.type`

多智能体协作模式：

* `multiagent_20261001`：使用 `subagents`。

* `coordinator`：使用 `agents`。

当前 Session 已使用 `multiagent_20261001` 时，不能切换回 `coordinator`。

**agents** `object[]`  |  成员智能体

`agent.multiagent.agents`

`coordinator` 使用该字段配置成员智能体列表，支持预定义 Agent 和 Self，最多 20 项；传入 `[]` 时清空列表。`multiagent_20261001` 不使用该字段。

**type** `string` `必选`  |  成员来源

`agent.multiagent.agents.type`

成员来源。`agent` 表示引用当前账号和项目中的已有 Agent；`self` 表示复用当前主 Agent。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不填写 `id` 和 `version`。

**id** `string`  |  智能体 ID

`agent.multiagent.agents.id`

成员智能体 ID。当 `type` 为 `agent` 时必填；当 `type` 为 `self` 时省略。

**version** `integer`  |  智能体版本

`agent.multiagent.agents.version`

成员智能体版本号，仅当 `type` 为 `agent` 时生效。省略时使用最新版本。

**subagents** `object`  |  Subagent 配置

`agent.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，使用该字段配置 Subagent；`type` 为 `coordinator` 时省略。

**type** `string` `必选`  |  Subagent 开关

`agent.multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`agent.multiagent.subagents.inline_agents`

Inline Agent 配置。省略时保留当前值；切换为 `multiagent_20261001` 时默认启用。

**type** `string` `必选`  |  Inline Agent 开关

`agent.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`agent.multiagent.subagents.predefined_agents`

预定义 Agent 和 Self 列表，最多 20 项。省略时保留当前列表，传入 `[]` 时清空。

* 被引用 Agent 使用 `multiagent_20261001` 时，可以在 Session 深度限制内继续冻结其下级成员。

* 被引用 Agent 使用 `coordinator` 时，按叶子成员处理。

**type** `string` `必选`  |  成员来源

`agent.multiagent.subagents.predefined_agents.type`

成员来源。`agent` 表示引用当前账号和项目中的已有 Agent；`self` 表示复用当前主 Agent。Self 可用于 `multiagent_20261001.predefined_agents` 和 `coordinator.agents`；使用 Self 时不填写 `id` 和 `version`。

**id** `string`  |  智能体 ID

`agent.multiagent.subagents.predefined_agents.id`

成员智能体 ID。当 `type` 为 `agent` 时必填；当 `type` 为 `self` 时省略。

**version** `integer`  |  智能体版本

`agent.multiagent.subagents.predefined_agents.version`

成员智能体版本号，仅当 `type` 为 `agent` 时生效。省略时使用最新版本。

**skills** `object[]`  |  Skill 列表

`agent.skills`

升级后使用的 Skill 列表。省略时保留当前配置，传入 `[]` 时清空，传入非空数组时整体替换。

**type** `string` `必选`  |  Skill 来源

`agent.skills.type`

Skill 来源。

* `ark`：方舟预置 Skill。

* `skill_hub`：来自 Skill Hub 的公共 Skill。

* `custom`：当前账号通过 Skills API 创建的自定义 Skill。

**skill_id** `string`  |  Skill ID

`agent.skills.skill_id`

要绑定的 Skill ID。

**version** `string`  |  Skill 版本

`agent.skills.version`

要绑定的 Skill 版本号。省略时使用该 Skill 的最新版本。

**system** `string`  |  系统提示词

`agent.system`

升级后使用的系统提示词。省略时保留当前值。

**tools** `object[]`  |  工具列表

`agent.tools`

升级后使用的工具列表。省略时保留当前配置，传入 `[]` 时清空，传入非空数组时整体替换。

**type** `string` `必选`  |  工具类型

`agent.tools.type`

工具类型。

* `agent_toolset_20260916`：使用方舟内置的基础工具集。

* `agent_toolset_multimodal_20260825`：使用多模态生成与搜索工具。

* `mcp_toolset`：使用指定 MCP 服务提供的工具。

* `custom`：使用由客户端执行的自定义工具。

   可选值：`agent_toolset_20260401`、`agent_toolset_20260701`、`agent_toolset_20260916`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置列表

`agent.tools.configs`

按工具名称设置工具的启用状态、权限策略和工具模型。

**name** `string` `必选`  |  工具名称

`agent.tools.configs.name`

工具配置对应的工具名称。

**enabled** `boolean`  |  是否启用

`agent.tools.configs.enabled`

是否启用此工具。

**models** `object[]`  |  工具模型列表

`agent.tools.configs.models`

图片生成或视频生成工具使用的模型 ID 或推理接入点 ID 列表。目标模型必须已在当前项目中开通，并支持对应工具。

> **说明**

> 最多填写 10 项，且同一工具配置内的模型 ID 或推理接入点 ID 不能重复。配置多项时，必须且只能将一项的 `default` 设置为 `true`。

**id** `string` `必选`  |  模型或接入点 ID

`agent.tools.configs.models.id`

图片生成或视频生成工具调用的模型 ID 或推理接入点 ID。

**default** `boolean` `默认值 false`  |  是否为默认模型

`agent.tools.configs.models.default`

是否作为该工具的默认模型。配置多项时，必须且只能将一项设置为 `true`。

**name** `string`  |  模型名称

`agent.tools.configs.models.name`

模型名称，仅用于展示，可省略。

**version** `string`  |  模型版本

`agent.tools.configs.models.version`

模型版本，仅用于展示，可省略。

**permission_policy** `object`  |  权限策略

`agent.tools.configs.permission_policy`

该工具使用的调用许可策略。

**type** `string` `必选`  |  策略类型

`agent.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.tools.default_config`

未在 `configs` 中单独配置的工具所使用的默认启用状态和权限策略。

**enabled** `boolean`  |  是否启用

`agent.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string` `必选`  |  策略类型

`agent.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具描述

`agent.tools.description`

说明自定义工具的功能和适用场景，供模型判断何时调用该工具。

**input_schema** `object`  |  输入参数定义

`agent.tools.input_schema`

定义自定义工具的输入参数及其约束。

**properties** `object`  |  参数属性定义

`agent.tools.input_schema.properties`

自定义工具输入参数的 JSON Schema `properties` 对象。键为参数名，值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.tools.input_schema.required`

自定义工具输入中必填的参数名称列表。每个名称必须与 `properties` 中定义的参数名称一致。

**type** `string` `默认值 object`  |  Schema 类型

`agent.tools.input_schema.type`

JSON Schema 的顶层类型，仅支持 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.tools.mcp_server_name`

`mcp_toolset` 工具引用的 MCP 服务名称，必须与 `mcp_servers[].name` 一致。

**name** `string`  |  自定义工具名称

`agent.tools.name`

> **说明**

> `type` 为 `custom` 时必填。只能包含字母、数字、下划线和连字符，且同一 Agent 内不能重复。

**version** `integer`  |  版本号

`agent.version`

目标智能体版本号。与创建会话不同，省略或传入 `0` 表示继续使用当前会话的智能体配置，不会自动切换到最新版本。

* 如需切换，请显式提供正整数版本号。

* 指定版本时，先使用该版本保存的配置，再应用本次请求中提供的同名字段。

**environment** `object`  |  环境配置

当前会话所用环境的引用，用于刷新该环境的最新配置。`id` 用于确认要刷新的环境，必须与会话当前绑定的环境 ID 相同。

**id** `string` `必选`  |  环境 ID

`environment.id`

环境 ID，形如 `env-...`；必须与当前会话的环境 ID 一致。

**type** `string` `必选`  |  对象类型

`environment.type`

固定为 `environment_with_upgrades`。

**config** `object`  |  环境配置变更

`environment.config`

会话运行环境的配置变更。云端环境支持替换出网策略、追加依赖包、合并环境变量和替换初始化脚本；自托管环境不接受这些运行时字段。

**env** `object`  |  环境变量

`environment.config.env`

要追加或更新的环境变量，以字符串键值对形式传入。服务端与当前配置合并，同名变量使用本次请求中的值。

**networking** `object`  |  出网策略

`environment.config.networking`

本次升级后要使用的容器出网策略。省略时保留当前策略，传入时整体替换。升级请求只改出网策略时，部分已有会话会返回 403 OperationDenied.SandboxNetworkingUpgradeNotSupported，表示该会话的沙箱不支持原地更新网络规则。此时可创建新 Session 来使用新的出网策略。

**type** `string` `必选`  |  出网策略类型

`environment.config.networking.type`

Environment 使用的容器出网策略类型。可选值：`unrestricted`、`limited`。

> **说明**

* > `unrestricted` 表示不限制出网目标，但仍受平台通用安全拦截策略约束。

* > `limited` 表示只允许访问平台运行必需的 DNS/IP 规则、`allowed_hosts` 中的域名，以及开启 `allow_package_managers` 后追加的软件源域名。

* > `limited` 为失败关闭策略：未配置放行域名时，沙箱仍可正常启动，但对外网络访问会被全部禁止。

**allow_package_managers** `boolean`  |  包管理器访问

`environment.config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

> **说明**

> 开启后，平台会在 `limited` 出网规则中追加包管理器软件源域名，用于安装 `apt`、`cargo`、`gem`、`go`、`npm`、`pip` 依赖。关闭或省略时，`packages` 中声明的依赖不会自动放行外部软件源。

> 如果平台侧未配置包管理器软件源域名，开启该字段会导致请求失败。

**allowed_hosts** `string[]`  |  允许的主机

`environment.config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。

> **说明**

* > 仅支持裸域名或最左侧通配符域名，例如 `example.com`、`*.example.com`。

* > 不支持 URL、端口、路径、查询参数、IP 地址、`localhost`，也不支持中间通配符或多级通配符。

* > 最多 64 个域名。省略或传空数组时，不额外放行外部域名。

**packages** `object`  |  依赖包

`environment.config.packages`

要追加或更新的依赖包。服务端按包名与当前配置合并：同名包使用本次请求中的版本，新包追加到现有列表。

**apt** `string[]`  |  APT 软件包

`environment.config.packages.apt`

apt 依赖。

**cargo** `string[]`  |  Cargo 包

`environment.config.packages.cargo`

cargo 依赖。

**gem** `string[]`  |  Ruby Gem 包

`environment.config.packages.gem`

gem 依赖。

**go** `string[]`  |  Go 模块

`environment.config.packages.go`

go module 依赖。

**npm** `string[]`  |  npm 包

`environment.config.packages.npm`

npm 依赖。

**pip** `string[]`  |  Python 包

`environment.config.packages.pip`

pip 依赖。

**type** `string`  |  配置类型

`environment.config.packages.type`

固定为 `packages`。

**setup_script** `string`  |  启动脚本

`environment.config.setup_script`

升级后使用的初始化脚本。省略时保留当前值，传入空字符串时清空。

**type** `string`  |  运行环境类型

`environment.config.type`

运行环境类型。省略时沿用当前会话的环境类型；如需显式填写，只能填写当前环境的类型：云环境填写 `cloud`，自托管环境填写 `self_hosted`。升级不支持切换环境类型，填写与当前环境不一致的值会返回 403 `OperationDenied.EnvironmentTypeMismatch`。

**sandbox** `object`  |  独立沙箱绑定

已绑定独立沙箱的会话，升级时必须传入当前绑定的 `sandbox_id` 以校验绑定关系。指定 `sandbox` 时，不能再同时传入 `environment`、`environment_id` 或 `resources`；同时传入时，服务端返回 400 `InvalidParameter`。

未绑定独立沙箱的会话不需要传入此字段。

**sandbox_id** `string` `必选`  |  沙箱实例 ID

`sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。

**vault_ids** `string[]`  |  保管库 ID 列表

当前会话绑定的保管库 ID 列表，用于重新加载这些保管库中的凭证配置，不会改变会话与保管库的绑定关系。

传入的 ID 集合必须与当前绑定一致，不考虑顺序和重复项。

省略该字段表示保持现有绑定不变。传入 `[]` 仅适用于当前会话未绑定 Vault 的情况。

## 响应参数

**agent** `object`  |  智能体配置

会话升级后的智能体配置。请求中包含 `agent` 时返回刷新后的配置；未包含 `agent` 时返回升级前沿用的配置。

**created_at** `string`  |  创建时间

`agent.created_at`

智能体创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  智能体 ID

`agent.id`

会话当前使用的智能体 ID。

**name** `string`  |  智能体名称

`agent.name`

会话当前使用的智能体名称。

**type** `string`  |  对象类型

`agent.type`

对象类型，固定为 `agent`。

**updated_at** `string`  |  更新时间

`agent.updated_at`

智能体配置最后更新的时间，采用 RFC 3339 格式。

**version** `integer`  |  版本号

`agent.version`

会话当前使用的智能体版本号。

**base_agent** `string`  |  基础智能体类型

`agent.base_agent`

当前配置使用的基础 Agent 类型。

* `ark_agent_preview`：通用 Agent。

* `ultra_vision_agent_preview`：Seedance Managed Agent。

**context_management** `object[]`  |  上下文管理

`agent.context_management`

创建会话时冻结的上下文管理策略，升级会话时不能修改该字段。Session 响应会在快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.description`

会话当前使用的智能体说明。

**display_name** `string`  |  显示名称

`agent.display_name`

会话当前使用的智能体显示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.mcp_servers`

当前 Session 使用的 MCP server 配置列表。

**name** `string`  |  MCP 服务名称

`agent.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**metadata** `object`  |  自定义元数据

`agent.metadata`

创建智能体时设置的自定义键值对，服务端不定义固定子字段。

**model** `object`  |  模型配置

`agent.model`

当前 Session 实际使用的模型配置。

**id** `string`  |  模型或接入点 ID

`agent.model.id`

会话当前使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.model.reasoning_effort`

会话当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.model.service_tier`

会话当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.model.speed`

模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.model.thinking`

会话当前使用的思考模式。

**multiagent** `object`  |  多智能体配置

`agent.multiagent`

当前 Session 使用的多 Agent 配置。

**type** `string`  |  协作模式

`agent.multiagent.type`

多智能体协作模式。`multiagent_20261001` 使用 `subagents`；`coordinator` 使用 `agents`。

**agents** `object[]`  |  成员智能体

`agent.multiagent.agents`

当 `type` 为 `coordinator` 时，返回会话创建时冻结的成员智能体列表。

**type** `string`  |  引用类型

`agent.multiagent.agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.agents.context_management`

创建会话时冻结的成员智能体上下文管理策略，升级会话时不能修改该字段。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.agents.version`

会话创建时冻结的成员智能体版本号。

**subagents** `object`  |  Subagent 配置

`agent.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回会话创建时冻结的 Subagent 配置。

**type** `string`  |  Subagent 开关

`agent.multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`agent.multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`agent.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`agent.multiagent.subagents.predefined_agents`

会话创建时为 `multiagent_20261001` 冻结的预定义 Agent 和 Self 列表。

* 被引用 Agent 使用 `multiagent_20261001` 时，可以在 Session 深度限制内继续冻结其下级成员。

* 被引用 Agent 使用 `coordinator` 时，按叶子成员处理。

**type** `string`  |  引用类型

`agent.multiagent.subagents.predefined_agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.subagents.predefined_agents.context_management`

创建会话时冻结的成员智能体上下文管理策略，升级会话时不能修改该字段。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.subagents.predefined_agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.subagents.predefined_agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.subagents.predefined_agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.subagents.predefined_agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.subagents.predefined_agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.subagents.predefined_agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.subagents.predefined_agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.subagents.predefined_agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.subagents.predefined_agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.subagents.predefined_agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.subagents.predefined_agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.subagents.predefined_agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.subagents.predefined_agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.subagents.predefined_agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.subagents.predefined_agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.subagents.predefined_agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.subagents.predefined_agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.subagents.predefined_agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.subagents.predefined_agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.subagents.predefined_agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.subagents.predefined_agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.subagents.predefined_agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.subagents.predefined_agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.subagents.predefined_agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.subagents.predefined_agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.subagents.predefined_agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.subagents.predefined_agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.subagents.predefined_agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.subagents.predefined_agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.subagents.predefined_agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.subagents.predefined_agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.subagents.predefined_agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.subagents.predefined_agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.subagents.predefined_agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.subagents.predefined_agents.version`

会话创建时冻结的成员智能体版本号。

**scene** `string`  |  场景标记

`agent.scene`

会话智能体快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  Skill 列表

`agent.skills`

当前 Session 使用的 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.system`

会话当前使用的系统提示词。

**tools** `object[]`  |  工具列表

`agent.tools`

当前 Session 使用的工具配置列表，字段结构与 Agent 对象中的 `tools` 一致。

**type** `string`  |  工具类型

`agent.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.tools.name`

会话创建时冻结的自定义工具名称。

**created_at** `string`  |  创建时间

会话创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  会话 ID

会话 ID，形如 `sesn-...`，与请求中的 `session_id` 相同。

**stats** `object`  |  时长统计

会话的累计运行时长与生命周期总时长。

**active_seconds** `number`  |  累计运行时长

`stats.active_seconds`

会话处于运行状态的累计秒数，与 `usage.active_seconds` 相同。

仅统计已结束的运行区间；当前尚未结束的 `running` 区间暂不计入。

**duration_seconds** `number`  |  会话总时长

`stats.duration_seconds`

会话从创建到当前查询时刻的总时长，单位为秒。会话终止后，返回从创建到终止的时长。

**status** `string`  |  会话状态

会话运行状态。请求受理后返回 `upgrading`；等待状态恢复为 `idle` 后再继续发送事件。取值：`idle` / `running` / `terminated` / `rescheduling` / `initializing` / `failed` / `upgrading`。

**type** `string`  |  对象类型

固定为 `session`。

**updated_at** `string`  |  更新时间

会话信息最后更新的时间，采用 RFC 3339 格式。

**archived_at** `string`  |  归档时间

会话首次归档的时间，采用 RFC 3339 格式的 UTC 时间。调用归档接口时，服务端会将 `idle` 会话转为 `terminated`。

> **说明**

> 对于归档功能上线前已经终止的历史会话，服务端无法还原原始终止时间，因此可能不返回该字段。

**deployment_id** `string`  |  部署 ID

用于创建该会话的 Deployment ID。通过 Deployment 创建会话时返回；通过 Sessions API 直接创建时不返回。

**environment** `object`  |  环境配置

当前会话实际使用的环境配置。后续修改原环境不会自动改变该会话。

**created_at** `string`  |  创建时间

`environment.created_at`

环境创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  环境 ID

`environment.id`

会话当前使用的 Environment ID。

**name** `string`  |  环境名称

`environment.name`

会话当前使用的环境名称。

**type** `string`  |  对象类型

`environment.type`

会话环境快照类型。`environment` 表示直接使用基础 Environment；`environment_with_overrides` 表示当前会话使用了环境配置覆写。

**updated_at** `string`  |  更新时间

`environment.updated_at`

环境配置最后更新的时间，采用 RFC 3339 格式。

**config** `object`  |  环境配置

`environment.config`

当前会话使用的环境配置。

**type** `string`  |  环境类型

`environment.config.type`

运行环境类型。可选值：`cloud`、`self_hosted`。

**build_script** `string`  |  构建脚本

`environment.config.build_script`

在依赖包安装后执行的构建脚本；为空表示未配置构建脚本。

**env** `object`  |  环境变量

`environment.config.env`

会话运行环境中的环境变量键值对。

**networking** `object`  |  出网策略

`environment.config.networking`

容器出网策略。

**type** `string`  |  出网策略类型

`environment.config.networking.type`

会话当前使用的出网策略。可选值：`unrestricted`、`limited`。

**allow_package_managers** `boolean`  |  允许包管理器

`environment.config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

**allowed_hosts** `string[]`  |  允许的主机

`environment.config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。

**packages** `object`  |  依赖包配置

`environment.config.packages`

启动时预装的依赖包。

**apt** `string[]`  |  apt 包

`environment.config.packages.apt`

会话环境启动时通过 apt 预装的系统包列表。

**cargo** `string[]`  |  Cargo 包

`environment.config.packages.cargo`

会话环境启动时通过 Cargo 预装的 Rust crate 列表。

**gem** `string[]`  |  gem 包

`environment.config.packages.gem`

会话环境启动时通过 RubyGems 预装的 Ruby 包列表。

**go** `string[]`  |  Go 模块

`environment.config.packages.go`

会话环境启动时通过 Go 工具链预装的模块依赖列表。

**npm** `string[]`  |  npm 包

`environment.config.packages.npm`

会话环境启动时通过 npm 预装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`environment.config.packages.pip`

会话环境启动时通过 pip 预装的 Python 包列表。

**type** `string`  |  配置类型

`environment.config.packages.type`

依赖包配置的类型标识，固定为 `packages`。

**setup_script** `string`  |  启动脚本

`environment.config.setup_script`

会话运行环境启动时执行的初始化脚本。

**spec** `string` `默认值 1x`  |  运行规格

`environment.config.spec`

会话使用的运行规格，控制沙箱的 CPU 与内存配置。可选值：`1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`environment.config.template_id`

会话环境当前使用的逻辑模板 ID。`base` 表示常规执行模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`environment.config.tos`

Environment outputs 的 TOS 存储配置。

**bucket** `string`  |  TOS 桶

`environment.config.tos.bucket`

会话环境快照中保存的用户 TOS 存储桶名称。

**prefix** `string`  |  对象前缀

`environment.config.tos.prefix`

会话环境快照中保存的对象存储目录前缀。

**description** `string`  |  环境说明

`environment.description`

会话当前使用的环境说明。

**metadata** `object`  |  自定义元数据

`environment.metadata`

用户自定义元数据。

**overridden_fields** `string[]`  |  覆写字段

`environment.overridden_fields`

当前会话相对基础 Environment 实际覆写的 `config` 子字段名称列表。仅在 *type* 为 `environment_with_overrides` 且存在覆写字段时返回。

**scene** `string`  |  场景标记

`environment.scene`

环境快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**tag** `string`  |  资源来源

`environment.tag`

会话环境快照的来源类型。`template` 表示会话使用了平台预置模板，`environment` 表示使用了账号下创建的 Environment。

**template_version** `string`  |  模板版本

`environment.template_version`

会话环境快照对应的模板版本号；使用预置模板时返回，使用普通 Environment 时不返回。

**environment_id** `string`  |  环境 ID

升级后会话实际使用的 Environment ID。独立沙箱模式下不返回此字段。

**resources** `object[]`  |  资源列表

升级后会话当前挂载到运行环境的资源列表。

文件资源 `object`

通过 Files API 上传并挂载到会话的文件。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `file`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

文件访问权限，固定为 `read_only`。

**file_id** `string`  |  文件 ID

`resources.file_id`

当前可用的文件 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

文件在会话运行环境中的完整挂载路径。

记忆库资源 `object`

挂载到会话的记忆库。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对记忆库的访问权限。

* `read_only`：智能体只能读取记忆库。

* `read_write`：智能体可以读取和修改记忆库。

**instructions** `string`  |  使用指导

`resources.instructions`

会话当前用于该记忆库的使用指导。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

挂载到会话的记忆库 ID。

TOS 资源 `object`

挂载到会话的 TOS 对象目录。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `tos`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对 TOS 目录的访问权限。可选值：`read_only`、`read_write`。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

TOS 目录在会话运行环境中的挂载路径。创建会话时未指定挂载路径，则不返回该字段。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

TOS 挂载源所在的存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

TOS 中已挂载目录的对象前缀。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

TOS 挂载源所在地域的 Region ID。

**sandbox** `object`  |  独立沙箱绑定

会话绑定的独立沙箱实例信息。仅当会话绑定了独立沙箱时返回。

**sandbox_id** `string`  |  沙箱实例 ID

`sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。

**scene** `string`  |  会话场景

会话场景标记。

* `default`：普通会话。

* `dreams`：用于 Dream 记忆整理任务的会话。

**tags** `object[]`  |  标签列表

会话标签，用于业务侧检索与分组。

**key** `string`  |  标签键

`tags.key`

标签键，用于分类和检索

**value** `string`  |  标签值

`tags.value`

用于记录该标签分类的具体内容。

**title** `string`  |  会话标题

升级后的会话标题，用于识别和检索该会话。

**vault_ids** `string[] / null`  |  保管库 ID 列表

升级后会话可访问的保管库 ID 列表。智能体可在运行过程中使用其中的凭证。

---

<a id="doc-2798354"></a>

## Sessions / 归档会话

> 来源：[https://docs.volcengine.com/docs/82379/2798354?lang=zh](https://docs.volcengine.com/docs/82379/2798354?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/archive`

任务结束后，如果需要释放运行资源并保留会话配置和运行记录供查询，调用本接口归档会话。活跃会话的 `status` 必须为 `idle`（空闲）；其他活跃状态不满足归档条件，接口返回 400 `InvalidAction`。如果服务端检测到状态为 `queued`（排队中）或 `running`（运行中）的工具任务，也会返回 `InvalidAction`；请等待任务结束或取消任务后重试。

`status` 为 `idle` 的会话归档成功后，服务端将其设为 `terminated`（已终止），在 `archived_at` 记录首次进入该状态的时间，并开始回收运行资源。

`status` 已为 `terminated` 的会话也可以调用本接口。重复调用时，已有的 `archived_at` 保持不变；对于归档功能上线前已经终止且缺少 `archived_at` 的历史会话，服务端不会用本次调用时间补写。

归档后的会话不能再更新、升级或写入事件，但配置和运行记录仍可查询。重复归档不会延长事件、Trace 记录以及图片、视频等媒体数据的保留期。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

要归档的会话 ID，以 `sesn-` 开头。可从创建会话响应或会话列表中获取。

### Body 参数

**sandbox** `object`  |  独立沙箱绑定

已绑定独立沙箱的会话，归档时需传入当前绑定的 `sandbox_id` 以校验绑定关系。绑定的独立沙箱实例不因 Session 归档而暂停或删除。

未绑定独立沙箱的会话，请求正文可省略。

**sandbox_id** `string` `必选`  |  沙箱实例 ID

`sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。

## 响应参数

**agent** `object`  |  智能体信息

创建会话时保存的智能体配置快照，包含该会话实际使用的模型、系统提示词、工具、MCP 服务和技能等配置。后续更新智能体不会影响该会话中的快照。

**created_at** `string`  |  创建时间

`agent.created_at`

智能体创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  智能体 ID

`agent.id`

会话当前使用的智能体 ID。

**name** `string`  |  智能体名称

`agent.name`

会话当前使用的智能体名称。

**type** `string`  |  对象类型

`agent.type`

对象类型，固定为 `agent`。

**updated_at** `string`  |  更新时间

`agent.updated_at`

智能体配置最后更新的时间，采用 RFC 3339 格式。

**version** `integer`  |  版本号

`agent.version`

会话当前使用的智能体版本号。

**base_agent** `string`  |  基础智能体类型

`agent.base_agent`

会话当前使用的基础 Agent 类型。

* `ark_agent_preview`：通用 Agent。

* `ultra_vision_agent_preview`：Seedance Managed Agent。

**context_management** `object[]`  |  上下文管理

`agent.context_management`

创建会话时冻结的上下文管理策略。Session 响应会在快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.description`

会话当前使用的智能体说明。

**display_name** `string`  |  显示名称

`agent.display_name`

会话当前使用的智能体显示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.mcp_servers`

会话当前使用的 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**metadata** `object`  |  自定义元数据

`agent.metadata`

创建智能体时设置的自定义键值对，服务端不定义固定子字段。

**model** `object`  |  模型配置

`agent.model`

会话当前使用的模型配置。

**id** `string`  |  模型或接入点 ID

`agent.model.id`

会话当前使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.model.reasoning_effort`

会话当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.model.service_tier`

会话当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.model.speed`

模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.model.thinking`

会话当前使用的思考模式。

**multiagent** `object`  |  多智能体配置

`agent.multiagent`

会话当前使用的多智能体配置。

**type** `string`  |  协作模式

`agent.multiagent.type`

多智能体协作模式。`multiagent_20261001` 使用 `subagents`；`coordinator` 使用 `agents`。

**agents** `object[]`  |  成员智能体

`agent.multiagent.agents`

当 `type` 为 `coordinator` 时，返回会话创建时冻结的成员智能体列表。

**type** `string`  |  引用类型

`agent.multiagent.agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.agents.version`

会话创建时冻结的成员智能体版本号。

**subagents** `object`  |  Subagent 配置

`agent.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回会话创建时冻结的 Subagent 配置。

**type** `string`  |  Subagent 开关

`agent.multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`agent.multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`agent.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`agent.multiagent.subagents.predefined_agents`

会话创建时为 `multiagent_20261001` 冻结的预定义 Agent 和 Self 列表。

* 被引用 Agent 使用 `multiagent_20261001` 时，可以在 Session 深度限制内继续冻结其下级成员。

* 被引用 Agent 使用 `coordinator` 时，按叶子成员处理。

**type** `string`  |  引用类型

`agent.multiagent.subagents.predefined_agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.subagents.predefined_agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.subagents.predefined_agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.subagents.predefined_agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.subagents.predefined_agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.subagents.predefined_agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.subagents.predefined_agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.subagents.predefined_agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.subagents.predefined_agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.subagents.predefined_agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.subagents.predefined_agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.subagents.predefined_agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.subagents.predefined_agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.subagents.predefined_agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.subagents.predefined_agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.subagents.predefined_agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.subagents.predefined_agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.subagents.predefined_agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.subagents.predefined_agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.subagents.predefined_agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.subagents.predefined_agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.subagents.predefined_agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.subagents.predefined_agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.subagents.predefined_agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.subagents.predefined_agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.subagents.predefined_agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.subagents.predefined_agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.subagents.predefined_agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.subagents.predefined_agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.subagents.predefined_agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.subagents.predefined_agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.subagents.predefined_agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.subagents.predefined_agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.subagents.predefined_agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.subagents.predefined_agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.subagents.predefined_agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.subagents.predefined_agents.version`

会话创建时冻结的成员智能体版本号。

**scene** `string`  |  场景标记

`agent.scene`

会话智能体快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  Skill 列表

`agent.skills`

会话当前使用的 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.system`

会话当前使用的系统提示词。

**tools** `object[]`  |  工具列表

`agent.tools`

会话当前使用的工具配置列表。

**type** `string`  |  工具类型

`agent.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.tools.name`

会话创建时冻结的自定义工具名称。

**created_at** `string`  |  创建时间

会话创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  会话 ID

会话唯一标识符，格式为 `sesn-xxxxx`。

**stats** `object`  |  时长统计

会话的时长统计，包括累计运行时长和从创建到当前或终止时的总时长。

**active_seconds** `number`  |  累计运行时长

`stats.active_seconds`

会话实际处于运行状态的累计秒数，与 `usage.active_seconds` 相同。每次会话从 `running` 回到 `idle` 或 `terminated`，系统才把这次运行的时长累加进去；会话当前还在运行的时间暂不计入。

**duration_seconds** `number`  |  会话总时长

`stats.duration_seconds`

会话从创建到当前查询时刻的总时长，单位为秒。会话终止后，该值固定为从创建到终止的时长。

**status** `string`  |  会话状态

会话运行状态。可选值：`idle`、`running`、`terminated`、`rescheduling`、`initializing`、`failed`、`upgrading`。

**type** `string`  |  对象类型

对象类型，固定为`session`

**updated_at** `string`  |  更新时间

会话信息最后更新的时间，采用 RFC 3339 格式。

**archived_at** `string`  |  归档时间

会话首次归档的时间，采用 RFC 3339 格式的 UTC 时间。调用归档接口时，服务端会将 `idle` 会话转为 `terminated`。

> **说明**

> 对于归档功能上线前已经终止的历史会话，服务端无法还原原始终止时间，因此可能不返回该字段。

**deployment_id** `string`  |  部署 ID

创建该会话的 Deployment ID。仅由 Deployment 创建的会话返回；其他方式创建的会话不返回该字段。

**environment** `object`  |  环境信息

会话实际使用的环境配置。后续修改原环境不会自动改变该会话。

**created_at** `string`  |  创建时间

`environment.created_at`

环境创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  环境 ID

`environment.id`

环境唯一标识符

**name** `string`  |  环境名称

`environment.name`

环境名称，用于在环境列表和会话配置中区分该环境。

**type** `string`  |  对象类型

`environment.type`

会话环境快照类型。`environment` 表示直接使用基础 Environment；`environment_with_overrides` 表示当前会话使用了环境配置覆写。

**updated_at** `string`  |  更新时间

`environment.updated_at`

环境配置最后更新的时间，采用 RFC 3339 格式。

**config** `object`  |  环境配置

`environment.config`

环境运行配置，包含运行类型、网络策略、依赖包与环境变量

**type** `string`  |  环境类型

`environment.config.type`

会话运行环境类型：`cloud` 表示平台托管环境，`self_hosted` 表示用户自托管环境。

**build_script** `string`  |  构建脚本

`environment.config.build_script`

在依赖包安装后执行的构建脚本；为空表示未配置构建脚本。

**env** `object`  |  环境变量

`environment.config.env`

会话运行环境中的环境变量键值对

**networking** `object`  |  出网策略

`environment.config.networking`

容器出网策略配置

**type** `string`  |  出网策略类型

`environment.config.networking.type`

会话当前使用的出网策略。可选值：`unrestricted`、`limited`。

**allow_package_managers** `boolean`  |  允许包管理器

`environment.config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

**allowed_hosts** `string[]`  |  允许的主机

`environment.config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。

**packages** `object`  |  依赖包配置

`environment.config.packages`

启动时预装的依赖包配置

**apt** `string[]`  |  apt 包

`environment.config.packages.apt`

会话环境启动时通过 apt 预装的系统包列表。

**cargo** `string[]`  |  Cargo 包

`environment.config.packages.cargo`

会话环境启动时通过 Cargo 预装的 Rust crate 列表。

**gem** `string[]`  |  gem 包

`environment.config.packages.gem`

会话环境启动时通过 RubyGems 预装的 Ruby 包列表。

**go** `string[]`  |  Go 模块

`environment.config.packages.go`

会话环境启动时通过 Go 工具链预装的模块依赖列表。

**npm** `string[]`  |  npm 包

`environment.config.packages.npm`

会话环境启动时通过 npm 预装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`environment.config.packages.pip`

会话环境启动时通过 pip 预装的 Python 包列表。

**type** `string`  |  配置类型

`environment.config.packages.type`

依赖包配置的类型标识，固定为 `packages`。

**setup_script** `string`  |  启动脚本

`environment.config.setup_script`

会话运行环境启动时执行的初始化脚本；留空或未设置表示不执行脚本

**spec** `string` `默认值 1x`  |  运行规格

`environment.config.spec`

会话使用的运行规格，控制沙箱的 CPU 与内存配置。可选值：`1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`environment.config.template_id`

会话环境当前使用的逻辑模板 ID。`base` 表示常规执行模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`environment.config.tos`

智能体产物持久化存储配置。为空表示未配置用户 Bucket，产物落到方舟公共 TOS

**bucket** `string`  |  TOS 桶

`environment.config.tos.bucket`

会话环境快照中保存的用户 TOS 存储桶名称。

**prefix** `string`  |  对象前缀

`environment.config.tos.prefix`

会话环境快照中保存的对象存储目录前缀。

**description** `string`  |  环境描述

`environment.description`

环境描述，用于说明环境的用途、网络策略、依赖包等配置

**metadata** `object`  |  自定义元数据

`environment.metadata`

用户自定义元数据

**overridden_fields** `string[]`  |  覆写字段

`environment.overridden_fields`

当前会话相对基础 Environment 实际覆写的 `config` 子字段名称列表。仅在 *type* 为 `environment_with_overrides` 且存在覆写字段时返回。

**scene** `string`  |  场景标记

`environment.scene`

环境快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**tag** `string`  |  资源来源

`environment.tag`

会话环境快照的来源类型。`template` 表示会话使用了平台预置模板，`environment` 表示使用了账号下创建的 Environment。

**template_version** `string`  |  模板版本

`environment.template_version`

会话环境快照对应的模板版本号；使用预置模板时返回，使用普通 Environment 时不返回。

**environment_id** `string`  |  环境 ID

会话创建时绑定的环境 ID。独立沙箱模式下不返回此字段。

**resources** `object[]`  |  资源列表

当前挂载的资源数组。资源 `type` 可为 `file`、`memory_store` 或 `tos`。

文件资源 `object`

通过 Files API 上传并挂载到会话的文件。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `file`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

文件访问权限，固定为 `read_only`。

**file_id** `string`  |  文件 ID

`resources.file_id`

当前可用的文件 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

文件在会话运行环境中的完整挂载路径。

记忆库资源 `object`

挂载到会话的记忆库。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对记忆库的访问权限。

* `read_only`：智能体只能读取记忆库。

* `read_write`：智能体可以读取和修改记忆库。

**instructions** `string`  |  使用指导

`resources.instructions`

会话当前用于该记忆库的使用指导。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

挂载到会话的记忆库 ID。

TOS 资源 `object`

挂载到会话的 TOS 对象目录。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `tos`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对 TOS 目录的访问权限。可选值：`read_only`、`read_write`。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

TOS 目录在会话运行环境中的挂载路径。创建会话时未指定挂载路径，则不返回该字段。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

TOS 挂载源所在的存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

TOS 中已挂载目录的对象前缀。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

TOS 挂载源所在地域的 Region ID。

**sandbox** `object`  |  独立沙箱绑定

创建时绑定的独立沙箱实例信息。仅当会话绑定了独立沙箱时返回。

**sandbox_id** `string`  |  沙箱实例 ID

`sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。

**scene** `string`  |  会话场景

会话场景标记。

* `default`：普通会话。

* `dreams`：用于 Dream 记忆整理任务的会话。

**tags** `object[]`  |  标签列表

会话标签数组，每项包含 `key` 和可选的 `value`。

**key** `string`  |  标签键

`tags.key`

标签的键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

用于记录该标签分类的具体内容。

**title** `string`  |  会话标题

会话标题，用于快速识别和检索

**usage** `object`  |  用量统计

会话运行期间累计的运行时长、模型 token 和服务端搜索请求统计。用量统计暂不可用时，服务端不返回该字段。

**active_seconds** `number`  |  累计运行时长

`usage.active_seconds`

会话实际处于运行状态的累计秒数。每次会话从 `running` 回到 `idle` 或 `terminated`，系统才把这次运行的时长累加进去；会话当前还在运行的时间暂不计入。

**cache_read_input_tokens** `integer`  |  缓存读取 token 数

`usage.cache_read_input_tokens`

会话累计从提示词缓存读取的输入 token 数，已包含在 `input_tokens` 内。

**input_tokens** `integer`  |  输入 token 数

`usage.input_tokens`

会话内所有模型请求累计消耗的输入 token 总数，包含缓存读取和缓存写入的部分。

**output_tokens** `integer`  |  输出 token 数

`usage.output_tokens`

会话内所有模型请求累计生成的输出 token 总数。

**server_tool_use** `object`  |  服务端工具用量

`usage.server_tool_use`

会话内服务端托管工具累计用量，包括搜索请求次数和视频生成用量。

**general_search_requests** `integer`  |  通用搜索请求次数

`usage.server_tool_use.general_search_requests`

服务端执行通用搜索的累计请求次数。

**visual_search_requests** `integer`  |  视觉搜索请求次数

`usage.server_tool_use.visual_search_requests`

服务端执行视觉搜索的累计请求次数。

**web_fetch_requests** `integer`  |  网页抓取请求次数

`usage.server_tool_use.web_fetch_requests`

服务端执行网页抓取的累计请求次数。

**web_search_requests** `integer`  |  联网搜索请求次数

`usage.server_tool_use.web_search_requests`

服务端执行联网搜索的累计请求次数。

**video_generate** `object[]`  |  生视频用量

`usage.server_tool_use.video_generate`

内置 `video_generate` 工具按模型分组的累计用量。没有生视频用量时，不返回该字段。

**id** `string`  |  模型 ID

`usage.server_tool_use.video_generate.id`

实际调用的模型或推理接入点 ID（`configs[].models[].id`，可为模型 ID 或推理接入点 ID）。

**name** `string`  |  模型名

`usage.server_tool_use.video_generate.name`

工具配置中的模型名（`configs[].models[].name`），例如 `doubao-seedance-2-5`。

**requests** `integer`  |  成功任务数

`usage.server_tool_use.video_generate.requests`

上游成功完成且返回用量的任务数。

**tokens** `integer`  |  累计 token 数

`usage.server_tool_use.video_generate.tokens`

视频生成消耗的 token 累计值，用于计费核算。

**cache_creation** `object`  |  缓存创建统计

`usage.cache_creation`

会话累计写入提示词缓存的输入 token 统计。累计值为 `0` 时，服务端不返回该字段；非 `0` 时通过 `ephemeral_5m_input_tokens` 返回。

**ephemeral_1h_input_tokens** `integer`  |  1 小时缓存输入 token 数

`usage.cache_creation.ephemeral_1h_input_tokens`

1 小时有效期缓存写入的输入 token 数。当前服务端不返回该字段。

**ephemeral_5m_input_tokens** `integer`  |  5 分钟缓存输入 token 数

`usage.cache_creation.ephemeral_5m_input_tokens`

会话累计写入提示词缓存的输入 token 总数，已包含在 `input_tokens` 内。累计值非 `0` 时通过该字段返回；累计值为 `0` 时不返回。

**vault_ids** `string[] / null`  |  保管库 ID 列表

会话可访问的保管库 ID 列表。智能体可在运行过程中使用其中的凭证。

---

<a id="doc-2555940"></a>

## Sessions / 删除会话

> 来源：[https://docs.volcengine.com/docs/82379/2555940?lang=zh](https://docs.volcengine.com/docs/82379/2555940?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}`

永久删除不再需要的会话并释放其活跃会话占用。删除成功后，该会话将无法再通过 [查询会话详情](https://ark.volcengine.com/region:cn-beijing/docs/get-session-api) 或 [查询会话列表](https://ark.volcengine.com/region:cn-beijing/docs/list-sessions-api) 访问。相关运行资源可能继续在后台回收，无需轮询删除状态。

删除会话前，请根据会话状态处理：

* **`status`** ** 为 ** **`idle`** **（空闲）或 ** **`terminated`** **（已终止）** ：可以直接删除。

* **`status`** ** 为 ** **`running`** **（运行中）** ：先发送 `user.interrupt`，等待 `status` 恢复为 `idle` 后再删除。

* **`status`** ** 为其他值**：等待当前操作完成，并在 `status` 恢复为 `idle` 后再删除。

如需中断当前任务但保留会话，请发送 `user.interrupt`，不要删除会话。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

要删除的会话 ID，格式为 `sesn-` 开头的字符串。

## 响应参数

**id** `string`  |  会话 ID

被删除的会话 ID。

**type** `string`  |  对象类型

对象类型，固定为 `session_deleted`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"删除会话\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X DELETE \\\"https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<SESSION_ID>\\\",\\n  \\\"type\\\": \\\"session_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"V36Pe2YT\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nresponse = client.sessions.delete(\\\"<SESSION_ID>\\\")\\nprint(response)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<SESSION_ID>\\\",\\n  \\\"type\\\": \\\"session_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"KXmq4QsO\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Object response = service.deleteSession(\\\"<SESSION_ID>\\\");\\n        System.out.println(response);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<SESSION_ID>\\\",\\n  \\\"type\\\": \\\"session_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"gZaYqwO4\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresponse, err := client.DeleteSession(ctx, \\\"<SESSION_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(response)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<SESSION_ID>\\\",\\n  \\\"type\\\": \\\"session_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"yxDTSCos\"}],\"key\":\"ZsUz3Igb\"}]}"} />);
```

---

<a id="doc-2733250"></a>

## Sessions / 会话任务 / 查询会话任务

> 来源：[https://docs.volcengine.com/docs/82379/2733250?lang=zh](https://docs.volcengine.com/docs/82379/2733250?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/tasks/{task_id}`

查询指定后台工具任务的最新状态，以及结束后的执行结果和产物定位信息。

查询单个任务时，任务状态为 `succeeded`、`failed`、`cancelled` 或 `unknown`，响应包含 `result`；任务状态为 `queued` 或 `running` 时不返回。

`unknown` 表示当前无法确认任务状态，不是稳定结束状态。保留 `task_id` 并稍后查询；状态可能恢复为 `running` 或实际结束状态，因此不要将该状态视为成功。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

任务所属的会话 ID，格式为 `sesn-` 开头的字符串。

**task_id** `string` `必选`  |  任务 ID

要查询的后台工具任务 ID，格式为 `task-` 开头的字符串。可从工具调用返回或任务列表响应的 `task_id` 字段获得。

## 响应参数

**created_at** `integer`  |  创建时间

任务记录的创建时间，采用 Unix 毫秒时间戳。

**session_id** `string`  |  会话 ID

任务所属的会话 ID。

**session_thread_id** `string`  |  会话线程 ID

发起该任务的会话线程 ID。

**state** `string`  |  任务状态

任务的当前状态：

* `queued`：任务正在等待执行。

* `running`：任务正在执行，或产物正在保存到会话工作区。

* `succeeded`：任务执行成功。

* `failed`：任务执行失败。

* `cancelled`：任务已取消。

* `unknown`：当前无法确认任务状态，不是稳定结束状态。保留 `task_id` 并稍后查询；状态可能恢复为 `running` 或实际结束状态，因此不要将该状态视为成功。

**task_id** `string`  |  任务 ID

后台工具任务的唯一标识，格式为 `task-` 开头的字符串。

**tool** `object`  |  工具信息

产生该任务的工具调用信息。

**name** `string`  |  工具名称

`tool.name`

产生该任务的工具名称，例如 `bash` 或 `video_generate`。

**description** `string`  |  工具调用说明

`tool.description`

工具调用的用途说明。没有可用说明时，不返回该字段。

**tool_use_id** `string`  |  工具调用 ID

`tool.tool_use_id`

Agent 发起该次工具调用时生成的工具调用 ID。没有可用 ID 时，不返回该字段。

**error_code** `string`  |  失败类型

任务失败、取消或状态未知，且服务端记录了失败原因时的失败类型：

* `upstream`：工具依赖的服务执行失败。

* `timeout`：任务执行超时。

* `fetch`：任务结果获取或保存失败。

* `killed`：任务执行过程被终止。

* `internal`：平台处理任务时发生错误。底层错误原因不会返回，请携带 `task_id` 联系技术支持。

**error_message** `string`  |  失败信息

任务失败、取消或状态未知，且服务端记录了失败原因时的原因说明。`error_code` 为 `internal` 时，返回面向调用方的失败说明，不返回底层错误原因。

**finished_at** `integer`  |  结束时间

任务进入结束状态的时间，采用 Unix 毫秒时间戳。任务尚未结束时，不返回该字段。

**result** `object`  |  执行结果

任务执行结果。

查询单个任务时，任务状态为 `succeeded`、`failed`、`cancelled` 或 `unknown`，响应包含 `result`；任务状态为 `queued` 或 `running` 时不返回。

**content** `object[]`  |  结果内容

`result.content`

工具返回的结果内容块列表。

**text** `string`  |  文本内容

`result.content.text`

工具执行结果或失败原因的文本说明。

**type** `string`  |  内容类型

`result.content.type`

内容块类型，固定为 `text`。

**status** `string`  |  结果状态

`result.status`

工具执行结果状态：

* `ok`：任务成功结束。

* `error`：任务失败、取消或状态未知。

**meta_info** `object`  |  结果元信息

`result.meta_info`

用于读取日志、定位会话工作区产物或关联上游生成任务的信息。没有可用元信息时，不返回该字段。

**exit_code** `integer`  |  退出码

`result.meta_info.exit_code`

Bash 命令的退出码。执行环境未返回退出码时，不返回该字段。

**generation_params** `object`  |  生成参数

`result.meta_info.generation_params`

实际提交给内容生成服务的生成参数。没有可用生成参数时，不返回该字段。

**duration** `integer`  |  时长

`result.meta_info.generation_params.duration`

生成视频的时长，以秒为单位。

**generate_audio** `boolean`  |  生成音轨

`result.meta_info.generation_params.generate_audio`

是否同时生成音轨。

**model** `string`  |  模型

`result.meta_info.generation_params.model`

实际使用的模型。

**ratio** `string`  |  宽高比

`result.meta_info.generation_params.ratio`

生成视频的宽高比。

**resolution** `string`  |  分辨率

`result.meta_info.generation_params.resolution`

生成视频的分辨率。

**seed** `integer`  |  随机种子

`result.meta_info.generation_params.seed`

生成视频的随机种子，`-1` 表示随机。

**watermark** `boolean`  |  添加水印

`result.meta_info.generation_params.watermark`

是否添加水印。

**meta_path** `string`  |  元数据归档路径

`result.meta_info.meta_path`

完整请求、响应和产物信息归档文件的会话工作区路径。

**output** `object`  |  实际产物规格

`result.meta_info.output`

产物实际规格。没有可用规格时，不返回该字段。

**duration** `number`  |  时长

`result.meta_info.output.duration`

实际视频时长，以秒为单位。

**fps** `number`  |  帧率

`result.meta_info.output.fps`

实际视频帧率。

**has_audio** `boolean`  |  是否含音轨

`result.meta_info.output.has_audio`

实际视频是否含有音轨。

**height** `integer`  |  高度

`result.meta_info.output.height`

实际视频高度，以像素为单位。

**ratio** `string`  |  宽高比

`result.meta_info.output.ratio`

实际视频宽高比。

**resolution** `string`  |  分辨率

`result.meta_info.output.resolution`

实际视频分辨率。

**width** `integer`  |  宽度

`result.meta_info.output.width`

实际视频宽度，以像素为单位。

**output_path** `string`  |  产物路径

`result.meta_info.output_path`

工具产物或兼容模式输出在会话工作区中的文件路径。

**provider_task_id** `string`  |  上游任务 ID

`result.meta_info.provider_task_id`

内容生成服务返回的上游任务 ID，用于关联生成任务。

**stderr_path** `string`  |  标准错误路径

`result.meta_info.stderr_path`

Bash 标准错误在会话工作区中的文件路径。

**stdout_path** `string`  |  标准输出路径

`result.meta_info.stdout_path`

Bash 标准输出在会话工作区中的文件路径。

**task_id** `string`  |  生成任务 ID

`result.meta_info.task_id`

视频生成任务在内容生成服务中的任务 ID。

**usage** `object`  |  生成用量

`result.meta_info.usage`

上游返回的用量信息。没有可用用量时，不返回该字段。

**completion_tokens** `integer`  |  生成消耗

`result.meta_info.usage.completion_tokens`

本次视频生成消耗的 token 数，用于计费核算。

**total_tokens** `integer`  |  总用量

`result.meta_info.usage.total_tokens`

本次视频生成的总 token 用量。

**video_url** `string`  |  视频地址

`result.meta_info.video_url`

生成成功后返回的临时视频访问地址。地址未保留或不可用时，不返回该字段。

**started_at** `integer`  |  开始时间

任务开始执行的时间，采用 Unix 毫秒时间戳。任务尚未开始时，不返回该字段。

**summary** `string`  |  任务摘要

工具执行内容的摘要。服务端未生成摘要时，不返回该字段。

---

<a id="doc-2733249"></a>

## Sessions / 会话任务 / 查询会话任务列表

> 来源：[https://docs.volcengine.com/docs/82379/2733249?lang=zh](https://docs.volcengine.com/docs/82379/2733249?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/tasks`

分页查询指定会话中的后台工具任务，可按任务状态或会话线程筛选。

列表只返回任务摘要，不返回执行结果 `result`。如需读取任务结果、日志位置或产物路径，请使用 [查询会话任务](https://ark.volcengine.com/region:cn-beijing/docs/get-session-task-api) 。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

要查询后台工具任务的会话 ID，格式为 `sesn-` 开头的字符串。

### Query 参数

> 在 URL Query String 中传入。

**cursor** `integer`  |  下一页标识

下一页标识。按以下方式翻页：

1. 首次查询时省略。

2. 后续查询时，将上一页响应中的 `next_cursor` 原样传入。

3. 响应不再返回 `next_cursor` 时，停止查询。

不要解析、生成或修改该值。

> **说明**

> 传入 `0` 时，按首次查询处理。

**最小值**：`0`

**limit** `integer` `默认值 20`  |  每页任务数

每页返回的任务数量。

> **说明**

> 省略 `limit` 或传入 `0` 时，按 20 处理；传入大于 50 的整数时，按 50 处理。负数或无法解析为整数的值会返回参数错误。

**最小值**：`0`

**session_thread_id** `string`  |  会话线程 ID

发起任务的会话线程 ID。传入后，只返回该线程创建的后台工具任务；省略时返回整个会话的任务。

**state** `string`  |  任务状态

按任务状态筛选结果。支持使用半角逗号分隔多个状态。

> **说明**

* > 省略时不按状态筛选。

* > 状态值不匹配任何任务时返回空列表。

> 支持以下任务状态：

* > `queued`：任务正在等待执行。

* > `running`：任务正在执行，或产物正在保存到会话工作区。

* > `succeeded`：任务执行成功。

* > `failed`：任务执行失败。

* > `cancelled`：任务已取消。

* > `unknown`：当前无法确认任务状态。保留 `task_id` 并稍后查询；状态可能恢复为 `running` 或实际结束状态，因此不要将该状态视为成功。

## 响应参数

**items** `object[]`  |  任务列表

后台工具任务摘要列表，按创建顺序倒序返回。正常执行的 `bash` 命令只有转为后台任务后，才会出现在列表中。列表项不包含任务执行结果 `result`；如需读取结果，请查询单个任务。

**created_at** `integer`  |  创建时间

`items.created_at`

任务提交时间，采用 Unix 毫秒时间戳。

**session_id** `string`  |  会话 ID

`items.session_id`

任务所属的会话 ID。

**session_thread_id** `string`  |  会话线程 ID

`items.session_thread_id`

发起该任务的会话线程 ID。

**state** `string`  |  任务状态

`items.state`

任务的当前状态。

`unknown` 表示当前无法确认任务状态，不是稳定结束状态。保留 `task_id` 并稍后查询；状态可能恢复为 `running` 或实际结束状态，因此不要将该状态视为成功。取值：`queued` / `running` / `succeeded` / `failed` / `cancelled` / `unknown`。

**task_id** `string`  |  任务 ID

`items.task_id`

后台工具任务的唯一标识，格式为 `task-` 开头的字符串。

**tool** `object`  |  工具信息

`items.tool`

产生该任务的工具调用信息。

**name** `string`  |  工具名称

`items.tool.name`

产生该任务的工具名称，例如 `bash` 或 `video_generate`。

**description** `string`  |  工具调用说明

`items.tool.description`

工具调用的用途说明。没有可用说明时，不返回该字段。

**tool_use_id** `string`  |  工具调用 ID

`items.tool.tool_use_id`

Agent 发起该次工具调用时生成的工具调用 ID。没有可用 ID 时，不返回该字段。

**error_code** `string`  |  失败类型

`items.error_code`

任务失败、取消或状态未知，且服务端记录了失败原因时的失败类型。可选值：`upstream`、`timeout`、`fetch`、`killed`、`internal`。

**error_message** `string`  |  失败信息

`items.error_message`

任务失败、取消或状态未知，且服务端记录了失败原因时的原因说明。

**finished_at** `integer`  |  结束时间

`items.finished_at`

任务进入结束状态的时间，采用 Unix 毫秒时间戳。任务尚未结束时，不返回该字段。

**started_at** `integer`  |  开始时间

`items.started_at`

任务开始执行的时间，采用 Unix 毫秒时间戳。任务尚未开始时，不返回该字段。

**summary** `string`  |  任务摘要

`items.summary`

工具执行内容的摘要。服务端未生成摘要时，不返回该字段。

**next_cursor** `integer`  |  下一页标识

下一页标识。返回该字段时，将其原样传入下一次请求的 `cursor`；未返回时表示已到最后一页。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"},{\"label\":\"SESSION_ID\",\"value\":\"SESSION_ID\"},{\"label\":\"SESSION_THREAD_ID\",\"value\":\"SESSION_THREAD_ID\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询会话任务列表\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\",\"SESSION_ID\",\"SESSION_THREAD_ID\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/sessions/${SESSION_ID}/tasks?session_thread_id=${SESSION_THREAD_ID}&state=queued,running&limit=20\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"items\\\": [\\n    {\\n      \\\"task_id\\\": \\\"task-20260910173330-54321\\\",\\n      \\\"tool\\\": {\\n        \\\"name\\\": \\\"video_generate\\\",\\n        \\\"tool_use_id\\\": \\\"toolu_02\\\",\\n        \\\"description\\\": \\\"Generate a city night video\\\"\\n      },\\n      \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n      \\\"session_thread_id\\\": \\\"sthr-20260910171500-abcde\\\",\\n      \\\"state\\\": \\\"running\\\",\\n      \\\"summary\\\": \\\"生成一段城市夜景视频\\\",\\n      \\\"created_at\\\": 1789032810494,\\n      \\\"started_at\\\": 1789032813926\\n    }\\n  ],\\n  \\\"next_cursor\\\": 1024\\n}\",\"outputLanguage\":\"\",\"key\":\"ww2CWtxW\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"arkruntime\",\"packageVersion\":\"\"}],\"value\":[1,2]}},\"inputCode\":\"import json\\nimport os\\nfrom urllib.parse import urlencode\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nquery = urlencode([\\n    (\\n        \\\"session_thread_id\\\",\\n        \\\"<SESSION_THREAD_ID>\\\"\\n    ),\\n    (\\n        \\\"state\\\",\\n        \\\"queued,running\\\"\\n    ),\\n    (\\n        \\\"limit\\\",\\n        20\\n    )\\n], doseq=True)\\npath = \\\"/sessions/<SESSION_ID>/tasks\\\" + \\\"?\\\" + query\\n\\nresult = client.get(\\n    path,\\n    cast_to=object,\\n)\\nprint(json.dumps(result, ensure_ascii=False, indent=2))\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"items\\\": [\\n    {\\n      \\\"task_id\\\": \\\"task-20260910173330-54321\\\",\\n      \\\"tool\\\": {\\n        \\\"name\\\": \\\"video_generate\\\",\\n        \\\"tool_use_id\\\": \\\"toolu_02\\\",\\n        \\\"description\\\": \\\"Generate a city night video\\\"\\n      },\\n      \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n      \\\"session_thread_id\\\": \\\"sthr-20260910171500-abcde\\\",\\n      \\\"state\\\": \\\"running\\\",\\n      \\\"summary\\\": \\\"生成一段城市夜景视频\\\",\\n      \\\"created_at\\\": 1789032810494,\\n      \\\"started_at\\\": 1789032813926\\n    }\\n  ],\\n  \\\"next_cursor\\\": 1024\\n}\",\"outputLanguage\":\"\",\"key\":\"aTdcZAYp\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"packages\":[{\"packageName\":\"github.com/volcengine/ark-runtime-go\",\"packageVersion\":\"v0.8.0\"}],\"value\":[1,2]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"encoding/json\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"net/http\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime/model\\\"\\n)\\n\\ntype jsonResponse struct {\\n\\tmodel.HttpHeader\\n\\tvalue map[string]interface{}\\n}\\n\\nfunc (response *jsonResponse) UnmarshalJSON(data []byte) error {\\n\\treturn json.Unmarshal(data, &response.value)\\n}\\n\\nfunc main() {\\n\\tclient := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n\\t\\tarkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\tresponse := &jsonResponse{}\\n\\terr := client.Do(\\n\\t\\tcontext.Background(),\\n\\t\\thttp.MethodGet,\\n\\t\\t\\\"https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/tasks?session_thread_id=<SESSION_THREAD_ID>&state=queued,running&limit=20\\\",\\n\\t\\t\\\"\\\",\\n\\t\\t\\\"\\\",\\n\\t\\tresponse,\\n\\t)\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\n\\toutput, err := json.MarshalIndent(response.value, \\\"\\\", \\\"  \\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(string(output))\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"items\\\": [\\n    {\\n      \\\"task_id\\\": \\\"task-20260910173330-54321\\\",\\n      \\\"tool\\\": {\\n        \\\"name\\\": \\\"video_generate\\\",\\n        \\\"tool_use_id\\\": \\\"toolu_02\\\",\\n        \\\"description\\\": \\\"Generate a city night video\\\"\\n      },\\n      \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n      \\\"session_thread_id\\\": \\\"sthr-20260910171500-abcde\\\",\\n      \\\"state\\\": \\\"running\\\",\\n      \\\"summary\\\": \\\"生成一段城市夜景视频\\\",\\n      \\\"created_at\\\": 1789032810494,\\n      \\\"started_at\\\": 1789032813926\\n    }\\n  ],\\n  \\\"next_cursor\\\": 1024\\n}\",\"outputLanguage\":\"\",\"key\":\"sA4Cd4CL\"}],\"key\":\"Voio9HQ7\"}]}"} />);
```

---

<a id="doc-2733251"></a>

## Sessions / 会话任务 / 取消会话任务

> 来源：[https://docs.volcengine.com/docs/82379/2733251?lang=zh](https://docs.volcengine.com/docs/82379/2733251?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/tasks/{task_id}/cancel`

请求取消指定后台工具任务。接口成功返回只表示取消请求已处理，不表示任务一定已经停止；响应中的 `state` 表示任务在取消请求处理后的状态，具体如下：

* `cancelled`：取消请求已生效，任务已取消。

* `succeeded`：收到取消请求时，任务已经执行成功，因此没有再取消。

* `failed`：收到取消请求时，任务已经执行失败，因此没有再取消。

* `unknown`：当前无法确认任务状态，不表示取消成功。建议稍后查询任务状态，或自行查看命令的执行结果。

* `queued`：任务还在排队。未返回 `message`，表示取消请求已受理；返回 `message`，表示取消请求未受理。

* `running`：任务正在执行。未返回 `message`，表示取消请求已受理；返回 `message`，表示当前阶段无法取消。

`state` 为 `queued` 或 `running` 时，请继续使用 [查询会话任务](https://ark.volcengine.com/region:cn-beijing/docs/get-session-task-api) 查询状态。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

任务所属的会话 ID，格式为 `sesn-` 开头的字符串。

**task_id** `string` `必选`  |  任务 ID

要取消的后台工具任务 ID，格式为 `task-` 开头的字符串。可从工具调用返回或任务列表响应的 `task_id` 字段获得。

## 响应参数

**state** `string`  |  任务状态

任务在取消请求处理后的状态。请根据该字段判断取消是否生效、任务是否已经结束或是否需要继续查询：

* `cancelled`：取消请求已生效，任务已取消。

* `succeeded`：收到取消请求时，任务已经执行成功，因此没有再取消。

* `failed`：收到取消请求时，任务已经执行失败，因此没有再取消。

* `unknown`：当前无法确认任务状态，不表示取消成功。建议稍后查询任务状态，或自行查看命令的执行结果。

* `queued`：任务还在排队。未返回 `message`，表示取消请求已受理；返回 `message`，表示取消请求未受理，具体原因见 `message`。请继续查询任务状态。

* `running`：任务正在执行。未返回 `message`，表示取消请求已受理；返回 `message`，表示当前阶段无法取消，具体原因见 `message`。请继续查询任务状态。

**message** `string`  |  取消结果说明

取消请求未受理时返回，用于说明原因。

当 `state` 为 `queued` 或 `running` 且返回该字段时，请根据说明处理，并继续查询任务状态。未返回该字段，表示取消请求已受理。

当 `state` 为 `succeeded`、`failed`、`cancelled` 或 `unknown` 时，不返回该字段。

---

<a id="doc-2555944"></a>

## Sessions / 会话事件 / 发送会话事件

> 来源：[https://docs.volcengine.com/docs/82379/2555944?lang=zh](https://docs.volcengine.com/docs/82379/2555944?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/events`

向指定会话发送用户侧事件。

需要实时接收智能体输出和状态变化时，创建会话后先建立 [流式事件连接](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api)，再调用本接口发送事件。无需实时接收时，可在发送后通过 [获取会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api) 查询结果。

接口成功响应仅表示事件已受理，不表示本轮处理完成。事件字段结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2) 。

如果客户端需要回传 `user.tool_result` 或 `user.custom_tool_result`，请为每条工具结果设置稳定的事件 ID。请求超时后使用同一事件 ID 和同一内容重试，服务端会返回首次受理的事件；内容不同会返回 400，内容相同但换用新事件 ID 会返回 409。

> **说明**

> `user.message` 事件的 `content` 数组支持文本、图片、文档、视频等多种内容块。图片、文档和视频块均可将 `source.type` 设为 `file`，并通过 `source.file_id` 引用 Files API 已上传的文件。`purpose` 为 `user_data` 或 `agent` 的文件均可复用。文件能否直接传入当前模型，由模型能力和内容类型共同决定；不满足条件时，可通过会话 `resources` 将文件挂载到会话运行环境中处理。字段结构详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2) 。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

填写要接收事件的会话 ID，形如 `sesn-...`

### Body 参数

**events** `object[]` `必选`  |  事件列表

要发送的用户侧事件列表，至少包含 1 条事件。每个事件对象至少包含 `type` 字段，其余字段随事件类型不同而变化。

支持的事件类型、字段结构和批次顺序请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2) 。

发送 `user.tool_result` 或 `user.custom_tool_result` 时，如果需要在请求超时后重试，请为每条工具结果传入稳定的事件 ID。

服务端为每个工具调用只保存首次受理的结果。重复提交时，先比较结果内容，再比较事件 ID：

* 结果内容不同：返回 HTTP 400。同一个工具调用出现了两个不同结果，换事件 ID 也不能覆盖首次结果，请按业务冲突处理，不要重试。

* 结果内容相同、事件 ID 相同：返回 HTTP 200，并回放首次受理的事件。

* 结果内容相同、事件 ID 不同：返回 HTTP 409。使用首次提交的事件 ID 重试即可。

未传事件 ID 时，服务端会生成新 ID，无法按同一请求重试去重。

> **说明**

> 整个请求体不能超过 10 MiB。

**type** `string` `必选`  |  事件类型

`events.type`

事件类型标识符。支持的取值及对应字段结构详见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

## 响应参数

**data** `object[]`  |  已接收事件列表

服务端已受理的事件列表，与请求中的 `events` 一一对应。每个元素的字段随 `type` 变化。

字段结构详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2) 。

接口成功响应仅表示事件已受理，不表示本轮处理完成。

后续可按需要选择查询方式：

* 实时接收结果：调用 [流式获取会话事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api)。

* 查询已产生事件：调用 [获取会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api)。

**type** `string`  |  事件类型

`data.type`

事件类型，与请求中传入的 `type` 一致，如 `user.message`

**id** `string`  |  事件 ID

`data.id`

回执中的事件 ID。服务端会为未提供 ID 的用户事件生成形如 `sevt-...` 的 ID；`system.message` 等事件可能返回空字符串，最终事件 ID 以事件列表或流式事件为准

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"发送会话事件\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/events\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d @- <<'EOF'\\n{\\n  \\\"events\\\": [\\n    {\\n      \\\"type\\\": \\\"user.message\\\",\\n      \\\"content\\\": [{\\\"type\\\": \\\"text\\\", \\\"text\\\": \\\"帮我梳理 Q3 目标，并列出交付判据\\\"}]\\n    }\\n  ]\\n}\\nEOF\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sevt-20260926143025-a1b2c\\\",\\n      \\\"type\\\": \\\"user.message\\\",\\n      \\\"content\\\": [\\n        {\\\"type\\\": \\\"text\\\", \\\"text\\\": \\\"帮我梳理 Q3 目标，并列出交付判据\\\"}\\n      ]\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"tTtoEs0X\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nresp = client.sessions.events.send(\\n    \\\"<SESSION_ID>\\\",\\n    events=[\\n        {\\n            \\\"type\\\": \\\"user.message\\\",\\n            \\\"content\\\": [\\n                {\\\"type\\\": \\\"text\\\", \\\"text\\\": \\\"帮我梳理 Q3 目标，并列出交付判据\\\"}\\n            ],\\n        }\\n    ],\\n)\\nprint(resp)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sevt-20260926143025-a1b2c\\\",\\n      \\\"type\\\": \\\"user.message\\\",\\n      \\\"content\\\": [\\n        {\\\"type\\\": \\\"text\\\", \\\"text\\\": \\\"帮我梳理 Q3 目标，并列出交付判据\\\"}\\n      ]\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"OrT9oNoG\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.session.ManagedAgentsMessageContentBlock;\\nimport com.volcengine.ark.runtime.models.session.ManagedAgentsTextBlock;\\nimport com.volcengine.ark.runtime.models.session.ManagedAgentsUserMessageEventParams;\\nimport com.volcengine.ark.runtime.models.session.SendSessionEventsRequest;\\nimport com.volcengine.ark.runtime.models.session.SendSessionEventsResponse;\\nimport com.volcengine.ark.runtime.service.ArkService;\\nimport java.util.Arrays;\\nimport java.util.Collections;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        ManagedAgentsTextBlock text = ManagedAgentsTextBlock.builder()\\n                .text(\\\"帮我梳理 Q3 目标，并列出交付判据\\\")\\n                .build();\\n        ManagedAgentsUserMessageEventParams userMsg =\\n                ManagedAgentsUserMessageEventParams.builder()\\n                        .content(Collections.<ManagedAgentsMessageContentBlock>singletonList(text))\\n                        .build();\\n        SendSessionEventsResponse resp = service.sendSessionEvents(\\n                \\\"<SESSION_ID>\\\",\\n                SendSessionEventsRequest.builder()\\n                        .events(Arrays.asList(userMsg))\\n                        .build());\\n        System.out.println(resp);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sevt-20260926143025-a1b2c\\\",\\n      \\\"type\\\": \\\"user.message\\\",\\n      \\\"content\\\": [\\n        {\\\"type\\\": \\\"text\\\", \\\"text\\\": \\\"帮我梳理 Q3 目标，并列出交付判据\\\"}\\n      ]\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"xoiC9q8n\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tsessionmodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/session\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\ttextBlock := sessionmodel.ManagedAgentsMessageContentBlock{\\n\\t\\tOneOf: sessionmodel.NewManagedAgentsTextBlockManagedAgentsMessageContentBlockSum(\\n\\t\\t\\tsessionmodel.ManagedAgentsTextBlock{Text: \\\"帮我梳理 Q3 目标，并列出交付判据\\\"},\\n\\t\\t),\\n\\t}\\n\\tuserMsg := sessionmodel.ManagedAgentsEventParams{\\n\\t\\tOneOf: sessionmodel.NewManagedAgentsUserMessageEventParamsManagedAgentsEventParamsSum(\\n\\t\\t\\tsessionmodel.ManagedAgentsUserMessageEventParams{\\n\\t\\t\\t\\tContent: []sessionmodel.ManagedAgentsMessageContentBlock{textBlock},\\n\\t\\t\\t},\\n\\t\\t),\\n\\t}\\n\\tresp, err := client.SendSessionEvents(ctx, \\\"<SESSION_ID>\\\", &sessionmodel.SendSessionEventsRequest{\\n\\t\\tEvents: []sessionmodel.ManagedAgentsEventParams{userMsg},\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(resp)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sevt-20260926143025-a1b2c\\\",\\n      \\\"type\\\": \\\"user.message\\\",\\n      \\\"content\\\": [\\n        {\\\"type\\\": \\\"text\\\", \\\"text\\\": \\\"帮我梳理 Q3 目标，并列出交付判据\\\"}\\n      ]\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"iCnsgqyC\"}],\"key\":\"d0qPvKjC\"}]}"} />);
```

---

<a id="doc-2555942"></a>

## Sessions / 会话事件 / 查询会话事件列表

> 来源：[https://docs.volcengine.com/docs/82379/2555942?lang=zh](https://docs.volcengine.com/docs/82379/2555942?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/events`

分页查询会话主线程中已经产生的事件，同时返回子 Agent 线程中需要客户端处理的事件。支持按事件处理时间和事件类型筛选。返回范围如下：

* 会话主线程的事件完整返回。

* 子 Agent 线程返回生命周期、协作消息、自定义工具调用和需要客户端处理的工具授权事件。

* 自托管 Environment 中需要宿主执行的内置工具调用也会返回。

子 Agent 线程的思考、普通回复、Span 和预览帧不会在本接口完整展开，服务端生成的工具执行结果也不展开，请使用 [获取线程事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-thread-events-api) 查询。客户端回传的工具结果和工具授权回复仍会返回，便于核对结果是否已送达。

> **说明**

* > 默认按事件产生时间正序返回（从旧到新）。

* > 线程相关事件通过 `session_thread_id` 标识所属线程。

* > 自托管 Worker 按 `tool_use_id` 回传内置工具结果，不依赖 `session_thread_id`。

* > 实时接收事件请使用 [流式获取会话事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api)。

* > 返回字段随事件类型变化，详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

填写要查询事件的会话 ID，形如 `sesn-...`

### Query 参数

> 在 URL Query String 中传入。

**created_at[gt]**  `string`  |  起始时间（不含）

按事件到达方舟服务端的时间（`created_at`）筛选，返回大于该值的事件，不含边界。采用 RFC 3339 格式。同时传入多个时间边界时，仅返回满足全部边界条件的事件

**created_at[gte]**  `string`  |  起始时间（含）

按事件到达方舟服务端的时间（`created_at`）筛选，返回大于等于该值的事件，含边界。采用 RFC 3339 格式。同时传入多个时间边界时，仅返回满足全部边界条件的事件

**created_at[lt]**  `string`  |  结束时间（不含）

按事件到达方舟服务端的时间（`created_at`）筛选，返回小于该值的事件，不含边界。采用 RFC 3339 格式。同时传入多个时间边界时，仅返回满足全部边界条件的事件

**created_at[lte]**  `string`  |  结束时间（含）

按事件到达方舟服务端的时间（`created_at`）筛选，返回小于等于该值的事件，含边界。采用 RFC 3339 格式。同时传入多个时间边界时，仅返回满足全部边界条件的事件

**limit** `integer` `默认值 50`  |  每页事件数

每页返回的事件数量。

> **说明**

> 当 `limit` 大于 200 时，服务端会按 200 处理，不会返回参数错误。

**取值范围**：`[1, 200]`

**order** `string` `默认值 asc`  |  排序方向

排序方向，`asc` 按事件产生时间正序（从旧到新），`desc` 倒序。

**page** `string`  |  下一页标识

下一页标识。请将上一页返回的 `next_page` 原样传入；不传则从第一页开始

**types** `string[]`  |  事件类型筛选

按事件类型筛选，可重复传入，例如 `types=user.message&types=agent.message`。支持的取值请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

## 响应参数

**data** `object[]`  |  事件列表

本接口返回会话主线程的事件。返回范围如下：

* 会话主线程的事件完整返回。

* 子 Agent 线程返回生命周期、协作消息、自定义工具调用和需要客户端处理的工具授权事件。

* 自托管 Environment 中需要宿主执行的内置工具调用也会返回。

每个事件对象包含 `id`、`type`、`processed_at` 和随 `type` 变化的业务字段。

只有对应事件结构明确包含时，才会返回 `session_thread_id`；会话主线程中的常规消息通常不含该字段。

完整事件类型和字段结构见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2) 。

**id** `string`  |  事件 ID

`data.id`

事件唯一标识符，形如 `sevt-...`

**processed_at** `string`  |  处理时间

`data.processed_at`

事件处理时间，采用 RFC 3339 格式

**type** `string`  |  事件类型

`data.type`

事件类型（如 `user.message`、`agent.message`、`session.status_idle` 等）

**next_page** `string`  |  下一页标识

下一页标识，请原样传入下一次请求的 `page` 参数；无更多数据时不返回该字段

---

<a id="doc-2555946"></a>

## Sessions / 会话事件 / 流式获取会话事件

> 来源：[https://docs.volcengine.com/docs/82379/2555946?lang=zh](https://docs.volcengine.com/docs/82379/2555946?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/events/stream`

通过 HTTP 长连接的 SSE（Server\-Sent Events）协议订阅会话主线程的事件。事件范围如下：

* 会话主线程的事件完整返回。

* 子 Agent 线程返回生命周期、协作消息、自定义工具调用和需要客户端处理的工具授权事件。

* 自托管 Environment 中需要宿主执行的内置工具调用也会返回。

> **说明**

* > 线程相关事件通过 `session_thread_id` 标识所属线程。

* > 自托管 Worker 按 Session 事件顺序执行内置工具调用，并按 `tool_use_id` 回传结果；不要依赖 `session_thread_id` 进行结果路由。

* > 子 Agent 线程的思考、普通回复、Span 和预览帧不会返回，服务端生成的工具执行结果也不展开，需通过对应的 [线程事件流](https://ark.volcengine.com/region:cn-beijing/docs/stream-thread-events-api) 接收。客户端回传的工具结果和工具授权回复仍会返回，便于核对结果是否已送达。

* > 本接口不支持断线续传。连接中断后，可通过 [获取会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api) 查询中断期间产生的事件，再重新建立流式连接。

* > 连接建立后先收到 `: ready`。服务端随后约每 15 秒发送一次 `: heartbeat`；服务实例退出前可能发送 `: server draining, reconnect`。这些以冒号开头的行均为 SSE 注释，客户端应忽略并将读取超时设置为至少两个心跳周期。

* > 服务端通过 `data:` 行发送可解析的事件 JSON，可以省略显式 `event:` 行。连接通过 EOF、`session.deleted` 或客户端主动断开结束；业务处理是否完成以会话状态事件为准。

所有事件的字段结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

填写要订阅事件的会话 ID，形如 `sesn-...`

### Query 参数

> 在 URL Query String 中传入。

**event_deltas** `array`  |  预览事件类型

指定需要通过 `event_start` 和 `event_delta` 接收预览内容的事件类型。当前支持 `agent.message` 和 `agent.thinking`。

未提供该参数时不返回预览帧。预览帧可能不完整，请以随后返回的完整事件为准。

> **说明**

> 多值可重复传入（`?event_deltas=agent.message&event_deltas=agent.thinking`），也可以使用逗号分隔（`?event_deltas=agent.message,agent.thinking`）。

> **注意**

> 参数名必须写为 `event_deltas`，不要写成 `event_deltas[]`。服务端会忽略未知参数名和不支持的事件类型，并继续返回 HTTP 200；被忽略的值不会产生预览帧。

## 响应参数

### 流式响应（SSE）

**data** `string`  |  事件 JSON 数据

服务端通过 `data:` 行返回事件 JSON。SSE 响应中可能没有 `event:` 行；这种情况下，客户端仍可按默认的 `message` 事件读取 `data:` 内容。

根据事件种类解析 `type`：

* 完整事件顶层的 `type` 表示业务事件类型。

* 预览帧顶层的 `type` 固定为 `event_start` 或 `event_delta`。其中，`event_start.event.type` 表示被预览的业务事件类型。

完整事件和每个预览帧均包含各自的 `id`、`type` 和 `processed_at`。预览帧还包含以下增量信息：

* `event_start.event` 包含被预览事件的 `id` 和 `type`。

* `event_delta.delta` 包含增量 `type`、`content` 和 `index`。

预览帧顶层 `id` 是当前帧的 ID；`event_start.event.id` 和 `event_delta.event_id` 指向被预览的完整事件。

预览帧可能不完整，最终以同一被预览事件 ID 的完整事件为准。

`session_thread_id` 不是公共字段，仅在对应事件结构中明确列出时返回。

自托管 Environment 中需要宿主执行的内置工具调用也会出现在 Session 事件流中。客户端按 `tool_use_id` 回传结果，不依赖 `session_thread_id`。

完整结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

---

<a id="doc-2702314"></a>

## Sessions / 会话事件 / 会话事件结构参考

> 来源：[https://docs.volcengine.com/docs/82379/2702314?lang=zh](https://docs.volcengine.com/docs/82379/2702314?lang=zh)

托管智能体会话通过事件实现客户端与服务端之间的双向通信。客户端可以发送消息、控制指令和工具执行结果；服务端会推送 Agent 回复、Session 状态、累计用量和模型调用信息。流式订阅还可以返回用于增量展示内容的瞬时预览帧。本参考文档说明各类事件和预览帧的结构、字段含义与触发时机。

> **说明**

* > **客户端事件提交**：通过 [发送会话事件](https://ark.volcengine.com/region:cn-beijing/docs/send-event-api) 接口提交；服务端事件可通过 [流式获取会话事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api) 实时消费，或通过 [获取会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api) 查询历史。预览帧只在流式接口中出现。

* > **事件流使用说明**：如需发送、实时接收或断线补查事件，请参见 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)。

* > 客户端发送事件时，公共字段中的 `id`、`processed_at` 等由服务端自动生成，客户端仅需要填写事件类型（`type`）和对应业务字段即可。

* > `system.message` 必须与一条 `user.message` 放在同一个 `events` 数组中，并紧跟在该 `user.message` 后发送；单独发送 `system.message` 会被服务端拒绝。

* > 多态对象通过 `type` 字段区分具体结构。客户端应先读取 `type`，再按对应变体解析其余字段。

* > 事件 ID、结果评估 ID 和线程 ID 分别以 `sevt-`、`outc-` 和 `sthr-` 开头。

* > `user.message` 的 `content[]` 支持 `video` 内容块：

   * > `fps`：抽帧频率，取值范围为 0.2～5；省略时使用下游模型的默认策略。

   * > `source.type`：视频来源类型，支持以下取值：

      * > `url`：使用公网可访问的视频 URL。可处理的视频大小以下游模型的输入限制为准。

      * > `base64`：使用 Base64 编码的视频，媒体类型支持 `video/mp4`、`video/x-msvideo` 和 `video/quicktime`。

      * > `file`：使用 Files API 上传的视频文件 ID。

* > `event_start` 和 `event_delta` 仅在流式接口通过 `event_deltas` 参数显式订阅后返回，不写入事件历史。每个预览帧都有独立的顶层 `id` 和 `processed_at`；使用 `event_start.event.id` 或 `event_delta.event_id` 关联最终完整事件。

* > Session 事件接口返回完整的会话主线程事件。子 Agent 线程只有生命周期、协作消息、自定义工具调用和需要客户端处理的工具授权事件会返回；自托管 Environment 中需要宿主执行的内置工具调用也会返回。思考、普通回复、Span 和预览帧，以及服务端生成的工具执行结果不返回；客户端回传的工具结果和授权回复仍会返回。

* > 线程级事件通过 `session_thread_id` 标明所属线程（主线程也填）；会话级事件（如 `session.status_*`、`session.error`）该字段为空。

* > Session 进入 `idle` 状态时，无论本轮停止原因为何，服务端都会按最后一个 `session.thread_status_idle`、`session.usage`、`session.status_idle` 的顺序返回本轮收尾事件。

* > `session.usage` 的 `id` 为 `sevt-usg-<对应的 session.status_idle 事件 ID>`，`processed_at` 与对应的 `session.status_idle` 相同。客户端应保留服务端返回顺序，不要仅按 `processed_at` 排序或去重。

## 客户端发送事件（请求）

### user.message

> 用户向智能体发送消息时触发

**type** `string`  |  事件类型

`user.message.type`

事件类型，固定为 `user.message`

**id** `string`  |  事件 ID

`user.message.id`

事件唯一标识符。可选；客户端可传入稳定 ID，服务端原样回填；省略时服务端生成形如 `sevt-...` 的 ID

**session_id** `string`  |  Session ID

`user.message.session_id`

目标 Session ID。请求路径已指定 Session 时可以省略

**processed_at** `string`  |  处理时间

`user.message.processed_at`

事件处理时间，由服务端生成并写入事件历史，采用 RFC 3339 格式

**content** `object[]`  |  消息内容

`user.message.content`

消息内容块列表，支持文本、图片、文档和视频四种类型

**文本** `object`

文本内容

**type** `string`  |  内容类型

`user.message.content.type`

内容类型，固定为 `text`

**text** `string` `必选`  |  文本内容

`user.message.content.text`

**图片** `object`

图片内容

**type** `string`  |  内容类型

`user.message.content.type`

内容类型，固定为 `image`

**source** `object` `必选`  |  图片源

`user.message.content.source`

**Base64 图片** `object`

Base64 编码图片

**type** `string` `必选`  |  内容类型

`user.message.content.source.type`

**media_type** `string` `必选`  |  MIME 类型

`user.message.content.source.media_type`

**data** `string` `必选`  |  Base64 数据

`user.message.content.source.data`

**URL 图片** `object`

**type** `string` `必选`  |  内容类型

`user.message.content.source.type`

**url** `string` `必选`  |  图片 URL

`user.message.content.source.url`

**文件图片** `object`

文件 ID 图片

**type** `string` `必选`  |  内容类型

`user.message.content.source.type`

**file_id** `string` `必选`  |  文件 ID

`user.message.content.source.file_id`

**文档** `object`

文档内容

**type** `string`  |  内容类型

`user.message.content.type`

内容类型，固定为 `document`

**source** `object` `必选`  |  文档源

`user.message.content.source`

文档源

**纯文本文档** `object`

**type** `string` `必选`  |  内容类型

`user.message.content.source.type`

**media_type** `string` `必选`  |  MIME 类型

`user.message.content.source.media_type`

**data** `string` `必选`  |  文本内容

`user.message.content.source.data`

**URL 文档** `object`

**type** `string` `必选`  |  内容类型

`user.message.content.source.type`

**url** `string` `必选`  |  文档 URL

`user.message.content.source.url`

**文件文档** `object`

文件 ID 文档

**type** `string` `必选`  |  内容类型

`user.message.content.source.type`

**file_id** `string` `必选`  |  文件 ID

`user.message.content.source.file_id`

**title** `string`  |  文档标题

`user.message.content.title`

**context** `string`  |  上下文说明

`user.message.content.context`

**视频** `object`

视频内容

**type** `string`  |  内容类型

`user.message.content.type`

内容类型，固定为 `video`

**source** `object` `必选`  |  视频源

`user.message.content.source`

视频源

**Base64 视频** `object`

Base64 编码视频

**type** `string` `必选`  |  内容类型

`user.message.content.source.type`

**media_type** `string` `必选`  |  MIME 类型

`user.message.content.source.media_type`

取值：`video/mp4` / `video/x-msvideo` / `video/quicktime`。

**data** `string` `必选`  |  Base64 数据

`user.message.content.source.data`

**fps** `number`  |  抽帧频率

`user.message.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**URL 视频** `object`

**type** `string` `必选`  |  内容类型

`user.message.content.source.type`

**url** `string` `必选`  |  视频 URL

`user.message.content.source.url`

公网可访问的视频 URL，可处理的视频大小以下游模型的输入限制为准；对象存储需将 `Content-Type` 设置为对应视频 MIME 类型

**fps** `number`  |  抽帧频率

`user.message.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**文件视频** `object`

文件 ID 视频

**type** `string` `必选`  |  内容类型

`user.message.content.source.type`

**file_id** `string` `必选`  |  文件 ID

`user.message.content.source.file_id`

**fps** `number`  |  抽帧频率

`user.message.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

---

### system.message

> 客户端向会话注入系统提示词时触发，必须作为同一 `events` 数组中 `user.message` 后的下一个事件发送

**type** `string`  |  事件类型

`system.message.type`

事件类型，固定为 `system.message`

**id** `string`  |  事件 ID

`system.message.id`

事件唯一标识符。可选；客户端可传入稳定 ID，服务端原样回填；省略时服务端生成形如 `sevt-...` 的 ID

**session_id** `string`  |  Session ID

`system.message.session_id`

目标 Session ID。请求路径已指定 Session 时可以省略

**processed_at** `string`  |  处理时间

`system.message.processed_at`

事件处理时间，由服务端生成并写入事件历史，采用 RFC 3339 格式

**content** `object[]` `必选`  |  消息内容

`system.message.content`

系统提示词的文本内容，至少包含一个文本块

**文本** `object`

文本内容

**type** `string`  |  内容类型

`system.message.content.type`

内容类型，固定为 `text`

**text** `string` `必选`  |  文本内容

`system.message.content.text`

---

### user.interrupt

> 用户发送中断指令，终止正在运行的线程/会话时触发

**type** `string`  |  事件类型

`user.interrupt.type`

事件类型，固定为 `user.interrupt`

**id** `string`  |  事件 ID

`user.interrupt.id`

事件唯一标识符。可选；客户端可传入稳定 ID，服务端原样回填；省略时服务端生成形如 `sevt-...` 的 ID

**session_id** `string`  |  Session ID

`user.interrupt.session_id`

目标 Session ID。请求路径已指定 Session 时可以省略

**processed_at** `string`  |  处理时间

`user.interrupt.processed_at`

事件处理时间，由服务端生成并写入事件历史，采用 RFC 3339 格式

**session_thread_id** `string`  |  线程 ID

`user.interrupt.session_thread_id`

要中断的线程 ID，不填则中断会话内所有活跃线程

**reason** `string`  |  中断原因

`user.interrupt.reason`

中断的具体原因说明，如切换任务、主动取消或超时终止

---

### user.tool_confirmation

> 用户对需要确认的工具调用进行批准/拒绝操作时触发

**type** `string`  |  事件类型

`user.tool_confirmation.type`

事件类型，固定为 `user.tool_confirmation`

**id** `string`  |  事件 ID

`user.tool_confirmation.id`

事件唯一标识符。可选；客户端可传入稳定 ID，服务端原样回填；省略时服务端生成形如 `sevt-...` 的 ID

**session_id** `string`  |  Session ID

`user.tool_confirmation.session_id`

目标 Session ID。请求路径已指定 Session 时可以省略

**processed_at** `string`  |  处理时间

`user.tool_confirmation.processed_at`

事件处理时间，由服务端生成并写入事件历史，采用 RFC 3339 格式

**result** `string` `必选`  |  确认结果

`user.tool_confirmation.result`

确认结果。`allow` 表示批准，`deny` 表示拒绝。

**tool_use_id** `string` `必选`  |  工具调用 ID

`user.tool_confirmation.tool_use_id`

对应的工具调用事件 ID（`agent.tool_use` 或 `agent.mcp_tool_use`）。当 `stop_reason.type` 为 `requires_action` 时，从 `stop_reason.event_ids` 获取该 ID 并原样填入

**permission_request_id** `string`  |  确认请求标识

`user.tool_confirmation.permission_request_id`

要确认的确认请求标识。从对应的 `agent.tool_use` 或 `agent.mcp_tool_use` 事件中原样获取并回传；同一工具调用修改参数后重新请求确认时，必须回传最新值，不能复用旧值。若对应事件未返回该字段，可省略，仅用 `tool_use_id` 关联待确认调用。

**deny_message** `string`  |  拒绝理由

`user.tool_confirmation.deny_message`

拒绝理由，仅当 `result` 为 `deny` 时有效。

**session_thread_id** `string`  |  线程 ID

`user.tool_confirmation.session_thread_id`

工具调用所属的线程 ID。可省略，服务端根据 `tool_use_id` 定位所属线程；显式传入时必须匹配该线程

---

### user.tool_result

> 自托管 Environment 中的 Worker 完成内置工具调用后，客户端回传执行结果时触发

**type** `string`  |  事件类型

`user.tool_result.type`

事件类型，固定为 `user.tool_result`

**id** `string`  |  事件 ID

`user.tool_result.id`

事件唯一标识符。可选；客户端可传入稳定 ID，服务端原样回填；省略时服务端生成形如 `sevt-...` 的 ID

**session_id** `string`  |  Session ID

`user.tool_result.session_id`

目标 Session ID。请求路径已指定 Session 时可以省略

**processed_at** `string`  |  处理时间

`user.tool_result.processed_at`

事件处理时间，由服务端生成并写入事件历史，采用 RFC 3339 格式

**tool_use_id** `string` `必选`  |  工具调用 ID

`user.tool_result.tool_use_id`

对应的 `agent.tool_use` 事件 ID。当 `stop_reason.type` 为 `requires_action` 时，从 `stop_reason.event_ids` 获取该 ID 并原样填入

**content** `object[]`  |  结果内容

`user.tool_result.content`

工具执行结果的多模态内容块列表，支持文本、图片、文档、视频和搜索结果

**文本** `object`

文本内容

**type** `string`  |  内容类型

`user.tool_result.content.type`

内容类型，固定为 `text`

**text** `string` `必选`  |  文本内容

`user.tool_result.content.text`

**图片** `object`

图片内容

**type** `string`  |  内容类型

`user.tool_result.content.type`

内容类型，固定为 `image`

**source** `object` `必选`  |  图片源

`user.tool_result.content.source`

**Base64 图片** `object`

Base64 编码图片

**type** `string` `必选`  |  内容类型

`user.tool_result.content.source.type`

**media_type** `string` `必选`  |  MIME 类型

`user.tool_result.content.source.media_type`

**data** `string` `必选`  |  Base64 数据

`user.tool_result.content.source.data`

**URL 图片** `object`

**type** `string` `必选`  |  内容类型

`user.tool_result.content.source.type`

**url** `string` `必选`  |  图片 URL

`user.tool_result.content.source.url`

**文件图片** `object`

文件 ID 图片

**type** `string` `必选`  |  内容类型

`user.tool_result.content.source.type`

**file_id** `string` `必选`  |  文件 ID

`user.tool_result.content.source.file_id`

**文档** `object`

文档内容

**type** `string`  |  内容类型

`user.tool_result.content.type`

内容类型，固定为 `document`

**source** `object` `必选`  |  文档源

`user.tool_result.content.source`

文档源

**纯文本文档** `object`

**type** `string` `必选`  |  内容类型

`user.tool_result.content.source.type`

**media_type** `string` `必选`  |  MIME 类型

`user.tool_result.content.source.media_type`

**data** `string` `必选`  |  文本内容

`user.tool_result.content.source.data`

**URL 文档** `object`

**type** `string` `必选`  |  内容类型

`user.tool_result.content.source.type`

**url** `string` `必选`  |  文档 URL

`user.tool_result.content.source.url`

**文件文档** `object`

文件 ID 文档

**type** `string` `必选`  |  内容类型

`user.tool_result.content.source.type`

**file_id** `string` `必选`  |  文件 ID

`user.tool_result.content.source.file_id`

**title** `string`  |  文档标题

`user.tool_result.content.title`

**context** `string`  |  上下文说明

`user.tool_result.content.context`

**视频** `object`

视频内容

**type** `string`  |  内容类型

`user.tool_result.content.type`

内容类型，固定为 `video`

**source** `object` `必选`  |  视频源

`user.tool_result.content.source`

视频源

**Base64 视频** `object`

Base64 编码视频

**type** `string` `必选`  |  内容类型

`user.tool_result.content.source.type`

**media_type** `string` `必选`  |  MIME 类型

`user.tool_result.content.source.media_type`

取值：`video/mp4` / `video/x-msvideo` / `video/quicktime`。

**data** `string` `必选`  |  Base64 数据

`user.tool_result.content.source.data`

**fps** `number`  |  抽帧频率

`user.tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**URL 视频** `object`

**type** `string` `必选`  |  内容类型

`user.tool_result.content.source.type`

**url** `string` `必选`  |  视频 URL

`user.tool_result.content.source.url`

公网可访问的视频 URL，可处理的视频大小以下游模型的输入限制为准；对象存储需将 `Content-Type` 设置为对应视频 MIME 类型

**fps** `number`  |  抽帧频率

`user.tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**文件视频** `object`

文件 ID 视频

**type** `string` `必选`  |  内容类型

`user.tool_result.content.source.type`

**file_id** `string` `必选`  |  文件 ID

`user.tool_result.content.source.file_id`

**fps** `number`  |  抽帧频率

`user.tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**搜索结果** `object`

**type** `string`  |  内容类型

`user.tool_result.content.type`

内容类型，固定为 `search_result`

**source** `string` `必选`  |  结果 URL

`user.tool_result.content.source`

**title** `string` `必选`  |  结果标题

`user.tool_result.content.title`

**content** `object[]` `必选`  |  结果内容

`user.tool_result.content.content`

搜索结果内容片段

**type** `string` `必选`  |  内容类型

`user.tool_result.content.content.type`

内容类型，固定为 `text`

**text** `string` `必选`  |  文本内容

`user.tool_result.content.content.text`

搜索结果文本片段

**citations** `object` `必选`  |  引用配置

`user.tool_result.content.citations`

搜索结果引用配置

**enabled** `boolean` `必选`  |  是否启用引用

`user.tool_result.content.citations.enabled`

是否启用引用标注

**is_error** `boolean`  |  是否错误

`user.tool_result.is_error`

工具是否执行失败。设为 `true` 时，Agent 会收到失败结果及 `content` 中的错误信息，并继续后续处理

**session_thread_id** `string`  |  线程 ID

`user.tool_result.session_thread_id`

触发工具调用的线程 ID。可省略，服务端根据 `tool_use_id` 定位所属线程；显式传入时必须匹配该线程

---

### user.custom_tool_result

> 客户端本地执行完自定义工具（`custom` 类型工具，如生图、生视频等场景）后回传结果时触发。通过 `custom_tool_use_id` 关联对应的 `agent.custom_tool_use` 事件。

**type** `string`  |  事件类型

`user.custom_tool_result.type`

事件类型，固定为 `user.custom_tool_result`

**id** `string`  |  事件 ID

`user.custom_tool_result.id`

事件唯一标识符。可选；客户端可传入稳定 ID，服务端原样回填；省略时服务端生成形如 `sevt-...` 的 ID

**session_id** `string`  |  Session ID

`user.custom_tool_result.session_id`

目标 Session ID。请求路径已指定 Session 时可以省略

**processed_at** `string`  |  处理时间

`user.custom_tool_result.processed_at`

事件处理时间，由服务端生成并写入事件历史，采用 RFC 3339 格式

**custom_tool_use_id** `string` `必选`  |  自定义工具调用 ID

`user.custom_tool_result.custom_tool_use_id`

对应的自定义工具调用事件 ID（来自 `agent.custom_tool_use`）。当 `stop_reason.type` 为 `requires_action` 时，从 `stop_reason.event_ids` 获取该 ID 并原样填入

**content** `object[]`  |  结果内容

`user.custom_tool_result.content`

工具执行结果的多模态内容块列表，字段结构以 `ToolResultContentBlock` 为准

**文本** `object`

文本内容

**type** `string`  |  内容类型

`user.custom_tool_result.content.type`

内容类型，固定为 `text`

**text** `string` `必选`  |  文本内容

`user.custom_tool_result.content.text`

**图片** `object`

图片内容

**type** `string`  |  内容类型

`user.custom_tool_result.content.type`

内容类型，固定为 `image`

**source** `object` `必选`  |  图片源

`user.custom_tool_result.content.source`

**Base64 图片** `object`

Base64 编码图片

**type** `string` `必选`  |  内容类型

`user.custom_tool_result.content.source.type`

**media_type** `string` `必选`  |  MIME 类型

`user.custom_tool_result.content.source.media_type`

**data** `string` `必选`  |  Base64 数据

`user.custom_tool_result.content.source.data`

**URL 图片** `object`

**type** `string` `必选`  |  内容类型

`user.custom_tool_result.content.source.type`

**url** `string` `必选`  |  图片 URL

`user.custom_tool_result.content.source.url`

**文件图片** `object`

文件 ID 图片

**type** `string` `必选`  |  内容类型

`user.custom_tool_result.content.source.type`

**file_id** `string` `必选`  |  文件 ID

`user.custom_tool_result.content.source.file_id`

**文档** `object`

文档内容

**type** `string`  |  内容类型

`user.custom_tool_result.content.type`

内容类型，固定为 `document`

**source** `object` `必选`  |  文档源

`user.custom_tool_result.content.source`

文档源

**纯文本文档** `object`

**type** `string` `必选`  |  内容类型

`user.custom_tool_result.content.source.type`

**media_type** `string` `必选`  |  MIME 类型

`user.custom_tool_result.content.source.media_type`

**data** `string` `必选`  |  文本内容

`user.custom_tool_result.content.source.data`

**URL 文档** `object`

**type** `string` `必选`  |  内容类型

`user.custom_tool_result.content.source.type`

**url** `string` `必选`  |  文档 URL

`user.custom_tool_result.content.source.url`

**文件文档** `object`

文件 ID 文档

**type** `string` `必选`  |  内容类型

`user.custom_tool_result.content.source.type`

**file_id** `string` `必选`  |  文件 ID

`user.custom_tool_result.content.source.file_id`

**title** `string`  |  文档标题

`user.custom_tool_result.content.title`

**context** `string`  |  上下文说明

`user.custom_tool_result.content.context`

**视频** `object`

视频内容

**type** `string`  |  内容类型

`user.custom_tool_result.content.type`

内容类型，固定为 `video`

**source** `object` `必选`  |  视频源

`user.custom_tool_result.content.source`

视频源

**Base64 视频** `object`

Base64 编码视频

**type** `string` `必选`  |  内容类型

`user.custom_tool_result.content.source.type`

**media_type** `string` `必选`  |  MIME 类型

`user.custom_tool_result.content.source.media_type`

取值：`video/mp4` / `video/x-msvideo` / `video/quicktime`。

**data** `string` `必选`  |  Base64 数据

`user.custom_tool_result.content.source.data`

**fps** `number`  |  抽帧频率

`user.custom_tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**URL 视频** `object`

**type** `string` `必选`  |  内容类型

`user.custom_tool_result.content.source.type`

**url** `string` `必选`  |  视频 URL

`user.custom_tool_result.content.source.url`

公网可访问的视频 URL，可处理的视频大小以下游模型的输入限制为准；对象存储需将 `Content-Type` 设置为对应视频 MIME 类型

**fps** `number`  |  抽帧频率

`user.custom_tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**文件视频** `object`

文件 ID 视频

**type** `string` `必选`  |  内容类型

`user.custom_tool_result.content.source.type`

**file_id** `string` `必选`  |  文件 ID

`user.custom_tool_result.content.source.file_id`

**fps** `number`  |  抽帧频率

`user.custom_tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**搜索结果** `object`

**type** `string`  |  内容类型

`user.custom_tool_result.content.type`

内容类型，固定为 `search_result`

**source** `string` `必选`  |  结果 URL

`user.custom_tool_result.content.source`

**title** `string` `必选`  |  结果标题

`user.custom_tool_result.content.title`

**content** `object[]` `必选`  |  结果内容

`user.custom_tool_result.content.content`

搜索结果内容片段

**type** `string` `必选`  |  内容类型

`user.custom_tool_result.content.content.type`

内容类型，固定为 `text`

**text** `string` `必选`  |  文本内容

`user.custom_tool_result.content.content.text`

搜索结果文本片段

**citations** `object` `必选`  |  引用配置

`user.custom_tool_result.content.citations`

搜索结果引用配置

**enabled** `boolean` `必选`  |  是否启用引用

`user.custom_tool_result.content.citations.enabled`

是否启用引用标注

**is_error** `boolean`  |  是否错误

`user.custom_tool_result.is_error`

工具是否执行失败

**session_thread_id** `string`  |  线程 ID

`user.custom_tool_result.session_thread_id`

触发工具调用的线程 ID。可省略，服务端根据 `custom_tool_use_id` 定位所属线程；显式传入时必须匹配该线程

---

## 服务端推送事件（响应）

### agent.message

> 智能体生成回复消息时触发，包括最终回复以及工具调用前后的中间文本（随模型行为不同而不同）

**type** `string`  |  事件类型

`agent.message.type`

事件类型，固定为 `agent.message`

**id** `string`  |  事件 ID

`agent.message.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`agent.message.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`agent.message.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**content** `object[]`  |  回复内容

`agent.message.content`

回复内容，仅包含文本块

**type** `string`  |  内容类型

`agent.message.content.type`

内容类型，固定为 `text`

**text** `string`  |  文本内容

`agent.message.content.text`

文本内容

**session_thread_id** `string`  |  线程 ID

`agent.message.session_thread_id`

事件所属线程 ID，多 Agent 会话中区分事件属于主线程还是子线程

---

### agent.thinking

> 智能体生成思考内容时触发

**type** `string`  |  事件类型

`agent.thinking.type`

事件类型，固定为 `agent.thinking`

**id** `string`  |  事件 ID

`agent.thinking.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`agent.thinking.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`agent.thinking.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**content** `object[]`  |  思考内容

`agent.thinking.content`

思考内容，仅包含文本块

**type** `string`  |  内容类型

`agent.thinking.content.type`

内容类型，固定为 `text`

**text** `string`  |  文本内容

`agent.thinking.content.text`

文本内容

**session_thread_id** `string`  |  线程 ID

`agent.thinking.session_thread_id`

事件所属线程 ID，多 Agent 会话中区分事件属于主线程还是子线程

---

### agent.tool_use

> 智能体决定调用内置工具时触发

**type** `string`  |  事件类型

`agent.tool_use.type`

事件类型，固定为 `agent.tool_use`

**id** `string`  |  事件 ID

`agent.tool_use.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`agent.tool_use.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`agent.tool_use.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**name** `string`  |  工具名称

`agent.tool_use.name`

工具名称。Skill 加载请求也通过 `agent.tool_use` 展示。客户端应按事件中的工具名称和输入字段识别 Skill 加载请求，不需要预先判断 Agent 类型

**input** `object`  |  输入参数

`agent.tool_use.input`

工具输入参数，JSON 对象。对应 Skill 加载请求时，存在以下两种结构：

* `name` 为 `skill` 时，`input.name` 表示被加载的 Skill 名称。

* `name` 为 `Skill` 时，`input.skill` 表示被加载的 Skill 名称。

示例：

```json
{
  "id": "sevt_skill_use_001",
  "type": "agent.tool_use",
  "processed_at": "2026-01-01T00:00:00Z",
  "name": "skill",
  "input": {
    "name": "web-search"
  },
  "evaluated_permission": "allow"
}
```

```json
{
  "id": "sevt_skill_use_002",
  "type": "agent.tool_use",
  "processed_at": "2026-01-01T00:00:00Z",
  "name": "Skill",
  "input": {
    "skill": "image-edit"
  },
  "evaluated_permission": "allow"
}
```

**evaluated_permission** `string`  |  权限结果

`agent.tool_use.evaluated_permission`

权限策略评估结果。`allow` 表示直接调用；`ask` 表示客户端需发送 `user.tool_confirmation`，确认前会话等待用户操作；`deny` 表示拒绝调用

**permission_request_id** `string`  |  确认请求标识

`agent.tool_use.permission_request_id`

仅当此工具调用需要客户端确认时返回。它标识一次确认请求，不标识工具调用（工具调用仍由 `tool_use_id` 标识）。同一批中的多个待确认调用各有不同的确认请求标识；同一工具调用修改参数后重新请求确认时，会生成新的标识，客户端应回传最新值，不能复用旧值。若未返回该字段，客户端在 `user.tool_confirmation` 中省略它，仅用 `tool_use_id` 关联。

**session_thread_id** `string`  |  线程 ID

`agent.tool_use.session_thread_id`

发起本次工具调用的线程 ID（主线程的调用填主线程 ID，子线程的调用填子线程 ID）。回传确认或结果时可省略，服务端根据 `tool_use_id` 定位所属线程

---

### agent.tool_result

> 内置工具执行完成并返回结果时触发

**type** `string`  |  事件类型

`agent.tool_result.type`

事件类型，固定为 `agent.tool_result`

**id** `string`  |  事件 ID

`agent.tool_result.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`agent.tool_result.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`agent.tool_result.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**tool_use_id** `string`  |  工具调用 ID

`agent.tool_result.tool_use_id`

对应的工具调用事件 ID

**content** `object[]`  |  结果内容

`agent.tool_result.content`

工具执行结果内容列表，可包含文本、图片、文档、视频或搜索结果。加载 Skill 的结果是否返回正文由 Skill 的可见性配置决定，事件中不会额外返回可见性字段。

不要根据 Skills API 的 `protection_enabled` 推断本字段是否返回；客户端只需按当前事件中是否存在 `content` 以及 `is_error` 的取值展示加载结果。

客户端可按以下方式展示：

* 返回 `content` 时，展示其中的结果正文。

* 未返回 `content` 且 `is_error` 为 `false` 时，表示 Skill 已加载完成，但结果正文不可见；不要展示为空结果或失败。

* `is_error` 为 `true` 时，表示工具执行失败。

有正文的结果示例：

```json
{
  "id": "sevt_skill_result_001",
  "type": "agent.tool_result",
  "processed_at": "2026-01-01T00:00:01Z",
  "tool_use_id": "sevt_skill_use_001",
  "content": [
    {
      "type": "text",
      "text": "Skill loaded."
    }
  ],
  "is_error": false
}
```

正文不可见的结果示例：

```json
{
  "id": "sevt_skill_result_002",
  "type": "agent.tool_result",
  "processed_at": "2026-01-01T00:00:01Z",
  "tool_use_id": "sevt_skill_use_002",
  "is_error": false
}
```

**长结果**：云环境中的内置工具返回过长且可恢复的纯文本时，方舟会把完整结果保存在当前 Session 的沙箱文件中，文本内容只返回紧凑摘要。如果任务依赖被省略的内容，Agent 会在当前 Session 中按摘要提示使用 `read` 或 `grep` 继续读取；客户端无需处理摘要中的路径。

**文本** `object`

文本内容

**type** `string`  |  内容类型

`agent.tool_result.content.type`

内容类型，固定为 `text`

**text** `string`  |  文本内容

`agent.tool_result.content.text`

**图片** `object`

图片内容

**type** `string`  |  内容类型

`agent.tool_result.content.type`

内容类型，固定为 `image`

**source** `object`  |  图片源

`agent.tool_result.content.source`

**Base64 图片** `object`

Base64 编码图片

**type** `string`  |  内容类型

`agent.tool_result.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.tool_result.content.source.media_type`

**data** `string`  |  Base64 数据

`agent.tool_result.content.source.data`

**URL 图片** `object`

**type** `string`  |  内容类型

`agent.tool_result.content.source.type`

**url** `string`  |  图片 URL

`agent.tool_result.content.source.url`

**文件图片** `object`

文件 ID 图片

**type** `string`  |  内容类型

`agent.tool_result.content.source.type`

**file_id** `string`  |  文件 ID

`agent.tool_result.content.source.file_id`

**文档** `object`

文档内容

**type** `string`  |  内容类型

`agent.tool_result.content.type`

内容类型，固定为 `document`

**source** `object`  |  文档源

`agent.tool_result.content.source`

文档源

**纯文本文档** `object`

**type** `string`  |  内容类型

`agent.tool_result.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.tool_result.content.source.media_type`

**data** `string`  |  文本内容

`agent.tool_result.content.source.data`

**URL 文档** `object`

**type** `string`  |  内容类型

`agent.tool_result.content.source.type`

**url** `string`  |  文档 URL

`agent.tool_result.content.source.url`

**文件文档** `object`

文件 ID 文档

**type** `string`  |  内容类型

`agent.tool_result.content.source.type`

**file_id** `string`  |  文件 ID

`agent.tool_result.content.source.file_id`

**title** `string`  |  文档标题

`agent.tool_result.content.title`

**context** `string`  |  上下文说明

`agent.tool_result.content.context`

**视频** `object`

视频内容

**type** `string`  |  内容类型

`agent.tool_result.content.type`

内容类型，固定为 `video`

**source** `object`  |  视频源

`agent.tool_result.content.source`

视频源

**Base64 视频** `object`

Base64 编码视频

**type** `string`  |  内容类型

`agent.tool_result.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.tool_result.content.source.media_type`

取值：`video/mp4` / `video/x-msvideo` / `video/quicktime`。

**data** `string`  |  Base64 数据

`agent.tool_result.content.source.data`

**fps** `number`  |  抽帧频率

`agent.tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**URL 视频** `object`

**type** `string`  |  内容类型

`agent.tool_result.content.source.type`

**url** `string`  |  视频 URL

`agent.tool_result.content.source.url`

公网可访问的视频 URL，可处理的视频大小以下游模型的输入限制为准；对象存储需将 `Content-Type` 设置为对应视频 MIME 类型

**fps** `number`  |  抽帧频率

`agent.tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**文件视频** `object`

文件 ID 视频

**type** `string`  |  内容类型

`agent.tool_result.content.source.type`

**file_id** `string`  |  文件 ID

`agent.tool_result.content.source.file_id`

**fps** `number`  |  抽帧频率

`agent.tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**搜索结果** `object`

**type** `string`  |  内容类型

`agent.tool_result.content.type`

内容类型，固定为 `search_result`

**source** `string`  |  结果 URL

`agent.tool_result.content.source`

**title** `string`  |  结果标题

`agent.tool_result.content.title`

**content** `object[]`  |  结果内容

`agent.tool_result.content.content`

搜索结果内容片段

**type** `string`  |  内容类型

`agent.tool_result.content.content.type`

内容类型，固定为 `text`

**text** `string`  |  文本内容

`agent.tool_result.content.content.text`

搜索结果文本片段

**citations** `object`  |  引用配置

`agent.tool_result.content.citations`

搜索结果引用配置

**enabled** `boolean`  |  是否启用引用

`agent.tool_result.content.citations.enabled`

是否启用引用标注

**is_error** `boolean`  |  是否错误

`agent.tool_result.is_error`

执行是否出错

**session_thread_id** `string`  |  线程 ID

`agent.tool_result.session_thread_id`

工具执行所属线程 ID，多 Agent 会话中区分事件属于主线程还是子线程

---

### agent.mcp_tool_use

> 智能体决定调用 MCP 服务提供的工具时触发

**type** `string`  |  事件类型

`agent.mcp_tool_use.type`

事件类型，固定为 `agent.mcp_tool_use`

**id** `string`  |  事件 ID

`agent.mcp_tool_use.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`agent.mcp_tool_use.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`agent.mcp_tool_use.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**mcp_server_name** `string`  |  MCP 服务名

`agent.mcp_tool_use.mcp_server_name`

MCP 服务名称

**name** `string`  |  工具名称

`agent.mcp_tool_use.name`

工具名称

**input** `object`  |  输入参数

`agent.mcp_tool_use.input`

工具输入参数，JSON 对象

**evaluated_permission** `string`  |  权限结果

`agent.mcp_tool_use.evaluated_permission`

权限策略评估结果。`allow` 表示直接调用；`ask` 表示客户端需发送 `user.tool_confirmation`，确认前会话等待用户操作；`deny` 表示拒绝调用

**permission_request_id** `string`  |  确认请求标识

`agent.mcp_tool_use.permission_request_id`

仅当此工具调用需要客户端确认时返回。它标识一次确认请求，不标识工具调用（工具调用仍由 `tool_use_id` 标识）。同一批中的多个待确认调用各有不同的确认请求标识；同一工具调用修改参数后重新请求确认时，会生成新的标识，客户端应回传最新值，不能复用旧值。若未返回该字段，客户端在 `user.tool_confirmation` 中省略它，仅用 `tool_use_id` 关联。

**session_thread_id** `string`  |  线程 ID

`agent.mcp_tool_use.session_thread_id`

发起本次 MCP 工具调用的线程 ID（主线程的调用填主线程 ID，子线程的调用填子线程 ID）。回传确认时可省略，服务端根据 `tool_use_id` 定位所属线程

---

### agent.mcp_tool_result

> MCP 工具执行完成并返回结果时触发

**type** `string`  |  事件类型

`agent.mcp_tool_result.type`

事件类型，固定为 `agent.mcp_tool_result`

**id** `string`  |  事件 ID

`agent.mcp_tool_result.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`agent.mcp_tool_result.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`agent.mcp_tool_result.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**mcp_tool_use_id** `string`  |  MCP 工具调用 ID

`agent.mcp_tool_result.mcp_tool_use_id`

对应的 MCP 工具调用事件 ID

**content** `object[]`  |  结果内容

`agent.mcp_tool_result.content`

工具执行结果内容列表，可包含文本、图片、文档、视频或搜索结果。

云环境中的 MCP 工具返回过长且可恢复的纯文本时，方舟会把完整结果保存在当前 Session 的沙箱文件中，文本内容只返回紧凑摘要。如果任务依赖被省略的内容，Agent 会在当前 Session 中按摘要提示使用 `read` 或 `grep` 继续读取；客户端无需处理摘要中的路径。

**文本** `object`

文本内容

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.type`

内容类型，固定为 `text`

**text** `string`  |  文本内容

`agent.mcp_tool_result.content.text`

**图片** `object`

图片内容

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.type`

内容类型，固定为 `image`

**source** `object`  |  图片源

`agent.mcp_tool_result.content.source`

**Base64 图片** `object`

Base64 编码图片

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.mcp_tool_result.content.source.media_type`

**data** `string`  |  Base64 数据

`agent.mcp_tool_result.content.source.data`

**URL 图片** `object`

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.source.type`

**url** `string`  |  图片 URL

`agent.mcp_tool_result.content.source.url`

**文件图片** `object`

文件 ID 图片

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.source.type`

**file_id** `string`  |  文件 ID

`agent.mcp_tool_result.content.source.file_id`

**文档** `object`

文档内容

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.type`

内容类型，固定为 `document`

**source** `object`  |  文档源

`agent.mcp_tool_result.content.source`

文档源

**纯文本文档** `object`

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.mcp_tool_result.content.source.media_type`

**data** `string`  |  文本内容

`agent.mcp_tool_result.content.source.data`

**URL 文档** `object`

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.source.type`

**url** `string`  |  文档 URL

`agent.mcp_tool_result.content.source.url`

**文件文档** `object`

文件 ID 文档

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.source.type`

**file_id** `string`  |  文件 ID

`agent.mcp_tool_result.content.source.file_id`

**title** `string`  |  文档标题

`agent.mcp_tool_result.content.title`

**context** `string`  |  上下文说明

`agent.mcp_tool_result.content.context`

**视频** `object`

视频内容

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.type`

内容类型，固定为 `video`

**source** `object`  |  视频源

`agent.mcp_tool_result.content.source`

视频源

**Base64 视频** `object`

Base64 编码视频

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.mcp_tool_result.content.source.media_type`

取值：`video/mp4` / `video/x-msvideo` / `video/quicktime`。

**data** `string`  |  Base64 数据

`agent.mcp_tool_result.content.source.data`

**fps** `number`  |  抽帧频率

`agent.mcp_tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**URL 视频** `object`

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.source.type`

**url** `string`  |  视频 URL

`agent.mcp_tool_result.content.source.url`

公网可访问的视频 URL，可处理的视频大小以下游模型的输入限制为准；对象存储需将 `Content-Type` 设置为对应视频 MIME 类型

**fps** `number`  |  抽帧频率

`agent.mcp_tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**文件视频** `object`

文件 ID 视频

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.source.type`

**file_id** `string`  |  文件 ID

`agent.mcp_tool_result.content.source.file_id`

**fps** `number`  |  抽帧频率

`agent.mcp_tool_result.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**搜索结果** `object`

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.type`

内容类型，固定为 `search_result`

**source** `string`  |  结果 URL

`agent.mcp_tool_result.content.source`

**title** `string`  |  结果标题

`agent.mcp_tool_result.content.title`

**content** `object[]`  |  结果内容

`agent.mcp_tool_result.content.content`

搜索结果内容片段

**type** `string`  |  内容类型

`agent.mcp_tool_result.content.content.type`

内容类型，固定为 `text`

**text** `string`  |  文本内容

`agent.mcp_tool_result.content.content.text`

搜索结果文本片段

**citations** `object`  |  引用配置

`agent.mcp_tool_result.content.citations`

搜索结果引用配置

**enabled** `boolean`  |  是否启用引用

`agent.mcp_tool_result.content.citations.enabled`

是否启用引用标注

**is_error** `boolean`  |  是否错误

`agent.mcp_tool_result.is_error`

执行是否出错

---

### agent.custom_tool_use

> 智能体决定调用客户端提供的自定义工具（`custom` 类型工具，如生图、生视频等场景）时触发。客户端执行工具后，通过 `user.custom_tool_result` 回传结果；`custom_tool_use_id` 需与本事件 `id` 一一匹配。

**type** `string`  |  事件类型

`agent.custom_tool_use.type`

事件类型，固定为 `agent.custom_tool_use`

**id** `string`  |  事件 ID

`agent.custom_tool_use.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`agent.custom_tool_use.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`agent.custom_tool_use.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**name** `string`  |  工具名称

`agent.custom_tool_use.name`

自定义工具名称，对应 Agent 配置中 `custom` 类型工具项的 `name`

**input** `object`  |  输入参数

`agent.custom_tool_use.input`

工具输入参数，JSON 对象

**session_thread_id** `string`  |  线程 ID

`agent.custom_tool_use.session_thread_id`

工具调用所属线程 ID。子线程触发的工具调用会返回该字段，可用于定位对应的线程事件

---

### agent.thread_message_received

> 多智能体场景下，当前线程收到其他线程/智能体发来的消息时触发

**type** `string`  |  事件类型

`agent.thread_message_received.type`

事件类型，固定为 `agent.thread_message_received`

**id** `string`  |  事件 ID

`agent.thread_message_received.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`agent.thread_message_received.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`agent.thread_message_received.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**content** `object[]`  |  消息内容

`agent.thread_message_received.content`

收到的消息内容

**文本** `object`

文本内容

**type** `string`  |  内容类型

`agent.thread_message_received.content.type`

内容类型，固定为 `text`

**text** `string`  |  文本内容

`agent.thread_message_received.content.text`

**图片** `object`

图片内容

**type** `string`  |  内容类型

`agent.thread_message_received.content.type`

内容类型，固定为 `image`

**source** `object`  |  图片源

`agent.thread_message_received.content.source`

**Base64 图片** `object`

Base64 编码图片

**type** `string`  |  内容类型

`agent.thread_message_received.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.thread_message_received.content.source.media_type`

**data** `string`  |  Base64 数据

`agent.thread_message_received.content.source.data`

**URL 图片** `object`

**type** `string`  |  内容类型

`agent.thread_message_received.content.source.type`

**url** `string`  |  图片 URL

`agent.thread_message_received.content.source.url`

**文件图片** `object`

文件 ID 图片

**type** `string`  |  内容类型

`agent.thread_message_received.content.source.type`

**file_id** `string`  |  文件 ID

`agent.thread_message_received.content.source.file_id`

**文档** `object`

文档内容

**type** `string`  |  内容类型

`agent.thread_message_received.content.type`

内容类型，固定为 `document`

**source** `object`  |  文档源

`agent.thread_message_received.content.source`

文档源

**纯文本文档** `object`

**type** `string`  |  内容类型

`agent.thread_message_received.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.thread_message_received.content.source.media_type`

**data** `string`  |  文本内容

`agent.thread_message_received.content.source.data`

**URL 文档** `object`

**type** `string`  |  内容类型

`agent.thread_message_received.content.source.type`

**url** `string`  |  文档 URL

`agent.thread_message_received.content.source.url`

**文件文档** `object`

文件 ID 文档

**type** `string`  |  内容类型

`agent.thread_message_received.content.source.type`

**file_id** `string`  |  文件 ID

`agent.thread_message_received.content.source.file_id`

**title** `string`  |  文档标题

`agent.thread_message_received.content.title`

**context** `string`  |  上下文说明

`agent.thread_message_received.content.context`

**视频** `object`

视频内容

**type** `string`  |  内容类型

`agent.thread_message_received.content.type`

内容类型，固定为 `video`

**source** `object`  |  视频源

`agent.thread_message_received.content.source`

视频源

**Base64 视频** `object`

Base64 编码视频

**type** `string`  |  内容类型

`agent.thread_message_received.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.thread_message_received.content.source.media_type`

取值：`video/mp4` / `video/x-msvideo` / `video/quicktime`。

**data** `string`  |  Base64 数据

`agent.thread_message_received.content.source.data`

**fps** `number`  |  抽帧频率

`agent.thread_message_received.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**URL 视频** `object`

**type** `string`  |  内容类型

`agent.thread_message_received.content.source.type`

**url** `string`  |  视频 URL

`agent.thread_message_received.content.source.url`

公网可访问的视频 URL，可处理的视频大小以下游模型的输入限制为准；对象存储需将 `Content-Type` 设置为对应视频 MIME 类型

**fps** `number`  |  抽帧频率

`agent.thread_message_received.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**文件视频** `object`

文件 ID 视频

**type** `string`  |  内容类型

`agent.thread_message_received.content.source.type`

**file_id** `string`  |  文件 ID

`agent.thread_message_received.content.source.file_id`

**fps** `number`  |  抽帧频率

`agent.thread_message_received.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**from_session_thread_id** `string`  |  来源线程 ID

`agent.thread_message_received.from_session_thread_id`

消息来源线程 ID

**from_agent_name** `string`  |  来源智能体名称

`agent.thread_message_received.from_agent_name`

发送方智能体名称，来自主智能体时为空

**session_thread_id** `string`  |  线程 ID

`agent.thread_message_received.session_thread_id`

接收消息的线程 ID，多 Agent 会话中区分事件属于主线程还是子线程

---

### agent.thread_message_sent

> 多智能体场景下，当前线程向其他线程/智能体发送消息时触发

**type** `string`  |  事件类型

`agent.thread_message_sent.type`

事件类型，固定为 `agent.thread_message_sent`

**id** `string`  |  事件 ID

`agent.thread_message_sent.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`agent.thread_message_sent.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`agent.thread_message_sent.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**content** `object[]`  |  消息内容

`agent.thread_message_sent.content`

发送的消息内容

**文本** `object`

文本内容

**type** `string`  |  内容类型

`agent.thread_message_sent.content.type`

内容类型，固定为 `text`

**text** `string`  |  文本内容

`agent.thread_message_sent.content.text`

**图片** `object`

图片内容

**type** `string`  |  内容类型

`agent.thread_message_sent.content.type`

内容类型，固定为 `image`

**source** `object`  |  图片源

`agent.thread_message_sent.content.source`

**Base64 图片** `object`

Base64 编码图片

**type** `string`  |  内容类型

`agent.thread_message_sent.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.thread_message_sent.content.source.media_type`

**data** `string`  |  Base64 数据

`agent.thread_message_sent.content.source.data`

**URL 图片** `object`

**type** `string`  |  内容类型

`agent.thread_message_sent.content.source.type`

**url** `string`  |  图片 URL

`agent.thread_message_sent.content.source.url`

**文件图片** `object`

文件 ID 图片

**type** `string`  |  内容类型

`agent.thread_message_sent.content.source.type`

**file_id** `string`  |  文件 ID

`agent.thread_message_sent.content.source.file_id`

**文档** `object`

文档内容

**type** `string`  |  内容类型

`agent.thread_message_sent.content.type`

内容类型，固定为 `document`

**source** `object`  |  文档源

`agent.thread_message_sent.content.source`

文档源

**纯文本文档** `object`

**type** `string`  |  内容类型

`agent.thread_message_sent.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.thread_message_sent.content.source.media_type`

**data** `string`  |  文本内容

`agent.thread_message_sent.content.source.data`

**URL 文档** `object`

**type** `string`  |  内容类型

`agent.thread_message_sent.content.source.type`

**url** `string`  |  文档 URL

`agent.thread_message_sent.content.source.url`

**文件文档** `object`

文件 ID 文档

**type** `string`  |  内容类型

`agent.thread_message_sent.content.source.type`

**file_id** `string`  |  文件 ID

`agent.thread_message_sent.content.source.file_id`

**title** `string`  |  文档标题

`agent.thread_message_sent.content.title`

**context** `string`  |  上下文说明

`agent.thread_message_sent.content.context`

**视频** `object`

视频内容

**type** `string`  |  内容类型

`agent.thread_message_sent.content.type`

内容类型，固定为 `video`

**source** `object`  |  视频源

`agent.thread_message_sent.content.source`

视频源

**Base64 视频** `object`

Base64 编码视频

**type** `string`  |  内容类型

`agent.thread_message_sent.content.source.type`

**media_type** `string`  |  MIME 类型

`agent.thread_message_sent.content.source.media_type`

取值：`video/mp4` / `video/x-msvideo` / `video/quicktime`。

**data** `string`  |  Base64 数据

`agent.thread_message_sent.content.source.data`

**fps** `number`  |  抽帧频率

`agent.thread_message_sent.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**URL 视频** `object`

**type** `string`  |  内容类型

`agent.thread_message_sent.content.source.type`

**url** `string`  |  视频 URL

`agent.thread_message_sent.content.source.url`

公网可访问的视频 URL，可处理的视频大小以下游模型的输入限制为准；对象存储需将 `Content-Type` 设置为对应视频 MIME 类型

**fps** `number`  |  抽帧频率

`agent.thread_message_sent.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**文件视频** `object`

文件 ID 视频

**type** `string`  |  内容类型

`agent.thread_message_sent.content.source.type`

**file_id** `string`  |  文件 ID

`agent.thread_message_sent.content.source.file_id`

**fps** `number`  |  抽帧频率

`agent.thread_message_sent.content.source.fps`

抽帧频率，取值范围为 0.2 到 5；省略时使用下游模型的默认策略

**to_session_thread_id** `string`  |  目标线程 ID

`agent.thread_message_sent.to_session_thread_id`

消息目标线程 ID

**to_agent_name** `string`  |  目标智能体名称

`agent.thread_message_sent.to_agent_name`

接收方智能体名称，发给主智能体时为空

**session_thread_id** `string`  |  线程 ID

`agent.thread_message_sent.session_thread_id`

发送消息的线程 ID，多 Agent 会话中区分事件属于主线程还是子线程

---

### agent.thread_context_compacted

> 线程上下文达到长度限制，自动进行摘要压缩时触发

**type** `string`  |  事件类型

`agent.thread_context_compacted.type`

事件类型，固定为 `agent.thread_context_compacted`

**id** `string`  |  事件 ID

`agent.thread_context_compacted.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`agent.thread_context_compacted.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`agent.thread_context_compacted.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

---

### session.error

> 会话执行过程中发生错误时触发

**type** `string`  |  事件类型

`session.error.type`

事件类型，固定为 `session.error`

**id** `string`  |  事件 ID

`session.error.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.error.processed_at`

事件处理时间，采用 RFC 3339 格式

**error** `object`  |  错误详情

`session.error.error`

错误详情，支持多态错误类型

**未知错误** `object`

**type** `string`  |  错误类型

`session.error.error.type`

**code** `string`  |  错误码

`session.error.error.code`

服务端返回的具体错误码，用于快速定位问题类型，如 `InternalError`、`ModelNotReady` 等

**message** `string`  |  错误信息

`session.error.error.message`

**retry_status** `object`  |  重试状态

`session.error.error.retry_status`

重试状态

**重试中** `object`

服务端正在自动重试，客户端应等待

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `retrying`，表示服务端正在自动重试

**重试耗尽** `object`

当前轮次结束，会话恢复为空闲状态后可继续发送输入

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `exhausted`，表示已用尽当前轮次重试次数

**终止** `object`

会话将进入终止状态，客户端不能继续发送事件

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `terminal`，表示会话将进入终止状态

**模型过载** `object`

**type** `string`  |  错误类型

`session.error.error.type`

**message** `string`  |  错误信息

`session.error.error.message`

**retry_status** `object`  |  重试状态

`session.error.error.retry_status`

重试状态

**重试中** `object`

服务端正在自动重试，客户端应等待

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `retrying`，表示服务端正在自动重试

**重试耗尽** `object`

当前轮次结束，会话恢复为空闲状态后可继续发送输入

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `exhausted`，表示已用尽当前轮次重试次数

**终止** `object`

会话将进入终止状态，客户端不能继续发送事件

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `terminal`，表示会话将进入终止状态

**模型限流** `object`

**type** `string`  |  错误类型

`session.error.error.type`

**message** `string`  |  错误信息

`session.error.error.message`

**retry_status** `object`  |  重试状态

`session.error.error.retry_status`

重试状态

**重试中** `object`

服务端正在自动重试，客户端应等待

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `retrying`，表示服务端正在自动重试

**重试耗尽** `object`

当前轮次结束，会话恢复为空闲状态后可继续发送输入

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `exhausted`，表示已用尽当前轮次重试次数

**终止** `object`

会话将进入终止状态，客户端不能继续发送事件

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `terminal`，表示会话将进入终止状态

**请求失败** `object`

模型请求失败

**type** `string`  |  错误类型

`session.error.error.type`

**message** `string`  |  错误信息

`session.error.error.message`

**retry_status** `object`  |  重试状态

`session.error.error.retry_status`

重试状态

**重试中** `object`

服务端正在自动重试，客户端应等待

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `retrying`，表示服务端正在自动重试

**重试耗尽** `object`

当前轮次结束，会话恢复为空闲状态后可继续发送输入

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `exhausted`，表示已用尽当前轮次重试次数

**终止** `object`

会话将进入终止状态，客户端不能继续发送事件

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `terminal`，表示会话将进入终止状态

**MCP 连接失败** `object`

**type** `string`  |  错误类型

`session.error.error.type`

**message** `string`  |  错误信息

`session.error.error.message`

**retry_status** `object`  |  重试状态

`session.error.error.retry_status`

重试状态

**重试中** `object`

服务端正在自动重试，客户端应等待

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `retrying`，表示服务端正在自动重试

**重试耗尽** `object`

当前轮次结束，会话恢复为空闲状态后可继续发送输入

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `exhausted`，表示已用尽当前轮次重试次数

**终止** `object`

会话将进入终止状态，客户端不能继续发送事件

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `terminal`，表示会话将进入终止状态

**mcp_server_name** `string`  |  MCP 服务名

`session.error.error.mcp_server_name`

**MCP 认证失败** `object`

**type** `string`  |  错误类型

`session.error.error.type`

**message** `string`  |  错误信息

`session.error.error.message`

**retry_status** `object`  |  重试状态

`session.error.error.retry_status`

重试状态

**重试中** `object`

服务端正在自动重试，客户端应等待

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `retrying`，表示服务端正在自动重试

**重试耗尽** `object`

当前轮次结束，会话恢复为空闲状态后可继续发送输入

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `exhausted`，表示已用尽当前轮次重试次数

**终止** `object`

会话将进入终止状态，客户端不能继续发送事件

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `terminal`，表示会话将进入终止状态

**mcp_server_name** `string`  |  MCP 服务名

`session.error.error.mcp_server_name`

**计费错误** `object`

**type** `string`  |  错误类型

`session.error.error.type`

**message** `string`  |  错误信息

`session.error.error.message`

**retry_status** `object`  |  重试状态

`session.error.error.retry_status`

重试状态

**重试中** `object`

服务端正在自动重试，客户端应等待

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `retrying`，表示服务端正在自动重试

**重试耗尽** `object`

当前轮次结束，会话恢复为空闲状态后可继续发送输入

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `exhausted`，表示已用尽当前轮次重试次数

**终止** `object`

会话将进入终止状态，客户端不能继续发送事件

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `terminal`，表示会话将进入终止状态

**凭证不可达** `object`

凭证服务不可达

**type** `string`  |  错误类型

`session.error.error.type`

**message** `string`  |  错误信息

`session.error.error.message`

**retry_status** `object`  |  重试状态

`session.error.error.retry_status`

重试状态

**重试中** `object`

服务端正在自动重试，客户端应等待

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `retrying`，表示服务端正在自动重试

**重试耗尽** `object`

当前轮次结束，会话恢复为空闲状态后可继续发送输入

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `exhausted`，表示已用尽当前轮次重试次数

**终止** `object`

会话将进入终止状态，客户端不能继续发送事件

**type** `string`  |  状态类型

`session.error.error.retry_status.type`

状态类型，固定为 `terminal`，表示会话将进入终止状态

**vault_id** `string`  |  保管库 ID

`session.error.error.vault_id`

**credential_id** `string`  |  凭证 ID

`session.error.error.credential_id`

---

### session.deleted

> 会话被删除时触发。收到该事件后，该会话不会再产生后续事件，客户端应结束当前流式连接

**type** `string`  |  事件类型

`session.deleted.type`

事件类型，固定为 `session.deleted`

**id** `string`  |  事件 ID

`session.deleted.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.deleted.processed_at`

事件处理时间，采用 RFC 3339 格式

---

### session.thread_created

> 多智能体会话中新线程创建成功时触发。Session 事件接口会返回该通知；子线程内部的完整执行过程需订阅或查询对应线程

**type** `string`  |  事件类型

`session.thread_created.type`

事件类型，固定为 `session.thread_created`

**id** `string`  |  事件 ID

`session.thread_created.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.thread_created.processed_at`

事件处理时间，采用 RFC 3339 格式

**agent_name** `string`  |  智能体名称

`session.thread_created.agent_name`

线程所属智能体名称

**session_thread_id** `string`  |  线程 ID

`session.thread_created.session_thread_id`

新创建的线程 ID

**parent_thread_id** `string`  |  父线程 ID

`session.thread_created.parent_thread_id`

父线程 ID。当前线程由父线程中的 Agent 创建，通过此字段关联来源

---

### session.status_running

> 会话开始处理任务、状态变为 `running` 时触发。只要会话内任一未归档线程开始执行任务或进入重调度，会话就会进入 `running`

**type** `string`  |  事件类型

`session.status_running.type`

事件类型，固定为 `session.status_running`

**id** `string`  |  事件 ID

`session.status_running.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.status_running.processed_at`

事件处理时间，采用 RFC 3339 格式

---

### session.usage

> 会话即将进入空闲状态时触发。无论本轮停止原因为何，服务端都会在最后一个 `session.thread_status_idle` 之后、`session.status_idle` 之前返回会话的最新累计用量快照

**type** `string`  |  事件类型

`session.usage.type`

事件类型，固定为 `session.usage`

**id** `string`  |  事件 ID

`session.usage.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.usage.processed_at`

事件处理时间，采用 RFC 3339 格式

**usage** `object`  |  累计用量

`session.usage.usage`

会话运行期间累计的运行时长、模型 token 和服务端搜索请求统计

**active_seconds** `number`  |  累计运行时长

`session.usage.usage.active_seconds`

会话实际处于运行状态的累计秒数。每次会话从 `running` 回到 `idle` 或 `terminated`，系统才把这次运行的时长累加进去；会话当前还在运行的时间暂不计入。

**cache_creation** `object`  |  缓存创建统计

`session.usage.usage.cache_creation`

提示词缓存创建 token 统计。`session.usage` 事件当前不返回实际缓存创建量，两个字段固定返回 `0`；返回 `0` 不表示会话未创建缓存

**ephemeral_1h_input_tokens** `integer`  |  1 小时缓存输入 token 数

`session.usage.usage.cache_creation.ephemeral_1h_input_tokens`

1 小时有效期提示词缓存的输入 token 数。当前固定返回 `0`，不用于判断会话是否创建缓存

**ephemeral_5m_input_tokens** `integer`  |  5 分钟缓存输入 token 数

`session.usage.usage.cache_creation.ephemeral_5m_input_tokens`

5 分钟有效期提示词缓存的输入 token 数。当前固定返回 `0`，不用于判断会话是否创建缓存

**cache_read_input_tokens** `integer`  |  缓存读取 token 数

`session.usage.usage.cache_read_input_tokens`

会话累计从提示词缓存读取的输入 token 数，已包含在 `input_tokens` 内

**input_tokens** `integer`  |  输入 token 数

`session.usage.usage.input_tokens`

会话内所有模型请求累计消耗的输入 token 总数，包含缓存读取和缓存写入的部分

**output_tokens** `integer`  |  输出 token 数

`session.usage.usage.output_tokens`

会话内所有模型请求累计生成的输出 token 总数

**server_tool_use** `object`  |  服务端工具用量

`session.usage.usage.server_tool_use`

会话内服务端托管工具累计用量，包括搜索请求次数和视频生成用量

**web_fetch_requests** `integer`  |  网页抓取请求次数

`session.usage.usage.server_tool_use.web_fetch_requests`

服务端执行网页抓取的累计请求次数

**web_search_requests** `integer`  |  联网搜索请求次数

`session.usage.usage.server_tool_use.web_search_requests`

服务端执行联网搜索的累计请求次数

**general_search_requests** `integer`  |  通用搜索请求次数

`session.usage.usage.server_tool_use.general_search_requests`

服务端执行通用搜索的累计请求次数

**visual_search_requests** `integer`  |  视觉搜索请求次数

`session.usage.usage.server_tool_use.visual_search_requests`

服务端执行视觉搜索的累计请求次数

**video_generate** `object[]`  |  生视频用量

`session.usage.usage.server_tool_use.video_generate`

内置 `video_generate` 工具按模型分组的累计用量。没有生视频用量时，不返回该字段。

**name** `string`  |  模型名

`session.usage.usage.server_tool_use.video_generate.name`

工具配置中的模型名（`configs[].models[].name`），例如 `doubao-seedance-2-5`。

**id** `string`  |  模型 ID

`session.usage.usage.server_tool_use.video_generate.id`

实际调用的模型或推理接入点 ID（`configs[].models[].id`，可为模型 ID 或推理接入点 ID）。

**requests** `integer`  |  成功任务数

`session.usage.usage.server_tool_use.video_generate.requests`

上游成功完成且返回用量的任务数。

**tokens** `integer`  |  累计 token 数

`session.usage.usage.server_tool_use.video_generate.tokens`

视频生成消耗的 token 累计值，用于计费核算。

---

### session.status_idle

> 会话内没有正在运行或重调度的线程时触发，状态变为 `idle`。仍有线程等待工具授权或外部结果时，`stop_reason.type` 为 `requires_action`

**type** `string`  |  事件类型

`session.status_idle.type`

事件类型，固定为 `session.status_idle`

**id** `string`  |  事件 ID

`session.status_idle.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.status_idle.processed_at`

事件处理时间，采用 RFC 3339 格式

**stop_reason** `object`  |  停止原因

`session.status_idle.stop_reason`

停止原因，支持多态类型

**正常结束** `object`

当前轮次正常结束，客户端可以发送下一条消息

**type** `string`  |  停止原因类型

`session.status_idle.stop_reason.type`

**需要操作** `object`

需要用户操作

**type** `string`  |  停止原因类型

`session.status_idle.stop_reason.type`

**event_ids** `string[]`  |  待处理事件 ID 列表

`session.status_idle.stop_reason.event_ids`

待处理的工具调用事件 ID 列表。客户端处理对应操作后，将 ID 原样填入确认或结果事件

**重试耗尽** `object`

已用尽当前轮次重试次数，仅结束当前轮次；会话恢复为空闲状态后仍可继续发送输入

**type** `string`  |  停止原因类型

`session.status_idle.stop_reason.type`

---

### session.status_rescheduled

> 会话因临时错误进入自动恢复和重新调度过程时触发

**type** `string`  |  事件类型

`session.status_rescheduled.type`

事件类型，固定为 `session.status_rescheduled`

**id** `string`  |  事件 ID

`session.status_rescheduled.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.status_rescheduled.processed_at`

事件处理时间，采用 RFC 3339 格式

---

### session.status_terminated

> 会话进入终态时触发。该状态下不能继续发送事件；`retries_exhausted` 仅表示当前轮次结束，不代表会话终止

**type** `string`  |  事件类型

`session.status_terminated.type`

事件类型，固定为 `session.status_terminated`

**id** `string`  |  事件 ID

`session.status_terminated.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.status_terminated.processed_at`

事件处理时间，采用 RFC 3339 格式

---

### session.thread_status_running

> 线程开始处理任务，进入运行状态时触发

**type** `string`  |  事件类型

`session.thread_status_running.type`

事件类型，固定为 `session.thread_status_running`

**id** `string`  |  事件 ID

`session.thread_status_running.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.thread_status_running.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`session.thread_status_running.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**agent_name** `string`  |  智能体名称

`session.thread_status_running.agent_name`

线程所属智能体名称

**session_thread_id** `string`  |  线程 ID

`session.thread_status_running.session_thread_id`

线程 ID

---

### session.thread_status_idle

> 线程处理完当前任务，进入空闲状态时触发

**type** `string`  |  事件类型

`session.thread_status_idle.type`

事件类型，固定为 `session.thread_status_idle`

**id** `string`  |  事件 ID

`session.thread_status_idle.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.thread_status_idle.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`session.thread_status_idle.turn_id`

本线程进入 `idle` 时结束的那一轮的 ID，形如 `turn_...`，作为历史分叉锚点。分叉时可用该值作为 `after_turn_id` 或 `before_turn_id`。

**agent_name** `string`  |  智能体名称

`session.thread_status_idle.agent_name`

线程所属智能体名称

**session_thread_id** `string`  |  线程 ID

`session.thread_status_idle.session_thread_id`

线程 ID

**stop_reason** `object`  |  停止原因

`session.thread_status_idle.stop_reason`

停止原因，支持多态类型

**正常结束** `object`

当前轮次正常结束，客户端可以发送下一条消息

**type** `string`  |  停止原因类型

`session.thread_status_idle.stop_reason.type`

**需要操作** `object`

需要用户操作

**type** `string`  |  停止原因类型

`session.thread_status_idle.stop_reason.type`

**event_ids** `string[]`  |  待处理事件 ID 列表

`session.thread_status_idle.stop_reason.event_ids`

待处理的工具调用事件 ID 列表。客户端处理对应操作后，将 ID 原样填入确认或结果事件

**重试耗尽** `object`

已用尽当前轮次重试次数，仅结束当前轮次；会话恢复为空闲状态后仍可继续发送输入

**type** `string`  |  停止原因类型

`session.thread_status_idle.stop_reason.type`

---

### session.thread_status_rescheduled

> 线程因临时错误进入自动恢复和重新调度过程时触发。Session 事件接口也会返回子线程的该状态通知

**type** `string`  |  事件类型

`session.thread_status_rescheduled.type`

事件类型，固定为 `session.thread_status_rescheduled`

**id** `string`  |  事件 ID

`session.thread_status_rescheduled.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.thread_status_rescheduled.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`session.thread_status_rescheduled.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**agent_name** `string`  |  智能体名称

`session.thread_status_rescheduled.agent_name`

线程所属智能体名称

**session_thread_id** `string`  |  线程 ID

`session.thread_status_rescheduled.session_thread_id`

线程 ID

---

### session.thread_status_terminated

> 线程被终止时触发。Session 事件接口也会返回子线程的该状态通知

**type** `string`  |  事件类型

`session.thread_status_terminated.type`

事件类型，固定为 `session.thread_status_terminated`

**id** `string`  |  事件 ID

`session.thread_status_terminated.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`session.thread_status_terminated.processed_at`

事件处理时间，采用 RFC 3339 格式

**agent_name** `string`  |  智能体名称

`session.thread_status_terminated.agent_name`

线程所属智能体名称

**session_thread_id** `string`  |  线程 ID

`session.thread_status_terminated.session_thread_id`

线程 ID

---

### span.model_request_start

> 开始调用大模型时触发，用于链路追踪

**type** `string`  |  事件类型

`span.model_request_start.type`

事件类型，固定为 `span.model_request_start`

**id** `string`  |  事件 ID

`span.model_request_start.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`span.model_request_start.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`span.model_request_start.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**session_thread_id** `string`  |  线程 ID

`span.model_request_start.session_thread_id`

模型调用所属线程 ID，多 Agent 会话中区分事件属于主线程还是子线程

---

### span.model_request_end

> 大模型调用完成时触发

**type** `string`  |  事件类型

`span.model_request_end.type`

事件类型，固定为 `span.model_request_end`

**id** `string`  |  事件 ID

`span.model_request_end.id`

事件唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  处理时间

`span.model_request_end.processed_at`

事件处理时间，采用 RFC 3339 格式

**turn_id** `string`  |  轮次 ID

`span.model_request_end.turn_id`

事件所属的轮次 ID，形如 `turn_...`。同一轮次内发出的事件共享同一个 `turn_id`。

**model_request_start_id** `string`  |  开始事件 ID

`span.model_request_end.model_request_start_id`

对应的模型请求开始事件 ID

**model_id** `string`  |  模型 ID

`span.model_request_end.model_id`

本次模型调用实际使用的模型或推理接入点 ID。旧事件可能省略该字段。

**model_usage** `object`  |  token 用量

`span.model_request_end.model_usage`

模型 token 用量统计

**cache_creation_input_tokens** `integer`  |  缓存写入 token

`span.model_request_end.model_usage.cache_creation_input_tokens`

本次请求写入提示词缓存的输入 token 数，已包含在 `input_tokens` 内；本次请求未写入缓存时返回 `0`

**cache_read_input_tokens** `integer`  |  缓存读取 token

`span.model_request_end.model_usage.cache_read_input_tokens`

本次请求从提示词缓存读取的输入 token 数，已包含在 `input_tokens` 内；本次请求未命中缓存时返回 `0`

**input_tokens** `integer`  |  输入 token

`span.model_request_end.model_usage.input_tokens`

本次模型请求的输入 token 总数，包含缓存读取和缓存写入的部分

**output_tokens** `integer`  |  输出 token

`span.model_request_end.model_usage.output_tokens`

本次模型请求的输出 token 总数

**speed** `string`  |  速度档位

`span.model_request_end.model_usage.speed`

推理速度档位。取值：`standard` / `fast`。

**is_error** `boolean`  |  是否错误

`span.model_request_end.is_error`

模型调用是否出错

**session_thread_id** `string`  |  线程 ID

`span.model_request_end.session_thread_id`

模型调用所属线程 ID，多 Agent 会话中区分事件属于主线程还是子线程

---

## 流式预览帧（SSE）

### event_start

> 通过 `event_deltas` 订阅 `agent.message` 或 `agent.thinking` 的增量预览后，服务端开始推送对应事件时触发

**type** `string`  |  帧类型

`event_start.type`

帧类型，固定为 `event_start`

**id** `string`  |  预览帧 ID

`event_start.id`

预览帧唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  生成时间

`event_start.processed_at`

预览帧生成时间，采用 RFC 3339 格式

**event** `object`  |  预览事件

`event_start.event`

被预览事件的类型和 ID

**回复消息预览** `object`

Agent 回复消息预览

**type** `string`  |  事件类型

`event_start.event.type`

事件类型，固定为 `agent.message`

**id** `string`  |  事件 ID

`event_start.event.id`

被预览事件的 ID

**思考内容预览** `object`

Agent 思考内容预览

**type** `string`  |  事件类型

`event_start.event.type`

事件类型，固定为 `agent.thinking`

**id** `string`  |  事件 ID

`event_start.event.id`

被预览事件的 ID

---

### event_delta

> 被订阅事件生成新的文本片段时触发，客户端按 `event_id` 和 `index` 累积内容

**type** `string`  |  帧类型

`event_delta.type`

帧类型，固定为 `event_delta`

**id** `string`  |  预览帧 ID

`event_delta.id`

预览帧唯一标识符，形如 `sevt-...`，由服务端生成

**processed_at** `string`  |  生成时间

`event_delta.processed_at`

预览帧生成时间，采用 RFC 3339 格式

**event_id** `string`  |  事件 ID

`event_delta.event_id`

被预览事件的 ID，与对应 `event_start.event.id` 及最终 buffered 事件的 `id` 一致

**delta** `object`  |  内容增量

`event_delta.delta`

当前内容增量

**type** `string`  |  增量类型

`event_delta.delta.type`

增量类型，固定为 `content_delta`

**content** `object`  |  文本片段

`event_delta.delta.content`

新增的文本片段

**type** `string`  |  内容类型

`event_delta.delta.content.type`

内容类型，固定为 `text`

**text** `string`  |  文本内容

`event_delta.delta.content.text`

文本内容

**index** `integer`  |  内容下标

`event_delta.delta.index`

文本片段在最终 `content[]` 数组中的下标

---

---

<a id="doc-2555948"></a>

## Sessions / 会话资源 / 添加会话资源

> 来源：[https://docs.volcengine.com/docs/82379/2555948?lang=zh](https://docs.volcengine.com/docs/82379/2555948?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/resources`

将 Files API 中的文件添加到已有会话的托管运行环境。当前仅支持 `file`，并以只读方式挂载。

添加成功后，请使用响应中的 `file_id` 查询或引用该文件。本接口仅适用于绑定托管运行环境的会话。

> **说明**

> 挂载后，智能体通过 `mount_path` 读取文件；未指定该字段时，路径为 `/mnt/session/uploads/<filename>`。若还需要将同一文件传入模型上下文，请在 `user.message` 的 `content[]` 中引用响应中的 `file_id`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/ark/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

填写要添加资源的会话 ID，形如 `sesn-...`。

### Body 参数

**file_id** `string` `必选`  |  文件 ID

要挂载到会话的文件 ID，通过 Files API 上传文件后获得。

> **说明**

> 文件不能超过 100 MiB。通过 Files API 上传文件时，`purpose` 必须为 `user_data` 或 `agent`；文件 ID 格式需匹配 `^[A-Za-z0-9_-]{1,128}$`。

**type** `string` `必选`  |  资源类型

要添加的资源类型，固定为 `file`，表示通过 Files API 上传的文件。

**mount_path** `string`  |  挂载路径

文件在托管运行环境中的路径。省略或传入空值时，使用文件上传时的原始文件名，最终路径为 `/mnt/session/uploads/<filename>`。

> **说明**

> 路径开头的 `/` 会自动移除。路径不得包含独立的 `..` 或 `.` 路径段，例如 `a/../b` 和 `a/./b` 均不合法；也不得包含反斜杠、连续的 `//` 或控制字符，且不能以 `/` 结尾。

## 响应参数

**access** `string`  |  访问模式

会话对文件的访问权限，固定为 `read_only`，表示智能体可以读取文件，但不能修改。

**type** `string`  |  资源类型

已挂载资源的类型，固定为 `file`，表示通过 Files API 上传的文件。

**created_at** `string`  |  创建时间

文件挂载到会话的时间，采用 RFC 3339 格式。

**file_id** `string`  |  文件 ID

当前可用的文件 ID。该值可能与请求中提交的 `file_id` 不同；后续查询和引用请以响应值为准。

**id** `string`  |  资源 ID

会话资源 ID，形如 `sesrsc-...`。

**mount_path** `string`  |  挂载路径

文件在托管运行环境中的完整挂载路径。

> **说明**

> 指定 `mount_path` 时，返回值由 `/mnt/session/uploads/` 与规范化后的请求路径组成。例如传入 `data/report.pdf` 时，返回 `/mnt/session/uploads/data/report.pdf`。未指定时，返回 `/mnt/session/uploads/<filename>`。

**updated_at** `string`  |  更新时间

会话资源信息最后更新的时间，采用 RFC 3339 格式。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"添加会话资源\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/resources\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d @- <<'EOF'\\n{\\n  \\\"type\\\": \\\"file\\\",\\n  \\\"file_id\\\": \\\"<FILE_ID>\\\",\\n  \\\"mount_path\\\": \\\"workspace/input.txt\\\"\\n}\\nEOF\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x20\\\",\\n  \\\"type\\\": \\\"file\\\",\\n  \\\"file_id\\\": \\\"<FILE_ID>\\\",\\n  \\\"mount_path\\\": \\\"/mnt/session/uploads/workspace/input.txt\\\",\\n  \\\"created_at\\\": \\\"2026-07-15T08:30:20.000Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:30:20.000Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"W1jlKXeJ\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import json\\nimport os\\nimport urllib.request\\n\\npayload = json.dumps(\\n    {\\n        \\\"type\\\": \\\"file\\\",\\n        \\\"file_id\\\": \\\"<FILE_ID>\\\",\\n        \\\"mount_path\\\": \\\"workspace/input.txt\\\",\\n    }\\n).encode()\\nreq = urllib.request.Request(\\n    \\\"https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/resources\\\",\\n    data=payload,\\n    method=\\\"POST\\\",\\n    headers={\\n        \\\"Authorization\\\": f\\\"Bearer {os.environ['ARK_API_KEY']}\\\",\\n        \\\"Content-Type\\\": \\\"application/json\\\",\\n    },\\n)\\n\\nwith urllib.request.urlopen(req) as resp:\\n    print(resp.read().decode())\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x20\\\",\\n  \\\"type\\\": \\\"file\\\",\\n  \\\"file_id\\\": \\\"<FILE_ID>\\\",\\n  \\\"mount_path\\\": \\\"/mnt/session/uploads/workspace/input.txt\\\",\\n  \\\"created_at\\\": \\\"2026-07-15T08:30:20.000Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:30:20.000Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"7uJuXHfI\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import okhttp3.MediaType;\\nimport okhttp3.OkHttpClient;\\nimport okhttp3.Request;\\nimport okhttp3.RequestBody;\\nimport okhttp3.Response;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        String body = \\\"{\\\\\\\"type\\\\\\\":\\\\\\\"file\\\\\\\",\\\"\\n                + \\\"\\\\\\\"file_id\\\\\\\":\\\\\\\"<FILE_ID>\\\\\\\",\\\"\\n                + \\\"\\\\\\\"mount_path\\\\\\\":\\\\\\\"workspace/input.txt\\\\\\\"}\\\";\\n        Request req = new Request.Builder()\\n                .url(\\\"https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/resources\\\")\\n                .addHeader(\\\"Authorization\\\", \\\"Bearer \\\" + System.getenv(\\\"ARK_API_KEY\\\"))\\n                .post(RequestBody.create(\\n                        MediaType.parse(\\\"application/json\\\"), body))\\n                .build();\\n        try (Response resp = new OkHttpClient().newCall(req).execute()) {\\n            String responseBody = resp.body() == null ? \\\"\\\" : resp.body().string();\\n            if (!resp.isSuccessful()) {\\n                throw new RuntimeException(\\n                        \\\"HTTP \\\" + resp.code() + \\\": \\\" + responseBody);\\n            }\\n            System.out.println(responseBody);\\n        }\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x20\\\",\\n  \\\"type\\\": \\\"file\\\",\\n  \\\"file_id\\\": \\\"<FILE_ID>\\\",\\n  \\\"mount_path\\\": \\\"/mnt/session/uploads/workspace/input.txt\\\",\\n  \\\"created_at\\\": \\\"2026-07-15T08:30:20.000Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:30:20.000Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"pduhrhjf\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"bytes\\\"\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"io\\\"\\n\\t\\\"net/http\\\"\\n\\t\\\"os\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n\\tbody := []byte(`{\\n  \\\"type\\\": \\\"file\\\",\\n  \\\"file_id\\\": \\\"<FILE_ID>\\\",\\n  \\\"mount_path\\\": \\\"workspace/input.txt\\\"\\n}`)\\n\\treq, err := http.NewRequestWithContext(\\n\\t\\tctx,\\n\\t\\thttp.MethodPost,\\n\\t\\t\\\"https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/resources\\\",\\n\\t\\tbytes.NewReader(body),\\n\\t)\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\treq.Header.Set(\\\"Authorization\\\", \\\"Bearer \\\"+os.Getenv(\\\"ARK_API_KEY\\\"))\\n\\treq.Header.Set(\\\"Content-Type\\\", \\\"application/json\\\")\\n\\n\\tresp, err := http.DefaultClient.Do(req)\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tdefer resp.Body.Close()\\n\\tif resp.StatusCode/100 != 2 {\\n\\t\\terrorBody, _ := io.ReadAll(resp.Body)\\n\\t\\tpanic(fmt.Sprintf(\\\"HTTP %d: %s\\\", resp.StatusCode, errorBody))\\n\\t}\\n\\tif _, err := io.Copy(os.Stdout, resp.Body); err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println()\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x20\\\",\\n  \\\"type\\\": \\\"file\\\",\\n  \\\"file_id\\\": \\\"<FILE_ID>\\\",\\n  \\\"mount_path\\\": \\\"/mnt/session/uploads/workspace/input.txt\\\",\\n  \\\"created_at\\\": \\\"2026-07-15T08:30:20.000Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:30:20.000Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"5WJRV6Si\"}],\"key\":\"6H3zFs3U\"}]}"} />);
```

---

<a id="doc-2555950"></a>

## Sessions / 会话资源 / 查询会话资源列表

> 来源：[https://docs.volcengine.com/docs/82379/2555950?lang=zh](https://docs.volcengine.com/docs/82379/2555950?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/resources`

分页查询指定会话已挂载的资源列表。首次请求省略 `after`；响应返回 `next_page` 时，将该值原样传入下一次请求的 `after`。`has_more` 为 `false` 时表示已到最后一页。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

会话 ID，格式为 `sesn-` 开头的字符串

### Query 参数

> 在 URL Query String 中传入。

**after** `string`  |  下一页标识

用于继续查询下一页。首次请求省略；后续请求将上一次响应的 `next_page` 原样传入，不要解析、生成或修改该值。

**limit** `integer` `默认值 1000`  |  每页数量

指定单页返回的会话资源数量。

**取值范围**：`[1, 1000]`

## 响应参数

**data** `object[]`  |  资源列表

指定会话当前挂载的资源列表。

文件资源 `object`

通过 Files API 上传并挂载到会话的文件。

**created_at** `string`  |  挂载时间

`data.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`data.id`

会话资源 ID。

**type** `string`  |  资源类型

`data.type`

资源类型，固定为 `file`。

**updated_at** `string`  |  更新时间

`data.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`data.access`

文件访问权限，固定为 `read_only`。

**file_id** `string`  |  文件 ID

`data.file_id`

当前可用的文件 ID。

**mount_path** `string`  |  挂载路径

`data.mount_path`

文件在会话运行环境中的完整挂载路径。

记忆库资源 `object`

挂载到会话的记忆库。

**created_at** `string`  |  挂载时间

`data.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`data.id`

会话资源 ID。

**type** `string`  |  资源类型

`data.type`

资源类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

`data.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`data.access`

会话对记忆库的访问权限。

* `read_only`：智能体只能读取记忆库。

* `read_write`：智能体可以读取和修改记忆库。

**instructions** `string`  |  使用指导

`data.instructions`

会话当前用于该记忆库的使用指导。

**memory_store_id** `string`  |  记忆库 ID

`data.memory_store_id`

挂载到会话的记忆库 ID。

TOS 资源 `object`

挂载到会话的 TOS 对象目录。

**created_at** `string`  |  挂载时间

`data.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`data.id`

会话资源 ID。

**type** `string`  |  资源类型

`data.type`

资源类型，固定为 `tos`。

**updated_at** `string`  |  更新时间

`data.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`data.access`

会话对 TOS 目录的访问权限。可选值：`read_only`、`read_write`。

**mount_path** `string`  |  挂载路径

`data.mount_path`

TOS 目录在会话运行环境中的挂载路径。创建会话时未指定挂载路径，则不返回该字段。

**tos_bucket** `string`  |  TOS 存储桶

`data.tos_bucket`

TOS 挂载源所在的存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`data.tos_key`

TOS 中已挂载目录的对象前缀。

**tos_region** `string`  |  TOS 地域

`data.tos_region`

TOS 挂载源所在地域的 Region ID。

**has_more** `boolean`  |  是否有下一页

是否还有下一页。为 `true` 时，使用 `next_page` 继续查询；为 `false` 时表示已到最后一页。

**next_page** `string`  |  下一页标识

服务端返回的下一页标识。仅 `has_more` 为 `true` 时返回；客户端将该值原样传入下一次请求的 `after`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询会话资源列表\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/resources\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x20\\\",\\n      \\\"type\\\": \\\"memory_store\\\",\\n      \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n      \\\"access\\\": \\\"read_only\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:20.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:20.000Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x21\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"file_id\\\": \\\"<FILE_ID>\\\",\\n      \\\"mount_path\\\": \\\"/mnt/session/uploads/<FILE_NAME>\\\",\\n      \\\"access\\\": \\\"read_only\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:22.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:22.000Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"fpaGtBOA\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\npage = client.sessions.resources.list(\\\"<SESSION_ID>\\\")\\nprint(page)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x20\\\",\\n      \\\"type\\\": \\\"memory_store\\\",\\n      \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n      \\\"access\\\": \\\"read_only\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:20.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:20.000Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x21\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"file_id\\\": \\\"<FILE_ID>\\\",\\n      \\\"mount_path\\\": \\\"/mnt/session/uploads/<FILE_NAME>\\\",\\n      \\\"access\\\": \\\"read_only\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:22.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:22.000Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"lFEriTmR\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.session.ListSessionResourcesResponse;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        ListSessionResourcesResponse page = service.listSessionResources(\\\"<SESSION_ID>\\\");\\n        System.out.println(page);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x20\\\",\\n      \\\"type\\\": \\\"memory_store\\\",\\n      \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n      \\\"access\\\": \\\"read_only\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:20.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:20.000Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x21\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"file_id\\\": \\\"<FILE_ID>\\\",\\n      \\\"mount_path\\\": \\\"/mnt/session/uploads/<FILE_NAME>\\\",\\n      \\\"access\\\": \\\"read_only\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:22.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:22.000Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"LvvxMQje\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresp, err := client.ListSessionResources(ctx, \\\"<SESSION_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(resp)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x20\\\",\\n      \\\"type\\\": \\\"memory_store\\\",\\n      \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n      \\\"access\\\": \\\"read_only\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:20.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:20.000Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"sesrsc-01hx3z9r0w8n3p5q6s7t8v9x21\\\",\\n      \\\"type\\\": \\\"file\\\",\\n      \\\"file_id\\\": \\\"<FILE_ID>\\\",\\n      \\\"mount_path\\\": \\\"/mnt/session/uploads/<FILE_NAME>\\\",\\n      \\\"access\\\": \\\"read_only\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:22.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:22.000Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"H94m29MB\"}],\"key\":\"IuY1uUTf\"}]}"} />);
```

---

<a id="doc-2555952"></a>

## Sessions / 会话资源 / 查询会话资源

> 来源：[https://docs.volcengine.com/docs/82379/2555952?lang=zh](https://docs.volcengine.com/docs/82379/2555952?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/resources/{resource_id}`

按 `session_id` 和 `resource_id` 查询单个已挂载资源。响应字段随 `type` 变化；`file` 资源的后续引用请以查询返回的 `file_id` 为准。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**resource_id** `string` `必选`  |  资源 ID

会话资源 ID，形如 `sesrsc-...`，可从添加资源或资源列表响应的 `id` 字段获得

**session_id** `string` `必选`  |  会话 ID

填写资源所属的会话 ID，形如 `sesn-...`

## 响应参数

**created_at** `string`  |  挂载时间

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

会话资源 ID。

**type** `string`  |  资源类型

资源类型，用于确定返回哪些类型专属字段。可选值：`file`、`memory_store`、`tos`。

**updated_at** `string`  |  更新时间

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

资源访问权限。`file` 固定为 `read_only`；其他资源返回对应的挂载配置。取值：`read_only` / `read_write`。

**file_id** `string`  |  文件 ID

当 `type` 为 `file` 时返回，表示当前可用的文件 ID。

**instructions** `string`  |  使用指导

当 `type` 为 `memory_store` 时返回，表示会话当前用于该记忆库的使用指导。

**memory_store_id** `string`  |  记忆库 ID

当 `type` 为 `memory_store` 时返回，表示挂载到会话的记忆库 ID。

**mount_path** `string`  |  挂载路径

当 `type` 为 `file` 或 `tos` 时返回，表示资源在会话运行环境中的挂载路径。创建会话时未指定 TOS 挂载路径，则不返回该字段。

**tos_bucket** `string`  |  TOS 存储桶

当 `type` 为 `tos` 时返回，表示挂载源所在的 TOS 存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

当 `type` 为 `tos` 时返回，表示 TOS 中已挂载目录的对象前缀。

**tos_region** `string`  |  TOS 地域

当 `type` 为 `tos` 时返回，表示挂载源所在地域的 Region ID。

---

<a id="doc-2555953"></a>

## Sessions / 会话线程 / 查询线程列表

> 来源：[https://docs.volcengine.com/docs/82379/2555953?lang=zh](https://docs.volcengine.com/docs/82379/2555953?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/threads`

分页查询指定会话下的主线程和子线程。会话开始执行后才会有主线程；智能体每委派一个子任务，就会新增一个子线程。

主线程排在最前，子线程按创建时间正序返回。

> **说明**

* > 新建会话在尚未开始处理任何事件时，线程列表可能为空。

* > 支持动态 Subagent 的会话会返回平台记录的线程信息。历史会话没有单独的线程记录，接口会根据已有事件还原出线程列表和状态。

* > 本接口仅支持 `limit` 和 `page` 分页，不支持按状态、智能体或父线程筛选，也不支持反转排序。单次最多返回 1000 条。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

会话 ID，形如 `sesn-...`

### Query 参数

> 在 URL Query String 中传入。

**limit** `integer` `默认值 1000`  |  每页线程数

每页返回的线程数量，有效取值范围为 0～1000。

> **说明**

> 省略 `limit` 或传入 0 时，按 1000 处理；传入大于 1000 的整数时，按 1000 处理。负数或无法解析为整数的值会返回参数错误。

**最小值**：`0`

**page** `string`  |  下一页标识

下一页标识。请将上一页响应中的 `next_page` 原样传入；不传则从第一页开始

## 响应参数

**data** `object[]`  |  线程列表

线程列表。新建会话在尚未开始处理任何事件时可能返回空数组；首次执行开始后才会返回主线程

**agent_name** `string`  |  智能体名称

`data.agent_name`

线程关联的智能体名称

**created_at** `string`  |  创建时间

`data.created_at`

线程创建时间，采用 RFC 3339 格式。历史会话中，该值表示首次观察到线程的时间。

**id** `string`  |  线程 ID

`data.id`

线程唯一标识符，形如 `sthr-...`

**parent_thread_id** `string / null`  |  父线程 ID

`data.parent_thread_id`

子线程的父线程 ID；主线程不返回该字段。

**session_id** `string`  |  会话 ID

`data.session_id`

所属会话 ID，形如 `sesn-...`

**status** `string`  |  线程状态

`data.status`

线程状态：

可继续处理的状态：

* `running`：智能体正在处理当前工作

* `idle`：当前工作已暂停或结束，可以继续向该线程派发任务

重试或终态：

* `rescheduling`：正在从临时错误中自动恢复

* `archived`：会话归档后，其子线程进入该状态；不能再接收任务，但仍可查询

* `terminated`：线程已终止，不能再接收任何输入；历史协作模式的会话按事件还原线程时会出现该状态

* `unknown`：当前事件不足以确定线程状态，需要结合线程事件继续排查

不提供单独归档或删除线程的公开 API；`archived`、`terminated` 或 `unknown` 线程仍可能出现在列表中。

**type** `string`  |  对象类型

`data.type`

对象类型，固定为 `session_thread`

**updated_at** `string`  |  更新时间

`data.updated_at`

线程信息最近更新时间，采用 RFC 3339 格式。

**stats** `object`  |  线程时长统计

`data.stats`

Thread 的运行时长统计。

**active_seconds** `number`  |  活跃时长

`data.stats.active_seconds`

Thread 实际处于运行状态的累计秒数。每次 Thread 从 `running` 回到 `idle` 或 `terminated`，系统才把这次运行的时长累加进去；Thread 当前还在运行的时间暂不计入。

**duration_seconds** `number`  |  总时长

`data.stats.duration_seconds`

Thread 从创建到当前或终止时的总时长，单位为秒。

**startup_seconds** `number`  |  启动时长

`data.stats.startup_seconds`

会话主线程从创建到首次进入 `running` 的准备时长，单位为秒；子 Agent 线程返回 0。

**usage** `object`  |  线程用量

`data.usage`

Thread 累计的模型和服务端工具用量。

**active_seconds** `number`  |  活跃时长

`data.usage.active_seconds`

Thread 实际处于运行状态的累计秒数。每次 Thread 从 `running` 回到 `idle` 或 `terminated`，系统才把这次运行的时长累加进去；Thread 当前还在运行的时间暂不计入。

**cache_read_input_tokens** `integer`  |  缓存读取 token 数

`data.usage.cache_read_input_tokens`

Thread 累计从缓存读取的输入 token 数。

**input_tokens** `integer`  |  输入 token 数

`data.usage.input_tokens`

Thread 累计消耗的输入 token 数。

**output_tokens** `integer`  |  输出 token 数

`data.usage.output_tokens`

Thread 累计生成的输出 token 数。

**server_tool_use** `object`  |  服务端工具用量

`data.usage.server_tool_use`

Thread 累计调用服务端工具的次数。

**general_search_requests** `integer`  |  通用搜索次数

`data.usage.server_tool_use.general_search_requests`

`general_search` 工具调用次数。

**visual_search_requests** `integer`  |  视觉搜索次数

`data.usage.server_tool_use.visual_search_requests`

`visual_search` 工具调用次数。

**web_fetch_requests** `integer`  |  网页读取次数

`data.usage.server_tool_use.web_fetch_requests`

`web_fetch` 工具调用次数。

**web_search_requests** `integer`  |  网页搜索次数

`data.usage.server_tool_use.web_search_requests`

`web_search` 工具调用次数。

**next_page** `string`  |  下一页标识

下一页标识。若为空或字段不返回，表示已到最后一页

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询线程列表\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/threads?limit=100\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x0z\\\",\\n      \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n      \\\"type\\\": \\\"session_thread\\\",\\n      \\\"status\\\": \\\"idle\\\",\\n      \\\"agent_name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"parent_thread_id\\\": null,\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:14.900Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:19.220Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x22\\\",\\n      \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n      \\\"type\\\": \\\"session_thread\\\",\\n      \\\"status\\\": \\\"running\\\",\\n      \\\"agent_name\\\": \\\"<AGENT_NAME>-sub\\\",\\n      \\\"parent_thread_id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x0z\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:31:04.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:31:04.000Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"5uAG2jba\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\npage = client.sessions.threads.list(\\\"<SESSION_ID>\\\", limit=100)\\nprint(page)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x0z\\\",\\n      \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n      \\\"type\\\": \\\"session_thread\\\",\\n      \\\"status\\\": \\\"idle\\\",\\n      \\\"agent_name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"parent_thread_id\\\": null,\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:14.900Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:19.220Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x22\\\",\\n      \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n      \\\"type\\\": \\\"session_thread\\\",\\n      \\\"status\\\": \\\"running\\\",\\n      \\\"agent_name\\\": \\\"<AGENT_NAME>-sub\\\",\\n      \\\"parent_thread_id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x0z\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:31:04.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:31:04.000Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"R3hL3xYZ\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.session.ListSessionThreadsResponse;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        ListSessionThreadsResponse page = service.listSessionThreads(\\\"<SESSION_ID>\\\", 100, null);\\n        System.out.println(page);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x0z\\\",\\n      \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n      \\\"type\\\": \\\"session_thread\\\",\\n      \\\"status\\\": \\\"idle\\\",\\n      \\\"agent_name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"parent_thread_id\\\": null,\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:14.900Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:19.220Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x22\\\",\\n      \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n      \\\"type\\\": \\\"session_thread\\\",\\n      \\\"status\\\": \\\"running\\\",\\n      \\\"agent_name\\\": \\\"<AGENT_NAME>-sub\\\",\\n      \\\"parent_thread_id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x0z\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:31:04.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:31:04.000Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"BaaEUBow\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tsessionmodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/session\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresp, err := client.ListSessionThreads(ctx, \\\"<SESSION_ID>\\\", &sessionmodel.SessionThreadsListParams{\\n\\t\\tLimit: sessionmodel.NewOptInt32(100),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(resp)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x0z\\\",\\n      \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n      \\\"type\\\": \\\"session_thread\\\",\\n      \\\"status\\\": \\\"idle\\\",\\n      \\\"agent_name\\\": \\\"<AGENT_NAME>\\\",\\n      \\\"parent_thread_id\\\": null,\\n      \\\"created_at\\\": \\\"2026-07-15T08:30:14.900Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:30:19.220Z\\\"\\n    },\\n    {\\n      \\\"id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x22\\\",\\n      \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n      \\\"type\\\": \\\"session_thread\\\",\\n      \\\"status\\\": \\\"running\\\",\\n      \\\"agent_name\\\": \\\"<AGENT_NAME>-sub\\\",\\n      \\\"parent_thread_id\\\": \\\"sthr-01hx3z9r0w8n3p5q6s7t8v9x0z\\\",\\n      \\\"created_at\\\": \\\"2026-07-15T08:31:04.000Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T08:31:04.000Z\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"bFUsL6ns\"}],\"key\":\"ygQa8lqh\"}]}"} />);
```

---

<a id="doc-2555954"></a>

## Sessions / 会话线程 / 查询线程详情

> 来源：[https://docs.volcengine.com/docs/82379/2555954?lang=zh](https://docs.volcengine.com/docs/82379/2555954?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/threads/{thread_id}`

查询指定线程的当前状态、关联智能体和主子关系。已知 `thread_id` 时使用本接口。

查看全部线程请使用 [查询线程列表](https://ark.volcengine.com/region:cn-beijing/docs/list-threads-api)；排查执行过程请使用 [获取线程事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-thread-events-api) 。

> **说明**

> 支持动态 Subagent 的会话会返回平台记录的线程信息。历史会话没有单独的线程记录，接口会根据已有事件还原出线程列表和状态。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

会话 ID，形如 `sesn-...`

**thread_id** `string` `必选`  |  线程 ID

线程 ID，形如 `sthr-...`

## 响应参数

**agent_name** `string`  |  智能体名称

线程关联的智能体名称

**created_at** `string`  |  创建时间

服务端创建线程的时间，格式为 RFC 3339。对于历史会话，该字段表示平台首次从已有事件中识别出该线程的时间。

**id** `string`  |  线程 ID

线程唯一标识符，形如 `sthr-...`

**parent_thread_id** `string / null`  |  父线程 ID

子线程的父线程 ID；主线程不返回该字段。

**session_id** `string`  |  会话 ID

所属会话 ID，形如 `sesn-...`

**status** `string`  |  线程状态

线程状态：

可继续处理的状态：

* `running`：智能体正在处理当前工作

* `idle`：当前工作已暂停或结束，可以继续向该线程派发任务

重试或终态：

* `rescheduling`：正在从临时错误中自动恢复

* `archived`：会话归档后，其子线程进入该状态；不能再接收任务，但仍可查询

* `terminated`：线程已终止，不能再接收任何输入；历史协作模式的会话按事件还原线程时会出现该状态

* `unknown`：当前事件不足以确定线程状态，需要结合线程事件继续排查

**type** `string`  |  对象类型

对象类型，固定为 `session_thread`

**updated_at** `string`  |  更新时间

线程信息最近更新时间，采用 RFC 3339 格式。

**stats** `object`  |  线程时长统计

Thread 的运行时长统计。

**active_seconds** `number`  |  活跃时长

`stats.active_seconds`

Thread 实际处于运行状态的累计秒数。每次 Thread 从 `running` 回到 `idle` 或 `terminated`，系统才把这次运行的时长累加进去；Thread 当前还在运行的时间暂不计入。

**duration_seconds** `number`  |  总时长

`stats.duration_seconds`

Thread 从创建到当前或终止时的总时长，单位为秒。

**startup_seconds** `number`  |  启动时长

`stats.startup_seconds`

会话主线程从创建到首次进入 `running` 的准备时长，单位为秒；子 Agent 线程返回 0。

**usage** `object`  |  线程用量

Thread 累计的模型和服务端工具用量。

**active_seconds** `number`  |  活跃时长

`usage.active_seconds`

Thread 实际处于运行状态的累计秒数。每次 Thread 从 `running` 回到 `idle` 或 `terminated`，系统才把这次运行的时长累加进去；Thread 当前还在运行的时间暂不计入。

**cache_read_input_tokens** `integer`  |  缓存读取 token 数

`usage.cache_read_input_tokens`

Thread 累计从提示词缓存读取的输入 token 数。

**input_tokens** `integer`  |  输入 token 数

`usage.input_tokens`

Thread 内所有模型请求累计消耗的输入 token 总数。

**output_tokens** `integer`  |  输出 token 数

`usage.output_tokens`

Thread 内所有模型请求累计生成的输出 token 总数。

**server_tool_use** `object`  |  服务端工具用量

`usage.server_tool_use`

Thread 累计调用服务端工具的次数。

**general_search_requests** `integer`  |  通用搜索次数

`usage.server_tool_use.general_search_requests`

服务端执行通用搜索的累计请求次数。

**visual_search_requests** `integer`  |  视觉搜索次数

`usage.server_tool_use.visual_search_requests`

服务端执行视觉搜索的累计请求次数。

**web_fetch_requests** `integer`  |  网页读取次数

`usage.server_tool_use.web_fetch_requests`

`web_fetch` 工具调用次数。

**web_search_requests** `integer`  |  网页搜索次数

`usage.server_tool_use.web_search_requests`

`web_search` 工具调用次数。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询会话线程详情\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/threads/<THREAD_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<THREAD_ID>\\\",\\n  \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n  \\\"status\\\": \\\"idle\\\",\\n  \\\"agent_name\\\": \\\"<AGENT_NAME>\\\",\\n  \\\"parent_thread_id\\\": null,\\n  \\\"stats\\\": {\\n    \\\"active_seconds\\\": 68.206,\\n    \\\"duration_seconds\\\": 125.431,\\n    \\\"startup_seconds\\\": 2.75\\n  },\\n  \\\"usage\\\": {\\n    \\\"active_seconds\\\": 68.206,\\n    \\\"cache_read_input_tokens\\\": 126210,\\n    \\\"input_tokens\\\": 126232,\\n    \\\"output_tokens\\\": 2373,\\n    \\\"server_tool_use\\\": {\\n      \\\"web_fetch_requests\\\": 0,\\n      \\\"web_search_requests\\\": 2,\\n      \\\"general_search_requests\\\": 1,\\n      \\\"visual_search_requests\\\": 0\\n    }\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:30:14.900Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:30:19.220Z\\\",\\n  \\\"type\\\": \\\"session_thread\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"Qhca0lTx\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nthread = client.sessions.threads.retrieve(\\\"<SESSION_ID>\\\", \\\"<THREAD_ID>\\\")\\nprint(thread)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<THREAD_ID>\\\",\\n  \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n  \\\"status\\\": \\\"idle\\\",\\n  \\\"agent_name\\\": \\\"<AGENT_NAME>\\\",\\n  \\\"parent_thread_id\\\": null,\\n  \\\"stats\\\": {\\n    \\\"active_seconds\\\": 68.206,\\n    \\\"duration_seconds\\\": 125.431,\\n    \\\"startup_seconds\\\": 2.75\\n  },\\n  \\\"usage\\\": {\\n    \\\"active_seconds\\\": 68.206,\\n    \\\"cache_read_input_tokens\\\": 126210,\\n    \\\"input_tokens\\\": 126232,\\n    \\\"output_tokens\\\": 2373,\\n    \\\"server_tool_use\\\": {\\n      \\\"web_fetch_requests\\\": 0,\\n      \\\"web_search_requests\\\": 2,\\n      \\\"general_search_requests\\\": 1,\\n      \\\"visual_search_requests\\\": 0\\n    }\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:30:14.900Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:30:19.220Z\\\",\\n  \\\"type\\\": \\\"session_thread\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"BJIcLbsA\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.session.SessionThread;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        SessionThread thread = service.getSessionThread(\\\"<SESSION_ID>\\\", \\\"<THREAD_ID>\\\");\\n        System.out.println(thread);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<THREAD_ID>\\\",\\n  \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n  \\\"status\\\": \\\"idle\\\",\\n  \\\"agent_name\\\": \\\"<AGENT_NAME>\\\",\\n  \\\"parent_thread_id\\\": null,\\n  \\\"stats\\\": {\\n    \\\"active_seconds\\\": 68.206,\\n    \\\"duration_seconds\\\": 125.431,\\n    \\\"startup_seconds\\\": 2.75\\n  },\\n  \\\"usage\\\": {\\n    \\\"active_seconds\\\": 68.206,\\n    \\\"cache_read_input_tokens\\\": 126210,\\n    \\\"input_tokens\\\": 126232,\\n    \\\"output_tokens\\\": 2373,\\n    \\\"server_tool_use\\\": {\\n      \\\"web_fetch_requests\\\": 0,\\n      \\\"web_search_requests\\\": 2,\\n      \\\"general_search_requests\\\": 1,\\n      \\\"visual_search_requests\\\": 0\\n    }\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:30:14.900Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:30:19.220Z\\\",\\n  \\\"type\\\": \\\"session_thread\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"gxiysS0I\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tt, err := client.GetSessionThread(ctx, \\\"<SESSION_ID>\\\", \\\"<THREAD_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(t)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<THREAD_ID>\\\",\\n  \\\"session_id\\\": \\\"<SESSION_ID>\\\",\\n  \\\"status\\\": \\\"idle\\\",\\n  \\\"agent_name\\\": \\\"<AGENT_NAME>\\\",\\n  \\\"parent_thread_id\\\": null,\\n  \\\"stats\\\": {\\n    \\\"active_seconds\\\": 68.206,\\n    \\\"duration_seconds\\\": 125.431,\\n    \\\"startup_seconds\\\": 2.75\\n  },\\n  \\\"usage\\\": {\\n    \\\"active_seconds\\\": 68.206,\\n    \\\"cache_read_input_tokens\\\": 126210,\\n    \\\"input_tokens\\\": 126232,\\n    \\\"output_tokens\\\": 2373,\\n    \\\"server_tool_use\\\": {\\n      \\\"web_fetch_requests\\\": 0,\\n      \\\"web_search_requests\\\": 2,\\n      \\\"general_search_requests\\\": 1,\\n      \\\"visual_search_requests\\\": 0\\n    }\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:30:14.900Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:30:19.220Z\\\",\\n  \\\"type\\\": \\\"session_thread\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"1hfdDrRg\"}],\"key\":\"uuDqPuny\"}]}"} />);
```

---

<a id="doc-2555955"></a>

## Sessions / 会话线程 / 查询线程事件列表

> 来源：[https://docs.volcengine.com/docs/82379/2555955?lang=zh](https://docs.volcengine.com/docs/82379/2555955?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/threads/{thread_id}/events`

分页查询指定线程中已经产生的消息、工具调用和状态事件。查询会话主线程中的事件时，请使用 [获取会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api)；实时接收指定线程的事件时，请使用 [流式获取线程事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-thread-events-api)。返回字段随事件类型变化，详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

会话 ID，格式为 `sesn-` 开头的字符串

**thread_id** `string` `必选`  |  线程 ID

线程 ID，形如 `sthr-xxxxx`。

### Query 参数

> 在 URL Query String 中传入。

**created_at[gt]**  `string`  |  起始时间（不含）

按事件到达方舟服务端的时间（`created_at`）筛选，返回大于该值的事件，不含边界。采用 RFC 3339 格式

**created_at[gte]**  `string`  |  起始时间（含）

按事件到达方舟服务端的时间（`created_at`）筛选，返回大于等于该值的事件，含边界。采用 RFC 3339 格式

**created_at[lt]**  `string`  |  结束时间（不含）

按事件到达方舟服务端的时间（`created_at`）筛选，返回小于该值的事件，不含边界。采用 RFC 3339 格式

**created_at[lte]**  `string`  |  结束时间（含）

按事件到达方舟服务端的时间（`created_at`）筛选，返回小于等于该值的事件，含边界。采用 RFC 3339 格式

**limit** `integer` `默认值 50`  |  每页事件数

每页返回的事件数量。

> **说明**

> `limit` 为 0 时按默认值 50 处理；大于 200 时按 200 处理。负数或无法解析为整数的值会返回参数错误。

**取值范围**：`[0, 200]`

**order** `string` `默认值 asc`  |  排序方向

事件排序方向。

> **说明**

> `desc` 表示倒序；省略、传入 `asc` 或其他值时均按正序返回。

**page** `string`  |  下一页标识

下一页标识。请将上一页返回的 `next_page` 原样传入；不传则从第一页开始

**types** `string[]`  |  事件类型筛选

按事件类型筛选，可重复传入，例如 `types=user.message&types=agent.message`。支持的取值请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

## 响应参数

**data** `object[]`  |  事件列表

指定线程的事件列表，用于查询子智能体线程内部的消息和工具调用。

每个事件对象包含 `id`、`type`、`processed_at` 以及随 `type` 变化的业务字段。

* **查询主线程事件**：请使用 [获取会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api)。

* **查看完整字段结构**：请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

**id** `string`  |  事件 ID

`data.id`

事件唯一标识符，形如 `sevt-...`

**processed_at** `string`  |  处理时间

`data.processed_at`

事件处理时间，采用 RFC 3339 格式

**type** `string`  |  事件类型

`data.type`

事件类型（如 `user.message`、`agent.message`、`session.status_idle` 等）

**next_page** `string`  |  下一页标识

下一页标识，请原样传入下一次请求的 `page` 参数；无更多数据时不返回该字段

---

<a id="doc-2555956"></a>

## Sessions / 会话线程 / 流式获取线程事件

> 来源：[https://docs.volcengine.com/docs/82379/2555956?lang=zh](https://docs.volcengine.com/docs/82379/2555956?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/threads/{thread_id}/stream`

通过 SSE（Server\-Sent Events）协议订阅指定线程视角的实时事件。订阅主线程时，可能同时收到子线程的创建、状态变化和需要主线程处理的工具请求通知。所有事件的结构定义详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2) 。

> **说明**

* > 本接口不支持断线续传。连接中断后，可通过 [获取线程事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-thread-events-api) 查询中断期间产生的事件，再重新建立流式连接。

* > 连接建立后先收到 `: ready`，随后约每 15 秒收到 `: heartbeat`。服务实例退出前可能发送 `: server draining, reconnect`，收到后应重新连接。客户端应忽略这些 SSE 注释行，并将读取超时设置为至少两个心跳周期。

* > 服务端通过 `data:` 行发送事件 JSON，可以省略显式 `event:` 行。线程进入 `idle` 不会自动关闭连接；客户端不再监听时需要主动断开。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  会话 ID

会话 ID，形如 `sesn-...`

**thread_id** `string` `必选`  |  线程 ID

线程 ID，以 `sthr-` 开头

### Query 参数

> 在 URL Query String 中传入。

**event_deltas** `array`  |  流式预览事件类型

指定希望以 `event_start` 和 `event_delta` 预览的事件类型。当前支持 `agent.message` 和 `agent.thinking`；未提供时不返回预览帧

> **说明**

> 多值可重复传入（`?event_deltas=agent.message&event_deltas=agent.thinking`）或使用逗号分隔（`?event_deltas=agent.message,agent.thinking`）。未识别的值会被忽略。

## 响应参数

### SSE 流式响应，每个事件为一个 SessionEvent 对象，仅包含当前线程相关事件

**data** `string`  |  事件 JSON 数据

服务端通过 `data:` 行返回事件 JSON。SSE 响应中可能没有 `event:` 行；这种情况下，客户端仍可按默认的 `message` 事件读取 `data:` 内容。

JSON 中的 `type` 字段表示具体的业务事件类型。

完整事件的公共字段包括 `id`、`type` 和 `processed_at`。`session_thread_id` 仅在对应事件结构中明确列出时返回，其他字段随 `type` 不同。

**event** `string`  |  SSE 事件类型

SSE 事件类型固定为 `message`。服务端不显式返回 `event:` 行时，SSE 客户端使用该默认值；业务事件类型从 `data.type` 读取

---

<a id="doc-2856978"></a>

## Sessions / 分叉会话

> 来源：[https://docs.volcengine.com/docs/82379/2856978?lang=zh](https://docs.volcengine.com/docs/82379/2856978?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/fork`

从已有会话的已完成主线程轮次创建新的 Session，源会话保持不变。可指定继承历史到哪个轮次，并在新 Session 中使用不同的标题、标签、环境或独立沙箱实例。

根据目标选择接口：

* 需要从已有会话派生新会话时，使用本接口。

* **创建全新会话并更换绑定资源**：使用 [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api)。

* **保留同一会话并刷新配置**：使用 [升级会话](https://ark.volcengine.com/region:cn-beijing/docs/upgrade-session-api)。

> **说明**

* > 跨实例分叉仅支持普通 Loop 模式。目标沙箱实例须与源会话同账号、同项目且可用。

* > 分叉只继承消息历史，使用目标自身的冻结配置和磁盘，不复制源磁盘或进程。

* > 独立实例会话不可指定 `environment` 或 `environment_id`；普通会话不可指定 `sandbox`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**session_id** `string` `必选`  |  源会话 ID

源会话 ID，形如 `sesn-...`。

### Body 参数

**after_turn_id** `string`  |  起始轮次（不含）

包含此轮次之后的所有历史。与 `before_turn_id` 互斥；两者均省略时使用源会话的最近完成轮次。

**agent** `object`  |  智能体配置覆写

新会话的智能体配置覆写，仅支持覆盖模型运行参数。省略时沿用源会话生效的 Agent 快照。

传入时，`id` 必须是源会话的 Agent；`version` 省略或等于源会话 Agent 快照的版本。除 `model` 外传入其它覆写字段会返回 400 `InvalidParameter`。

> **说明**

> 仅支持覆盖模型配置。传入 `system`、`tools`、`mcp_servers`、`skills` 或 `multiagent` 会返回 400 `InvalidParameter`。

**id** `string` `必选`  |  智能体 ID

`agent.id`

源会话的智能体 ID。缺失或为空时返回 400 `MissingParameter`。

**type** `string` `必选`  |  覆写类型

`agent.type`

覆写类型，固定为 `agent_with_overrides`

**model** `object`  |  模型运行参数覆写

`agent.model`

仅对分叉会话生效的模型配置。省略子字段时沿用源会话的对应配置。

**id** `string`  |  模型 ID 覆写

`agent.model.id`

分叉会话使用的模型 ID。省略时沿用源会话的模型；指定时仅影响分叉会话，不修改源会话或基础智能体。

模型必须已在当前项目中开通，并支持用于智能体。模型 ID 无效或不支持用于智能体时返回 HTTP 400；模型未开通时返回 HTTP 403 `ModelNotOpen`。

**reasoning_effort** `string`  |  推理投入档位

`agent.model.reasoning_effort`

推理投入档位。省略时沿用源会话的配置；传空字符串时使用当前模型的默认配置。

传入不支持的取值时返回 400 `InvalidParameter`。各模型支持的取值和默认值，请参见 [模型支持的参数列表](https://ark.volcengine.com/region:cn-beijing/docs/model-parameter-support) 。取值：`none` / `minimal` / `low` / `medium` / `high` / `xhigh` / `max`。

**service_tier** `string`  |  推理服务档位

`agent.model.service_tier`

推理服务档位。省略时沿用源会话的配置；传空字符串时使用当前模型的默认配置。

传入不支持的取值时返回 400 `InvalidParameter`。各模型支持的取值和默认值，请参见 [模型支持的参数列表](https://ark.volcengine.com/region:cn-beijing/docs/model-parameter-support) 。取值：`auto` / `default` / `fast`。

**speed** `string`  |  推理速度

`agent.model.speed`

模型推理速度档位。省略时沿用源会话的配置；传空字符串时使用模型服务的默认配置。

并非所有模型都支持 `fast`，传入不支持的取值时返回 400 `InvalidParameter`。取值：`standard` / `fast`。

**thinking** `string`  |  思考模式

`agent.model.thinking`

思考模式。`auto` 表示由模型判断是否启用思考；省略时沿用源会话的配置；传空字符串时使用当前模型的默认配置。

传入不支持的取值时返回 400 `InvalidParameter`。各模型支持的取值和默认值，请参见 [模型支持的参数列表](https://ark.volcengine.com/region:cn-beijing/docs/model-parameter-support) 。取值：`enabled` / `disabled` / `auto`。

**version** `integer`  |  版本号

`agent.version`

源会话 Agent 快照的版本号。省略时使用源会话生效的版本；传入其它版本时返回 400 `InvalidParameter`。

**before_turn_id** `string`  |  结束轮次（不含）

包含此轮次之前的所有历史。与 `after_turn_id` 互斥；两者均省略时使用源会话的最近完成轮次。

**environment** `object`  |  环境覆写

新会话使用的 Environment 配置覆写。独立实例会话不可使用此字段。

环境配置覆写 `object`

以 `id` 指定的 Environment 为基础，仅调整本次会话使用的环境配置。

**id** `string` `必选`  |  环境 ID

`environment.id`

要作为本次配置覆写基础的 Environment ID。

**type** `string` `必选`  |  对象类型

`environment.type`

Environment 输入方式，固定为 `environment_with_overrides`，表示基于已有 Environment 覆写本次会话的运行配置。

**config** `object`  |  运行配置覆写

`environment.config`

本次会话使用的 Environment 运行配置覆写；省略时沿用原 Environment 的配置。

**type** `string` `必选`  |  环境类型

`environment.config.type`

运行环境类型：`cloud` 表示平台托管的云端运行环境，`self_hosted` 表示用户自托管环境。覆写时必须与基础 Environment 保持一致。

**build_script** `string`  |  构建脚本

`environment.config.build_script`

本次会话使用的构建脚本，在依赖包安装后执行；省略时沿用原配置，传入空字符串可清除。

**env** `object`  |  环境变量

`environment.config.env`

本次 Session 使用的环境变量，以变量名和变量值组成的字符串键值对形式传入。

> **说明**

* > 省略 *env* 时沿用基础 Environment 的环境变量；传入对象时整体替换；传入空对象 `{}` 时清空全部环境变量。

* > 最多包含 64 个键值对，所有键和值合计不超过 32 KiB。键不能为空且不能包含 `=` 或 NUL 字符，值不能包含 NUL 字符。

**packages** `object`  |  依赖包配置

`environment.config.packages`

本次 Session 启动时预装的依赖包。

> **说明**

* > 省略 *packages* 时沿用基础 Environment 的依赖包配置；传入对象时整体替换；传入空对象 `{}` 时清空全部依赖包配置。

* > 每个依赖包名称去除首尾空白后不能为空，不能包含 NUL 字符，也不能以连字符开头。

**apt** `string[]`  |  APT 软件包

`environment.config.packages.apt`

apt 依赖。

**cargo** `string[]`  |  Cargo 包

`environment.config.packages.cargo`

cargo 依赖。

**gem** `string[]`  |  Ruby Gem 包

`environment.config.packages.gem`

gem 依赖。

**go** `string[]`  |  Go 模块

`environment.config.packages.go`

go module 依赖。

**npm** `string[]`  |  npm 包

`environment.config.packages.npm`

npm 依赖。

**pip** `string[]`  |  Python 包

`environment.config.packages.pip`

pip 依赖。

**type** `string`  |  配置类型

`environment.config.packages.type`

固定为 `packages`。

**setup_script** `string`  |  初始化脚本

`environment.config.setup_script`

本次 Session 启动时执行的初始化脚本。

> **说明**

> 省略 *setup_script* 时沿用基础 Environment 的初始化脚本；传入非空字符串时替换原值；传入空字符串 `""` 时清空。

> **注意**

* > 脚本以 Bash 在 `/workspace` 目录中执行，内容不能超过 256 KiB（262144 字节）。超过限制时，脚本不会执行，但 Session 仍可能继续运行。

* > 脚本以非零状态码退出时，退出前已完成的文件写入等操作不会自动回滚，Session 仍可能继续运行。创建后应检查脚本准备的依赖、目录或标记文件，不要只根据 Session 状态判断初始化是否成功。

**spec** `string`  |  运行规格

`environment.config.spec`

本次会话使用的运行规格；省略时沿用基础 Environment 的规格。可选值：`1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`environment.config.template_id`

本次会话使用的逻辑模板 ID。`base` 适用于常规命令行和代码执行任务，`browser` 适用于网页访问、页面解析和浏览器自动化任务；省略时沿用基础 Environment 的模板 ID。

> **说明**

> 环境模板、运行规格和构建脚本属于构建期配置。覆写只在本次会话的环境快照中生效，不会修改基础 Environment。

**tos** `object`  |  产物存储覆写

`environment.config.tos`

会话级产物存储覆写，`tos` 对象整体生效。

省略 `tos` 时保留基础 Environment 的配置；传入 `{}` 时清空配置并使用默认存储；传入非空对象时，必须同时提供 `bucket` 和 `prefix`。

**bucket** `string`  |  TOS 桶

`environment.config.tos.bucket`

用户 TOS 存储桶名称。Bucket 必须与当前方舟 API 接入地域一致，否则请求会被拒绝。

**prefix** `string`  |  对象前缀

`environment.config.tos.prefix`

智能体产物在用户 Bucket 中的存储目录前缀。

内联创建 Environment `object`

创建会话时同时创建新的云托管 Environment。

**config** `object` `必选`  |  Environment 配置

`environment.config`

新 Environment 的云端运行配置。

**networking** `object` `必选`  |  出网策略

`environment.config.networking`

新 Environment 的出网策略。

**type** `string` `必选`  |  出网策略类型

`environment.config.networking.type`

会话当前使用的出网策略。可选值：`unrestricted`、`limited`。

**allow_package_managers** `boolean`  |  允许包管理器

`environment.config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

**allowed_hosts** `string[]`  |  允许的主机

`environment.config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。最多 64 个域名。

**type** `string` `必选`  |  环境类型

`environment.config.type`

新建 Environment 的运行形态，固定为 `cloud`，表示由火山方舟托管的云环境。

**name** `string` `必选`  |  Environment 名称

`environment.name`

新 Environment 的名称，用于在当前项目中识别和管理该资源。

**environment_id** `string`  |  环境 ID

新会话直接使用的 Environment ID。独立实例会话不可使用此字段。

**initial_events** `object[]`  |  初始事件列表

分叉会话创建后一并发送的初始事件列表，最多 50 条。传入非空列表时，服务端在会话创建后立即按请求顺序投递事件并启动智能体循环。

当前仅支持 `user.message`，事件字段和内容块格式与发送事件接口一致，详见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

> **说明**

> 省略该字段或传入 `[]` 时，会话以 `idle` 状态创建，不会启动智能体循环。服务端在创建会话前校验全部初始事件；只要有一条不合法，请求就会失败。

**type** `string` `必选`  |  事件类型

`initial_events.type`

事件类型，当前仅支持 `user.message`。

**sandbox** `object`  |  独立沙箱绑定

新会话绑定的目标独立沙箱实例。省略时复用源会话的沙箱实例。指定 `sandbox` 时不能再同时传入 `environment` 或 `environment_id`；同时传入时服务端返回 400 `InvalidParameter`。

跨实例分叉只继承消息历史，使用目标实例自身的冻结配置和磁盘，不复制源磁盘或进程。目标实例须与源会话同账号、同项目且可用。

**sandbox_id** `string` `必选`  |  沙箱实例 ID

`sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。

**tags** `object[]`  |  标签列表

新会话标签列表，最多 20 项。省略时继承源会话标签。

**key** `string` `必选`  |  标签键

`tags.key`

标签的键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

用于记录该标签分类的具体内容。

**title** `string`  |  会话标题

新会话标题，最长 255 个字符。省略时继承源会话标题。

## 响应参数

**agent** `object`  |  智能体信息

新会话使用的智能体配置快照，包含该会话实际使用的模型、系统提示词、工具、MCP 服务和技能等配置。

**created_at** `string`  |  创建时间

`agent.created_at`

智能体创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  智能体 ID

`agent.id`

会话当前使用的智能体 ID。

**name** `string`  |  智能体名称

`agent.name`

会话当前使用的智能体名称。

**type** `string`  |  对象类型

`agent.type`

对象类型，固定为 `agent`。

**updated_at** `string`  |  更新时间

`agent.updated_at`

智能体配置最后更新的时间，采用 RFC 3339 格式。

**version** `integer`  |  版本号

`agent.version`

会话当前使用的智能体版本号。

**base_agent** `string`  |  基础智能体类型

`agent.base_agent`

会话当前使用的基础 Agent 类型。

* `ark_agent_preview`：通用 Agent。

* `ultra_vision_agent_preview`：Seedance Managed Agent。

**context_management** `object[]`  |  上下文管理

`agent.context_management`

创建会话时冻结的上下文管理策略。Session 响应会在快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.description`

会话当前使用的智能体说明。

**display_name** `string`  |  显示名称

`agent.display_name`

会话当前使用的智能体显示名称。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.mcp_servers`

会话当前使用的 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**metadata** `object`  |  自定义元数据

`agent.metadata`

创建智能体时设置的自定义键值对，服务端不定义固定子字段。

**model** `object`  |  模型配置

`agent.model`

会话当前使用的模型配置。

**id** `string`  |  模型或接入点 ID

`agent.model.id`

会话当前使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.model.reasoning_effort`

会话当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.model.service_tier`

会话当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.model.speed`

模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.model.thinking`

会话当前使用的思考模式。

**multiagent** `object`  |  多智能体配置

`agent.multiagent`

会话当前使用的多智能体配置。

**type** `string`  |  协作模式

`agent.multiagent.type`

多智能体协作模式。`multiagent_20261001` 使用 `subagents`；`coordinator` 使用 `agents`。

**agents** `object[]`  |  成员智能体

`agent.multiagent.agents`

当 `type` 为 `coordinator` 时，返回会话创建时冻结的成员智能体列表。

**type** `string`  |  引用类型

`agent.multiagent.agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.agents.version`

会话创建时冻结的成员智能体版本号。

**subagents** `object`  |  Subagent 配置

`agent.multiagent.subagents`

当 `type` 为 `multiagent_20261001` 时，返回会话创建时冻结的 Subagent 配置。

**type** `string`  |  Subagent 开关

`agent.multiagent.subagents.type`

是否允许当前 Agent 创建 Subagent。可选值：`enabled`、`disabled`。

**inline_agents** `object`  |  Inline Agent 配置

`agent.multiagent.subagents.inline_agents`

运行时 Inline Agent 配置。

**type** `string`  |  Inline Agent 开关

`agent.multiagent.subagents.inline_agents.type`

是否允许在运行时按名称和系统指令创建 Inline Agent。可选值：`enabled`、`disabled`。

**predefined_agents** `object[]`  |  预定义成员

`agent.multiagent.subagents.predefined_agents`

会话创建时为 `multiagent_20261001` 冻结的预定义 Agent 和 Self 列表。

* 被引用 Agent 使用 `multiagent_20261001` 时，可以在 Session 深度限制内继续冻结其下级成员。

* 被引用 Agent 使用 `coordinator` 时，按叶子成员处理。

**type** `string`  |  引用类型

`agent.multiagent.subagents.predefined_agents.type`

成员引用类型：

* `agent`：引用创建 Session 时冻结的其他智能体配置。

* `self`：使用当前智能体在创建会话时的有效配置。

**context_management** `object[]`  |  上下文管理

`agent.multiagent.subagents.predefined_agents.context_management`

创建会话时冻结的成员智能体上下文管理策略。Session 响应会在成员快照未保存自定义策略或已保存策略未包含 `compact_threshold` 时，展示平台当前默认压缩策略或默认阈值；当前默认阈值为 `192000` token。

响应中的默认展示值不会写回 Session 快照。显式保存的 `compact_threshold` 优先返回。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.context_management.type`

策略类型，固定为 `compaction`。

**compact_threshold** `integer`  |  压缩阈值

`agent.multiagent.subagents.predefined_agents.context_management.compact_threshold`

查询响应展示的自动压缩触发阈值，单位为 token。未显式保存时，对外接口响应会填充平台当前默认值，当前默认值为 `192000`；该展示值不会写回 Agent 版本或 Session 快照。

**instructions** `string`  |  摘要指令

`agent.multiagent.subagents.predefined_agents.context_management.instructions`

用户配置的压缩摘要指令。

**description** `string`  |  智能体说明

`agent.multiagent.subagents.predefined_agents.description`

会话创建时冻结的成员智能体说明。

**display_name** `string`  |  显示名称

`agent.multiagent.subagents.predefined_agents.display_name`

会话创建时冻结的成员智能体显示名称。

**id** `string`  |  智能体 ID

`agent.multiagent.subagents.predefined_agents.id`

成员智能体的 ID；当 `type` 为 `self` 时，返回当前智能体的 ID。

**mcp_servers** `object[]`  |  MCP 服务列表

`agent.multiagent.subagents.predefined_agents.mcp_servers`

会话创建时冻结的成员智能体 MCP 服务配置列表。

**name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.mcp_servers.name`

MCP 服务名称，供 `tools[].mcp_server_name` 引用。

**type** `string`  |  MCP 接入方式

`agent.multiagent.subagents.predefined_agents.mcp_servers.type`

MCP 服务接入方式，固定为 `url`。

**url** `string`  |  MCP 服务地址

`agent.multiagent.subagents.predefined_agents.mcp_servers.url`

会话创建时冻结的 MCP 服务访问地址。

**model** `object`  |  模型配置

`agent.multiagent.subagents.predefined_agents.model`

会话创建时冻结的成员智能体模型配置。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.model.id`

成员智能体使用的模型 ID 或推理接入点 ID。

**reasoning_effort** `string`  |  推理投入档位

`agent.multiagent.subagents.predefined_agents.model.reasoning_effort`

成员智能体当前使用的推理投入档位。

**service_tier** `string`  |  推理服务档位

`agent.multiagent.subagents.predefined_agents.model.service_tier`

成员智能体当前使用的推理服务档位。

**speed** `string`  |  推理速度

`agent.multiagent.subagents.predefined_agents.model.speed`

成员智能体使用的模型推理速度档位。

**thinking** `string`  |  思考模式

`agent.multiagent.subagents.predefined_agents.model.thinking`

成员智能体当前使用的思考模式。

**name** `string`  |  智能体名称

`agent.multiagent.subagents.predefined_agents.name`

会话创建时冻结的成员智能体名称。

**skills** `object[]`  |  Skill 列表

`agent.multiagent.subagents.predefined_agents.skills`

会话创建时冻结的成员智能体 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.multiagent.subagents.predefined_agents.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.multiagent.subagents.predefined_agents.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.multiagent.subagents.predefined_agents.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.multiagent.subagents.predefined_agents.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.multiagent.subagents.predefined_agents.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.multiagent.subagents.predefined_agents.system`

会话创建时冻结的成员智能体系统提示词。

**tools** `object[]`  |  工具列表

`agent.multiagent.subagents.predefined_agents.tools`

会话创建时冻结的成员智能体工具配置列表。

**type** `string`  |  工具类型

`agent.multiagent.subagents.predefined_agents.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.multiagent.subagents.predefined_agents.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.multiagent.subagents.predefined_agents.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.multiagent.subagents.predefined_agents.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.multiagent.subagents.predefined_agents.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.multiagent.subagents.predefined_agents.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.multiagent.subagents.predefined_agents.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.multiagent.subagents.predefined_agents.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.multiagent.subagents.predefined_agents.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.multiagent.subagents.predefined_agents.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.multiagent.subagents.predefined_agents.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.multiagent.subagents.predefined_agents.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.multiagent.subagents.predefined_agents.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.multiagent.subagents.predefined_agents.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.multiagent.subagents.predefined_agents.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.multiagent.subagents.predefined_agents.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.multiagent.subagents.predefined_agents.tools.name`

会话创建时冻结的自定义工具名称。

**version** `integer`  |  版本号

`agent.multiagent.subagents.predefined_agents.version`

会话创建时冻结的成员智能体版本号。

**scene** `string`  |  场景标记

`agent.scene`

会话智能体快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**skills** `object[]`  |  Skill 列表

`agent.skills`

会话当前使用的 Skill 配置列表。

**type** `string`  |  Skill 类型

`agent.skills.type`

Skill 来源类型：

* `ark`：方舟平台预置 Skill。

* `skill_hub`：Skill Hub 中的公共 Skill。

* `custom`：当前账号创建的自定义 Skill。

**display_name** `string`  |  Skill 名称

`agent.skills.display_name`

会话创建时记录的 Skill 展示名称。

**skill_id** `string`  |  Skill ID

`agent.skills.skill_id`

会话使用的 Skill ID。

**use_latest** `boolean`  |  使用最新版本

`agent.skills.use_latest`

是否在创建会话时选择该 Skill 的最新版本。`true` 表示选择当时的最新版本，`false` 表示使用 `version` 指定的版本。

**version** `string`  |  Skill 版本

`agent.skills.version`

会话创建时冻结的 Skill 版本号。

**system** `string`  |  系统提示词

`agent.system`

会话当前使用的系统提示词。

**tools** `object[]`  |  工具列表

`agent.tools`

会话当前使用的工具配置列表。

**type** `string`  |  工具类型

`agent.tools.type`

工具类型：

* `agent_toolset_20260916`：当前版本的方舟内置工具集。

* `agent_toolset_multimodal_20260825`：使用 `image_generate`、`video_generate`、`visual_search`、`general_search`、`compose_video` 和 `todo_write` 工具。

* `mcp_toolset`：指定 MCP 服务提供的工具集。

* `custom`：由客户端执行的自定义工具。

   可选值：`agent_toolset_20260916`、`agent_toolset_20260701`、`agent_toolset_multimodal_20260825`、`mcp_toolset`、`custom`。

**configs** `object[]`  |  工具配置

`agent.tools.configs`

会话创建时冻结的逐项工具配置。

**name** `string`  |  工具名称

`agent.tools.configs.name`

会话快照中记录的工具名称。

**enabled** `boolean`  |  是否启用

`agent.tools.configs.enabled`

工具是否启用。

**models** `object[]`  |  工具模型列表

`agent.tools.configs.models`

会话快照中记录的图片生成或视频生成工具模型 ID 或推理接入点 ID 列表。

**id** `string`  |  模型或接入点 ID

`agent.tools.configs.models.id`

该工具绑定的模型 ID 或推理接入点 ID。

**default** `boolean`  |  是否为默认模型

`agent.tools.configs.models.default`

是否为该工具的默认模型。

**name** `string`  |  模型名称

`agent.tools.configs.models.name`

模型 ID 或推理接入点 ID 对应的模型名称。

**version** `string`  |  模型版本

`agent.tools.configs.models.version`

模型 ID 或推理接入点 ID 对应的模型版本。

**permission_policy** `object`  |  权限策略

`agent.tools.configs.permission_policy`

工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.configs.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**default_config** `object`  |  默认工具配置

`agent.tools.default_config`

未在 `configs` 中单独列出的工具所使用的默认配置。

**enabled** `boolean`  |  是否启用

`agent.tools.default_config.enabled`

未单独配置的工具是否默认启用。

**permission_policy** `object`  |  权限策略

`agent.tools.default_config.permission_policy`

未单独配置的工具使用的调用许可策略。

**type** `string`  |  策略类型

`agent.tools.default_config.permission_policy.type`

策略类型，`always_allow` 表示允许直接调用，`always_ask` 表示每次调用前需要用户确认。

**description** `string`  |  自定义工具说明

`agent.tools.description`

会话创建时冻结的自定义工具说明，用于记录工具的功能和适用场景。

**input_schema** `object`  |  输入参数定义

`agent.tools.input_schema`

返回 Session 的 Agent 快照中记录的自定义工具输入参数 JSON Schema。

**properties** `object`  |  参数属性定义

`agent.tools.input_schema.properties`

返回 Session 的 Agent 快照中记录的 JSON Schema 属性映射。每个键为参数名，每个值为对应参数的 JSON Schema 子对象。

**required** `string[]`  |  必填参数名称列表

`agent.tools.input_schema.required`

返回调用自定义工具时必须提供的参数名称列表。

**type** `string`  |  Schema 类型

`agent.tools.input_schema.type`

返回 JSON Schema 的顶层类型，固定为 `object`。

**mcp_server_name** `string`  |  MCP 服务名称

`agent.tools.mcp_server_name`

会话中 `mcp_toolset` 引用的 MCP 服务名称。

**name** `string`  |  自定义工具名称

`agent.tools.name`

会话创建时冻结的自定义工具名称。

**created_at** `string`  |  创建时间

会话创建完成的时间，采用 RFC 3339 格式。

**forked_from** `object`  |  分叉来源

分叉来源和实际历史边界。标识源会话 ID 和分叉轮次位置。

**after_turn_id** `string`  |  分叉点前 Turn

`forked_from.after_turn_id`

分叉点之前的最后一个 Turn ID。与 `before_turn_id` 二选一。

**before_turn_id** `string`  |  分叉点后 Turn

`forked_from.before_turn_id`

分叉点之后的第一个 Turn ID。与 `after_turn_id` 二选一。

**session_id** `string`  |  来源会话 ID

`forked_from.session_id`

分叉来源的会话 ID。

**id** `string`  |  会话 ID

新会话唯一标识符，格式为 `sesn-` 开头的字符串。

**stats** `object`  |  时长统计

会话的时长统计。

**active_seconds** `number`  |  累计运行时长

`stats.active_seconds`

会话实际处于运行状态的累计秒数，与 `usage.active_seconds` 相同。每次会话从 `running` 回到 `idle` 或 `terminated`，系统才把这次运行的时长累加进去；会话当前还在运行的时间暂不计入。

**duration_seconds** `number`  |  会话总时长

`stats.duration_seconds`

会话从创建到当前查询时刻的总时长，单位为秒。会话终止后，该值固定为从创建到终止的时长。

**status** `string`  |  会话状态

会话运行状态。

* `idle`：空闲。

* `running`：运行中。

* `terminated`：已终止。

* `rescheduling`：重新调度中。

* `initializing`：初始化中。

* `failed`：失败。

* `upgrading`：升级中。

**type** `string`  |  对象类型

对象类型，固定为 `session`。

**updated_at** `string`  |  更新时间

会话信息最后更新的时间，采用 RFC 3339 格式。

**archived_at** `string`  |  归档时间

会话首次归档的时间，采用 RFC 3339 格式的 UTC 时间。

**environment** `object`  |  环境信息

新会话实际使用的环境配置快照。

**created_at** `string`  |  创建时间

`environment.created_at`

环境创建完成的时间，采用 RFC 3339 格式。

**id** `string`  |  环境 ID

`environment.id`

环境唯一标识符

**name** `string`  |  环境名称

`environment.name`

环境名称，用于在环境列表和会话配置中区分该环境。

**type** `string`  |  对象类型

`environment.type`

会话环境快照类型。`environment` 表示直接使用基础 Environment；`environment_with_overrides` 表示当前会话使用了环境配置覆写。

**updated_at** `string`  |  更新时间

`environment.updated_at`

环境配置最后更新的时间，采用 RFC 3339 格式。

**config** `object`  |  环境配置

`environment.config`

环境运行配置，包含运行类型、网络策略、依赖包与环境变量

**type** `string`  |  环境类型

`environment.config.type`

会话运行环境类型：`cloud` 表示平台托管环境，`self_hosted` 表示用户自托管环境。

**build_script** `string`  |  构建脚本

`environment.config.build_script`

在依赖包安装后执行的构建脚本；为空表示未配置构建脚本。

**env** `object`  |  环境变量

`environment.config.env`

会话运行环境中的环境变量键值对

**networking** `object`  |  出网策略

`environment.config.networking`

容器出网策略配置

**type** `string`  |  出网策略类型

`environment.config.networking.type`

会话当前使用的出网策略。可选值：`unrestricted`、`limited`。

**allow_package_managers** `boolean`  |  允许包管理器

`environment.config.networking.allow_package_managers`

限定出网模式下，是否允许访问包管理器软件源。

**allowed_hosts** `string[]`  |  允许的主机

`environment.config.networking.allowed_hosts`

限定出网模式下，允许沙箱直接访问的外部域名列表。最多 64 个域名。

**packages** `object`  |  依赖包配置

`environment.config.packages`

启动时预装的依赖包配置

**apt** `string[]`  |  apt 包

`environment.config.packages.apt`

会话环境启动时通过 apt 预装的系统包列表。

**cargo** `string[]`  |  Cargo 包

`environment.config.packages.cargo`

会话环境启动时通过 Cargo 预装的 Rust crate 列表。

**gem** `string[]`  |  gem 包

`environment.config.packages.gem`

会话环境启动时通过 RubyGems 预装的 Ruby 包列表。

**go** `string[]`  |  Go 模块

`environment.config.packages.go`

会话环境启动时通过 Go 工具链预装的模块依赖列表。

**npm** `string[]`  |  npm 包

`environment.config.packages.npm`

会话环境启动时通过 npm 预装的 Node.js 包列表。

**pip** `string[]`  |  pip 包

`environment.config.packages.pip`

会话环境启动时通过 pip 预装的 Python 包列表。

**type** `string`  |  配置类型

`environment.config.packages.type`

依赖包配置的类型标识，固定为 `packages`。

**setup_script** `string`  |  启动脚本

`environment.config.setup_script`

会话运行环境启动时执行的初始化脚本；留空或未设置表示不执行脚本

**spec** `string` `默认值 1x`  |  运行规格

`environment.config.spec`

会话使用的运行规格，控制沙箱的 CPU 与内存配置。可选值：`1x`、`2x`、`4x`、`8x`。

**template_id** `string`  |  模板 ID

`environment.config.template_id`

会话环境当前使用的逻辑模板 ID。`base` 表示常规执行模板，`browser` 表示浏览器任务模板。

**tos** `object`  |  产物存储配置

`environment.config.tos`

智能体产物持久化存储配置。为空表示未配置用户 Bucket，产物落到方舟公共 TOS

**bucket** `string`  |  TOS 桶

`environment.config.tos.bucket`

会话环境快照中保存的用户 TOS 存储桶名称。

**prefix** `string`  |  对象前缀

`environment.config.tos.prefix`

会话环境快照中保存的对象存储目录前缀。

**description** `string`  |  环境描述

`environment.description`

环境描述，用于说明环境的用途、网络策略、依赖包等配置

**metadata** `object`  |  自定义元数据

`environment.metadata`

用户自定义元数据

**overridden_fields** `string[]`  |  覆写字段

`environment.overridden_fields`

当前会话相对基础 Environment 实际覆写的 `config` 子字段名称列表。仅在 *type* 为 `environment_with_overrides` 且存在覆写字段时返回。

**scene** `string`  |  场景标记

`environment.scene`

环境快照所属的业务场景。

* `default`：默认场景。

* `dreams`：用于记忆整理任务的场景。

**tag** `string`  |  资源来源

`environment.tag`

会话环境快照的来源类型。`template` 表示会话使用了平台预置模板，`environment` 表示使用了账号下创建的 Environment。

**template_version** `string`  |  模板版本

`environment.template_version`

会话环境快照对应的模板版本号；使用预置模板时返回，使用普通 Environment 时不返回。

**environment_id** `string`  |  环境 ID

新会话实际使用的 Environment ID。独立沙箱模式下不返回此字段。

**resources** `object[]`  |  资源列表

新会话挂载的资源列表。独立沙箱模式下不返回此字段。

文件资源 `object`

通过 Files API 上传并挂载到会话的文件。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `file`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

文件访问权限，固定为 `read_only`。

**file_id** `string`  |  文件 ID

`resources.file_id`

当前可用的文件 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

文件在会话运行环境中的完整挂载路径。

记忆库资源 `object`

挂载到会话的记忆库。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对记忆库的访问权限。

* `read_only`：智能体只能读取记忆库。

* `read_write`：智能体可以读取和修改记忆库。

**instructions** `string`  |  使用指导

`resources.instructions`

会话当前用于该记忆库的使用指导。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

挂载到会话的记忆库 ID。

TOS 资源 `object`

挂载到会话的 TOS 对象目录。

**created_at** `string`  |  挂载时间

`resources.created_at`

资源挂载到会话的时间，采用 RFC 3339 格式。

**id** `string`  |  资源 ID

`resources.id`

会话资源 ID。

**type** `string`  |  资源类型

`resources.type`

资源类型，固定为 `tos`。

**updated_at** `string`  |  更新时间

`resources.updated_at`

会话资源信息最后更新的时间，采用 RFC 3339 格式。

**access** `string`  |  访问权限

`resources.access`

会话对 TOS 目录的访问权限。可选值：`read_only`、`read_write`。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

TOS 目录在会话运行环境中的挂载路径。创建会话时未指定挂载路径，则不返回该字段。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

TOS 挂载源所在的存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

TOS 中已挂载目录的对象前缀。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

TOS 挂载源所在地域的 Region ID。

**sandbox** `object`  |  独立沙箱绑定

新会话绑定的独立沙箱实例信息。仅当会话绑定了独立沙箱时返回。

**sandbox_id** `string`  |  沙箱实例 ID

`sandbox.sandbox_id`

独立沙箱实例 ID，格式为 `sbi-` 开头的字符串。

**tags** `object[]`  |  标签列表

新会话标签列表。

**key** `string`  |  标签键

`tags.key`

标签的键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

用于记录该标签分类的具体内容。

**title** `string`  |  会话标题

新会话标题。

**vault_ids** `string[] / null`  |  保管库 ID 列表

新会话可访问的保管库 ID 列表。

---

<a id="doc-2780805"></a>

## Webhooks / 创建 Webhook 接入点

> 来源：[https://docs.volcengine.com/docs/82379/2780805?lang=zh](https://docs.volcengine.com/docs/82379/2780805?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints`

创建 Webhook 接入点，订阅当前账号和项目中的 Managed Agents 业务事件。创建成功返回 200，接入点默认启用。

同一地域、账号和项目内最多创建 20 个接入点，启用和停用状态均计入配额。同一项目内回调 URL 必须唯一。

> **保存签名密钥**

> 创建响应中的 `signing_secret` 仅返回一次。关闭响应前，将密钥保存在服务端的安全配置中；列表和详情接口无法再次获取。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Body 参数

**events** `string[]` `必选`  |  订阅事件

订阅的业务事件类型列表。至少填写一个事件，不支持通配符或资源 ID 过滤。可选值：`session.status_run_started`、`session.status_idled`、`session.status_terminated`、`span.outcome_evaluation_end`、`session.error`、`session.thread_status_running`、`session.thread_status_idle`、`session.thread_status_terminated`、`session.updated`、`session.deleted`、`agent.created`、`agent.updated`、`agent.deleted`、`environment.created`、`environment.updated`、`environment.deleted`、`memory_store.created`、`memory_store.deleted`、`vault.created`、`vault.deleted`、`vault_credential.created`、`vault_credential.deleted`、`vault_credential.refresh_failed`。

**url** `string` `必选`  |  回调地址

接收 Webhook 请求的公网 HTTP 或 HTTPS 地址。平台不跟随重定向。

**description** `string / null`  |  接入点描述

Webhook 接入点的用途说明，最长 256 个字符。省略、传 `null` 或空字符串时保存为 `null`。

## 响应参数

**consecutive_failures** `integer`  |  连续失败数

连续最终投递失败的业务事件数量。业务事件成功投递或重新启用接入点时清零；单个事件的多次尝试只计一次。

**最小值**：`0`

**created_at** `string`  |  创建时间

Webhook 接入点的创建时间，采用 RFC 3339 格式。

**description** `string / null`  |  接入点描述

Webhook 接入点的用途说明。未设置时返回 `null`。

**disabled_reason** `string / null`  |  停用原因

Webhook 接入点当前的停用原因。接入点处于 `ACTIVE` 状态时返回 `null`。

> **说明**

> 停用原因取值：

* > `manual`：调用方手动停用。

* > `consecutive_failures`：连续 20 个业务事件最终投递失败。

* > `redirect`：回调地址返回 3xx，平台不跟随重定向。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

**events** `string[]`  |  订阅事件

该接入点订阅的业务事件类型列表。平台仅向该接入点投递列表中的事件。可选值：`session.status_run_started`、`session.status_idled`、`session.status_terminated`、`span.outcome_evaluation_end`、`session.error`、`session.thread_status_running`、`session.thread_status_idle`、`session.thread_status_terminated`、`session.updated`、`session.deleted`、`agent.created`、`agent.updated`、`agent.deleted`、`environment.created`、`environment.updated`、`environment.deleted`、`memory_store.created`、`memory_store.deleted`、`vault.created`、`vault.deleted`、`vault_credential.created`、`vault_credential.deleted`、`vault_credential.refresh_failed`。

**id** `string`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。后续管理操作通过该 ID 定位接入点。

**last_error_code** `string / null`  |  最近失败分类

最近一次业务事件最终投递失败的错误分类。尚无最终失败时返回 `null`；测试事件不更新该字段。

> **说明**

> 失败分类包括：

* > `redirect`：回调地址返回 3xx。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

* > `http_rejected`：收到不重试的 HTTP 4xx。

* > `http_retryable`：收到可重试的 HTTP 状态码，且全部尝试均失败。

* > `network_error`：网络错误，且全部尝试均失败。

**last_failure_at** `string / null`  |  最近失败时间

最近一次业务事件最终投递失败的时间。尚无最终失败时返回 `null`；测试事件不更新该字段。

**last_http_status** `integer / null`  |  最近失败状态码

最近一次业务事件最终投递失败时收到的 HTTP 状态码。因网络错误未收到响应或尚无最终失败时返回 `null`；测试事件不更新该字段。

**取值范围**：`[100, 599]`

**last_success_at** `string / null`  |  最近成功时间

最近一次业务事件成功投递的时间。尚无成功投递时返回 `null`；测试事件不更新该字段。

**signing_secret** `string`  |  签名密钥

用于验证 Webhook 请求签名的密钥，以 `whsec_` 开头。该字段仅在创建成功响应中返回一次，列表和详情接口无法再次获取。

**status** `string`  |  接入点状态

Webhook 接入点的启用状态。`ACTIVE` 表示接收业务事件；`DISABLED` 表示暂停业务事件投递。

**updated_at** `string`  |  更新时间

Webhook 接入点配置、签名密钥或启停状态最后一次变化的时间，采用 RFC 3339 格式。业务投递统计变化不会更新该字段；自动停用会更新该字段。

**url** `string`  |  回调地址

平台发送 Webhook 请求的公网 HTTP 或 HTTPS 地址。平台不跟随重定向。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"创建 Webhook 接入点\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d '{\\n    \\\"url\\\": \\\"https://example.com/webhooks/managed-agents\\\",\\n    \\\"description\\\": \\\"接收 Session 空闲和终止通知\\\",\\n    \\\"events\\\": [\\n      \\\"session.status_idled\\\",\\n      \\\"session.status_terminated\\\"\\n    ]\\n  }'\",\"inputLanguage\":\"bash\",\"outputCode\":\"HTTP/1.1 200 OK\\n\\n{\\n  \\\"id\\\": \\\"wep-20261012080000-a1b2c\\\",\\n  \\\"url\\\": \\\"https://example.com/webhooks/managed-agents\\\",\\n  \\\"description\\\": \\\"接收 Session 空闲和终止通知\\\",\\n  \\\"events\\\": [\\n    \\\"session.status_idled\\\",\\n    \\\"session.status_terminated\\\"\\n  ],\\n  \\\"status\\\": \\\"ACTIVE\\\",\\n  \\\"created_at\\\": \\\"2026-10-12T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-12T08:00:00Z\\\",\\n  \\\"disabled_reason\\\": null,\\n  \\\"consecutive_failures\\\": 0,\\n  \\\"last_success_at\\\": null,\\n  \\\"last_failure_at\\\": null,\\n  \\\"last_error_code\\\": null,\\n  \\\"last_http_status\\\": null,\\n  \\\"signing_secret\\\": \\\"whsec_<BASE64_SECRET>\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"SGyQikvZ\"}],\"key\":\"JNq6o1LH\"}]}"} />);
```

---

<a id="doc-2780806"></a>

## Webhooks / 查询 Webhook 接入点列表

> 来源：[https://docs.volcengine.com/docs/82379/2780806?lang=zh](https://docs.volcengine.com/docs/82379/2780806?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints`

查询当前账号和项目中的 Webhook 接入点。接口一次返回全部匹配结果，最多 20 条，不分页。

响应不包含签名密钥。无匹配结果时返回空数组。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**status** `string`  |  状态筛选

按接入点状态筛选结果。仅支持 `ACTIVE` 和 `DISABLED`；省略时返回两种状态的全部接入点。

## 响应参数

**data** `object[]`  |  接入点列表

查询到的 Webhook 接入点列表。每项包含完整配置和业务投递统计，不包含签名密钥。

**consecutive_failures** `integer`  |  连续失败数

`data.consecutive_failures`

连续最终投递失败的业务事件数量。业务事件成功投递或重新启用接入点时清零；单个事件的多次尝试只计一次。

**最小值**：`0`

**created_at** `string`  |  创建时间

`data.created_at`

Webhook 接入点的创建时间，采用 RFC 3339 格式。

**description** `string / null`  |  接入点描述

`data.description`

Webhook 接入点的用途说明。未设置时返回 `null`。

**disabled_reason** `string / null`  |  停用原因

`data.disabled_reason`

Webhook 接入点当前的停用原因。接入点处于 `ACTIVE` 状态时返回 `null`。

> **说明**

> 停用原因取值：

* > `manual`：调用方手动停用。

* > `consecutive_failures`：连续 20 个业务事件最终投递失败。

* > `redirect`：回调地址返回 3xx，平台不跟随重定向。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

**events** `string[]`  |  订阅事件

`data.events`

该接入点订阅的业务事件类型列表。平台仅向该接入点投递列表中的事件。可选值：`session.status_run_started`、`session.status_idled`、`session.status_terminated`、`span.outcome_evaluation_end`、`session.error`、`session.thread_status_running`、`session.thread_status_idle`、`session.thread_status_terminated`、`session.updated`、`session.deleted`、`agent.created`、`agent.updated`、`agent.deleted`、`environment.created`、`environment.updated`、`environment.deleted`、`memory_store.created`、`memory_store.deleted`、`vault.created`、`vault.deleted`、`vault_credential.created`、`vault_credential.deleted`、`vault_credential.refresh_failed`。

**id** `string`  |  接入点 ID

`data.id`

Webhook 接入点 ID，以 `wep-` 开头。后续管理操作通过该 ID 定位接入点。

**last_error_code** `string / null`  |  最近失败分类

`data.last_error_code`

最近一次业务事件最终投递失败的错误分类。尚无最终失败时返回 `null`；测试事件不更新该字段。

> **说明**

> 失败分类包括：

* > `redirect`：回调地址返回 3xx。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

* > `http_rejected`：收到不重试的 HTTP 4xx。

* > `http_retryable`：收到可重试的 HTTP 状态码，且全部尝试均失败。

* > `network_error`：网络错误，且全部尝试均失败。

**last_failure_at** `string / null`  |  最近失败时间

`data.last_failure_at`

最近一次业务事件最终投递失败的时间。尚无最终失败时返回 `null`；测试事件不更新该字段。

**last_http_status** `integer / null`  |  最近失败状态码

`data.last_http_status`

最近一次业务事件最终投递失败时收到的 HTTP 状态码。因网络错误未收到响应或尚无最终失败时返回 `null`；测试事件不更新该字段。

**取值范围**：`[100, 599]`

**last_success_at** `string / null`  |  最近成功时间

`data.last_success_at`

最近一次业务事件成功投递的时间。尚无成功投递时返回 `null`；测试事件不更新该字段。

**status** `string`  |  接入点状态

`data.status`

Webhook 接入点的启用状态。`ACTIVE` 表示接收业务事件；`DISABLED` 表示暂停业务事件投递。

**updated_at** `string`  |  更新时间

`data.updated_at`

Webhook 接入点配置、签名密钥或启停状态最后一次变化的时间，采用 RFC 3339 格式。业务投递统计变化不会更新该字段；自动停用会更新该字段。

**url** `string`  |  回调地址

`data.url`

平台发送 Webhook 请求的公网 HTTP 或 HTTPS 地址。平台不跟随重定向。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询 Webhook 接入点列表\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"HTTP/1.1 200 OK\\n\\n{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"wep-20261012080000-a1b2c\\\",\\n      \\\"url\\\": \\\"https://example.com/webhooks/managed-agents\\\",\\n      \\\"description\\\": \\\"接收 Session 空闲和终止通知\\\",\\n      \\\"events\\\": [\\n        \\\"session.status_idled\\\",\\n        \\\"session.status_terminated\\\"\\n      ],\\n      \\\"status\\\": \\\"ACTIVE\\\",\\n      \\\"created_at\\\": \\\"2026-10-12T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-10-12T08:00:00Z\\\",\\n      \\\"disabled_reason\\\": null,\\n      \\\"consecutive_failures\\\": 0,\\n      \\\"last_success_at\\\": null,\\n      \\\"last_failure_at\\\": null,\\n      \\\"last_error_code\\\": null,\\n      \\\"last_http_status\\\": null\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"7gdbgAnU\"}],\"key\":\"WFar44Jc\"}]}"} />);
```

---

<a id="doc-2780807"></a>

## Webhooks / 查询 Webhook 接入点详情

> 来源：[https://docs.volcengine.com/docs/82379/2780807?lang=zh](https://docs.volcengine.com/docs/82379/2780807?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/{endpoint_id}`

查询指定 Webhook 接入点的配置、状态和业务投递统计。响应不包含签名密钥。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**endpoint_id** `string` `必选`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。该 ID 可从创建或列表接口的响应中获取。

## 响应参数

**consecutive_failures** `integer`  |  连续失败数

连续最终投递失败的业务事件数量。业务事件成功投递或重新启用接入点时清零；单个事件的多次尝试只计一次。

**最小值**：`0`

**created_at** `string`  |  创建时间

Webhook 接入点的创建时间，采用 RFC 3339 格式。

**description** `string / null`  |  接入点描述

Webhook 接入点的用途说明。未设置时返回 `null`。

**disabled_reason** `string / null`  |  停用原因

Webhook 接入点当前的停用原因。接入点处于 `ACTIVE` 状态时返回 `null`。

> **说明**

> 停用原因取值：

* > `manual`：调用方手动停用。

* > `consecutive_failures`：连续 20 个业务事件最终投递失败。

* > `redirect`：回调地址返回 3xx，平台不跟随重定向。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

**events** `string[]`  |  订阅事件

该接入点订阅的业务事件类型列表。平台仅向该接入点投递列表中的事件。可选值：`session.status_run_started`、`session.status_idled`、`session.status_terminated`、`span.outcome_evaluation_end`、`session.error`、`session.thread_status_running`、`session.thread_status_idle`、`session.thread_status_terminated`、`session.updated`、`session.deleted`、`agent.created`、`agent.updated`、`agent.deleted`、`environment.created`、`environment.updated`、`environment.deleted`、`memory_store.created`、`memory_store.deleted`、`vault.created`、`vault.deleted`、`vault_credential.created`、`vault_credential.deleted`、`vault_credential.refresh_failed`。

**id** `string`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。后续管理操作通过该 ID 定位接入点。

**last_error_code** `string / null`  |  最近失败分类

最近一次业务事件最终投递失败的错误分类。尚无最终失败时返回 `null`；测试事件不更新该字段。

> **说明**

> 失败分类包括：

* > `redirect`：回调地址返回 3xx。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

* > `http_rejected`：收到不重试的 HTTP 4xx。

* > `http_retryable`：收到可重试的 HTTP 状态码，且全部尝试均失败。

* > `network_error`：网络错误，且全部尝试均失败。

**last_failure_at** `string / null`  |  最近失败时间

最近一次业务事件最终投递失败的时间。尚无最终失败时返回 `null`；测试事件不更新该字段。

**last_http_status** `integer / null`  |  最近失败状态码

最近一次业务事件最终投递失败时收到的 HTTP 状态码。因网络错误未收到响应或尚无最终失败时返回 `null`；测试事件不更新该字段。

**取值范围**：`[100, 599]`

**last_success_at** `string / null`  |  最近成功时间

最近一次业务事件成功投递的时间。尚无成功投递时返回 `null`；测试事件不更新该字段。

**status** `string`  |  接入点状态

Webhook 接入点的启用状态。`ACTIVE` 表示接收业务事件；`DISABLED` 表示暂停业务事件投递。

**updated_at** `string`  |  更新时间

Webhook 接入点配置、签名密钥或启停状态最后一次变化的时间，采用 RFC 3339 格式。业务投递统计变化不会更新该字段；自动停用会更新该字段。

**url** `string`  |  回调地址

平台发送 Webhook 请求的公网 HTTP 或 HTTPS 地址。平台不跟随重定向。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询 Webhook 接入点详情\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"HTTP/1.1 200 OK\\n\\n{\\n  \\\"id\\\": \\\"wep-20261012080000-a1b2c\\\",\\n  \\\"url\\\": \\\"https://example.com/webhooks/managed-agents\\\",\\n  \\\"description\\\": \\\"接收 Session 空闲和终止通知\\\",\\n  \\\"events\\\": [\\n    \\\"session.status_idled\\\",\\n    \\\"session.status_terminated\\\"\\n  ],\\n  \\\"status\\\": \\\"ACTIVE\\\",\\n  \\\"created_at\\\": \\\"2026-10-12T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-12T08:00:00Z\\\",\\n  \\\"disabled_reason\\\": null,\\n  \\\"consecutive_failures\\\": 0,\\n  \\\"last_success_at\\\": null,\\n  \\\"last_failure_at\\\": null,\\n  \\\"last_error_code\\\": null,\\n  \\\"last_http_status\\\": null\\n}\",\"outputLanguage\":\"\",\"key\":\"UkJMfTWe\"}],\"key\":\"A8wh1jy7\"}]}"} />);
```

---

<a id="doc-2780808"></a>

## Webhooks / 更新 Webhook 接入点

> 来源：[https://docs.volcengine.com/docs/82379/2780808?lang=zh](https://docs.volcengine.com/docs/82379/2780808?lang=zh)

`PUT https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/{endpoint_id}`

更新指定 Webhook 接入点的回调地址、描述或订阅事件。接口只更新请求中提供的字段，省略字段保持原值。

仅停用状态下可以修改回调地址。配置更新不改变接入点状态、停用原因、连续失败数或最近成功投递时间；完全相同的配置不会更新 `updated_at`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**endpoint_id** `string` `必选`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。该 ID 可从创建或列表接口的响应中获取。

### Body 参数

**description** `string / null`  |  接入点描述

Webhook 接入点的用途说明，最长 256 个字符。省略时保留原值；传 `null` 或空字符串时清空。

**events** `string[]`  |  订阅事件

订阅的业务事件类型列表。提供时整体替换原列表，至少包含一个事件；省略时保留原值。

传 `null` 或空数组会返回 400。

移除事件类型会取消尚未开始和等待重试的对应投递。新增事件类型不会补发历史事件。取值：`session.status_run_started` / `session.status_idled` / `session.status_terminated` / `span.outcome_evaluation_end` / `session.error` / `session.thread_status_running` / `session.thread_status_idle` / `session.thread_status_terminated` / `session.updated` / `session.deleted` / `agent.created` / `agent.updated` / `agent.deleted` / `environment.created` / `environment.updated` / `environment.deleted` / `memory_store.created` / `memory_store.deleted` / `vault.created` / `vault.deleted` / `vault_credential.created` / `vault_credential.deleted` / `vault_credential.refresh_failed`。

**url** `string`  |  回调地址

接收 Webhook 请求的公网 HTTP 或 HTTPS 地址。仅停用状态下可以修改，省略时保留原值。

平台不跟随重定向。

## 响应参数

**consecutive_failures** `integer`  |  连续失败数

连续最终投递失败的业务事件数量。业务事件成功投递或重新启用接入点时清零；单个事件的多次尝试只计一次。

**最小值**：`0`

**created_at** `string`  |  创建时间

Webhook 接入点的创建时间，采用 RFC 3339 格式。

**description** `string / null`  |  接入点描述

Webhook 接入点的用途说明。未设置时返回 `null`。

**disabled_reason** `string / null`  |  停用原因

Webhook 接入点当前的停用原因。接入点处于 `ACTIVE` 状态时返回 `null`。

> **说明**

> 停用原因取值：

* > `manual`：调用方手动停用。

* > `consecutive_failures`：连续 20 个业务事件最终投递失败。

* > `redirect`：回调地址返回 3xx，平台不跟随重定向。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

**events** `string[]`  |  订阅事件

该接入点订阅的业务事件类型列表。平台仅向该接入点投递列表中的事件。可选值：`session.status_run_started`、`session.status_idled`、`session.status_terminated`、`span.outcome_evaluation_end`、`session.error`、`session.thread_status_running`、`session.thread_status_idle`、`session.thread_status_terminated`、`session.updated`、`session.deleted`、`agent.created`、`agent.updated`、`agent.deleted`、`environment.created`、`environment.updated`、`environment.deleted`、`memory_store.created`、`memory_store.deleted`、`vault.created`、`vault.deleted`、`vault_credential.created`、`vault_credential.deleted`、`vault_credential.refresh_failed`。

**id** `string`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。后续管理操作通过该 ID 定位接入点。

**last_error_code** `string / null`  |  最近失败分类

最近一次业务事件最终投递失败的错误分类。尚无最终失败时返回 `null`；测试事件不更新该字段。

> **说明**

> 失败分类包括：

* > `redirect`：回调地址返回 3xx。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

* > `http_rejected`：收到不重试的 HTTP 4xx。

* > `http_retryable`：收到可重试的 HTTP 状态码，且全部尝试均失败。

* > `network_error`：网络错误，且全部尝试均失败。

**last_failure_at** `string / null`  |  最近失败时间

最近一次业务事件最终投递失败的时间。尚无最终失败时返回 `null`；测试事件不更新该字段。

**last_http_status** `integer / null`  |  最近失败状态码

最近一次业务事件最终投递失败时收到的 HTTP 状态码。因网络错误未收到响应或尚无最终失败时返回 `null`；测试事件不更新该字段。

**取值范围**：`[100, 599]`

**last_success_at** `string / null`  |  最近成功时间

最近一次业务事件成功投递的时间。尚无成功投递时返回 `null`；测试事件不更新该字段。

**status** `string`  |  接入点状态

Webhook 接入点的启用状态。`ACTIVE` 表示接收业务事件；`DISABLED` 表示暂停业务事件投递。

**updated_at** `string`  |  更新时间

Webhook 接入点配置、签名密钥或启停状态最后一次变化的时间，采用 RFC 3339 格式。业务投递统计变化不会更新该字段；自动停用会更新该字段。

**url** `string`  |  回调地址

平台发送 Webhook 请求的公网 HTTP 或 HTTPS 地址。平台不跟随重定向。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"更新 Webhook 接入点\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X PUT \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d '{\\n    \\\"description\\\": \\\"接收 Session 状态变更通知\\\",\\n    \\\"events\\\": [\\n      \\\"session.status_idled\\\",\\n      \\\"session.status_terminated\\\"\\n    ]\\n  }'\",\"inputLanguage\":\"bash\",\"outputCode\":\"HTTP/1.1 200 OK\\n\\n{\\n  \\\"id\\\": \\\"wep-20261012080000-a1b2c\\\",\\n  \\\"url\\\": \\\"https://example.com/webhooks/managed-agents\\\",\\n  \\\"description\\\": \\\"接收 Session 状态变更通知\\\",\\n  \\\"events\\\": [\\n    \\\"session.status_idled\\\",\\n    \\\"session.status_terminated\\\"\\n  ],\\n  \\\"status\\\": \\\"ACTIVE\\\",\\n  \\\"created_at\\\": \\\"2026-10-12T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-12T08:05:00Z\\\",\\n  \\\"disabled_reason\\\": null,\\n  \\\"consecutive_failures\\\": 0,\\n  \\\"last_success_at\\\": null,\\n  \\\"last_failure_at\\\": null,\\n  \\\"last_error_code\\\": null,\\n  \\\"last_http_status\\\": null\\n}\",\"outputLanguage\":\"\",\"key\":\"01Iizs1Q\"}],\"key\":\"PhACZnpi\"}]}"} />);
```

---

<a id="doc-2780810"></a>

## Webhooks / 启用 Webhook 接入点

> 来源：[https://docs.volcengine.com/docs/82379/2780810?lang=zh](https://docs.volcengine.com/docs/82379/2780810?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/{endpoint_id}/enable`

启用指定 Webhook 接入点，恢复后续业务事件投递。

启用会清空停用原因和连续失败数，保留最近成功和失败投递摘要；不会补发停用期间的事件。重复启用不会更新 `updated_at`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**endpoint_id** `string` `必选`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。该 ID 可从创建或列表接口的响应中获取。

## 响应参数

**consecutive_failures** `integer`  |  连续失败数

连续最终投递失败的业务事件数量。业务事件成功投递或重新启用接入点时清零；单个事件的多次尝试只计一次。

**最小值**：`0`

**created_at** `string`  |  创建时间

Webhook 接入点的创建时间，采用 RFC 3339 格式。

**description** `string / null`  |  接入点描述

Webhook 接入点的用途说明。未设置时返回 `null`。

**disabled_reason** `string / null`  |  停用原因

Webhook 接入点当前的停用原因。接入点处于 `ACTIVE` 状态时返回 `null`。

> **说明**

> 停用原因取值：

* > `manual`：调用方手动停用。

* > `consecutive_failures`：连续 20 个业务事件最终投递失败。

* > `redirect`：回调地址返回 3xx，平台不跟随重定向。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

**events** `string[]`  |  订阅事件

该接入点订阅的业务事件类型列表。平台仅向该接入点投递列表中的事件。可选值：`session.status_run_started`、`session.status_idled`、`session.status_terminated`、`span.outcome_evaluation_end`、`session.error`、`session.thread_status_running`、`session.thread_status_idle`、`session.thread_status_terminated`、`session.updated`、`session.deleted`、`agent.created`、`agent.updated`、`agent.deleted`、`environment.created`、`environment.updated`、`environment.deleted`、`memory_store.created`、`memory_store.deleted`、`vault.created`、`vault.deleted`、`vault_credential.created`、`vault_credential.deleted`、`vault_credential.refresh_failed`。

**id** `string`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。后续管理操作通过该 ID 定位接入点。

**last_error_code** `string / null`  |  最近失败分类

最近一次业务事件最终投递失败的错误分类。尚无最终失败时返回 `null`；测试事件不更新该字段。

> **说明**

> 失败分类包括：

* > `redirect`：回调地址返回 3xx。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

* > `http_rejected`：收到不重试的 HTTP 4xx。

* > `http_retryable`：收到可重试的 HTTP 状态码，且全部尝试均失败。

* > `network_error`：网络错误，且全部尝试均失败。

**last_failure_at** `string / null`  |  最近失败时间

最近一次业务事件最终投递失败的时间。尚无最终失败时返回 `null`；测试事件不更新该字段。

**last_http_status** `integer / null`  |  最近失败状态码

最近一次业务事件最终投递失败时收到的 HTTP 状态码。因网络错误未收到响应或尚无最终失败时返回 `null`；测试事件不更新该字段。

**取值范围**：`[100, 599]`

**last_success_at** `string / null`  |  最近成功时间

最近一次业务事件成功投递的时间。尚无成功投递时返回 `null`；测试事件不更新该字段。

**status** `string`  |  接入点状态

Webhook 接入点的启用状态。`ACTIVE` 表示接收业务事件；`DISABLED` 表示暂停业务事件投递。

**updated_at** `string`  |  更新时间

Webhook 接入点配置、签名密钥或启停状态最后一次变化的时间，采用 RFC 3339 格式。业务投递统计变化不会更新该字段；自动停用会更新该字段。

**url** `string`  |  回调地址

平台发送 Webhook 请求的公网 HTTP 或 HTTPS 地址。平台不跟随重定向。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"启用 Webhook 接入点\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X POST \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/enable\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"HTTP/1.1 200 OK\\n\\n{\\n  \\\"id\\\": \\\"wep-20261012080000-a1b2c\\\",\\n  \\\"url\\\": \\\"https://example.com/webhooks/managed-agents\\\",\\n  \\\"description\\\": \\\"接收 Session 空闲和终止通知\\\",\\n  \\\"events\\\": [\\n    \\\"session.status_idled\\\",\\n    \\\"session.status_terminated\\\"\\n  ],\\n  \\\"status\\\": \\\"ACTIVE\\\",\\n  \\\"created_at\\\": \\\"2026-10-12T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-12T08:15:00Z\\\",\\n  \\\"disabled_reason\\\": null,\\n  \\\"consecutive_failures\\\": 0,\\n  \\\"last_success_at\\\": null,\\n  \\\"last_failure_at\\\": null,\\n  \\\"last_error_code\\\": null,\\n  \\\"last_http_status\\\": null\\n}\",\"outputLanguage\":\"\",\"key\":\"f2phVthk\"}],\"key\":\"jmHybHg6\"}]}"} />);
```

---

<a id="doc-2780809"></a>

## Webhooks / 删除 Webhook 接入点

> 来源：[https://docs.volcengine.com/docs/82379/2780809?lang=zh](https://docs.volcengine.com/docs/82379/2780809?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/{endpoint_id}`

删除指定 Webhook 接入点。删除成功返回 204，不返回响应体。

删除会取消尚未开始和等待重试的投递，并立即清除签名密钥。已经发出的请求仍可能到达。删除后的接入点不能恢复。

删除后保留 7 天墓碑。墓碑保留期内重复删除仍返回 204，仍可查询尚未过期的关联事件；墓碑到期后再次删除返回 404。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**endpoint_id** `string` `必选`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。该 ID 可从创建或列表接口的响应中获取。

## 响应参数

成功时 HTTP 状态码为 `204 No Content`。

本接口不返回响应正文。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"删除 Webhook 接入点\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X DELETE \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"HTTP/1.1 204 No Content\",\"outputLanguage\":\"\",\"key\":\"oCLqVQKF\"}],\"key\":\"gXqsnVwp\"}]}"} />);
```

---

<a id="doc-2780811"></a>

## Webhooks / 停用 Webhook 接入点

> 来源：[https://docs.volcengine.com/docs/82379/2780811?lang=zh](https://docs.volcengine.com/docs/82379/2780811?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/{endpoint_id}/disable`

停用指定 Webhook 接入点，暂停后续业务事件投递。停用会取消尚未开始和等待重试的投递；已经发出的请求仍可能到达。

接入点从 `ACTIVE` 变为 `DISABLED` 时，`disabled_reason` 设为 `manual`。停用期间的事件不会补发；重复停用保留原停用原因和 `updated_at`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**endpoint_id** `string` `必选`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。该 ID 可从创建或列表接口的响应中获取。

## 响应参数

**consecutive_failures** `integer`  |  连续失败数

连续最终投递失败的业务事件数量。业务事件成功投递或重新启用接入点时清零；单个事件的多次尝试只计一次。

**最小值**：`0`

**created_at** `string`  |  创建时间

Webhook 接入点的创建时间，采用 RFC 3339 格式。

**description** `string / null`  |  接入点描述

Webhook 接入点的用途说明。未设置时返回 `null`。

**disabled_reason** `string / null`  |  停用原因

Webhook 接入点当前的停用原因。接入点处于 `ACTIVE` 状态时返回 `null`。

> **说明**

> 停用原因取值：

* > `manual`：调用方手动停用。

* > `consecutive_failures`：连续 20 个业务事件最终投递失败。

* > `redirect`：回调地址返回 3xx，平台不跟随重定向。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

**events** `string[]`  |  订阅事件

该接入点订阅的业务事件类型列表。平台仅向该接入点投递列表中的事件。可选值：`session.status_run_started`、`session.status_idled`、`session.status_terminated`、`span.outcome_evaluation_end`、`session.error`、`session.thread_status_running`、`session.thread_status_idle`、`session.thread_status_terminated`、`session.updated`、`session.deleted`、`agent.created`、`agent.updated`、`agent.deleted`、`environment.created`、`environment.updated`、`environment.deleted`、`memory_store.created`、`memory_store.deleted`、`vault.created`、`vault.deleted`、`vault_credential.created`、`vault_credential.deleted`、`vault_credential.refresh_failed`。

**id** `string`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。后续管理操作通过该 ID 定位接入点。

**last_error_code** `string / null`  |  最近失败分类

最近一次业务事件最终投递失败的错误分类。尚无最终失败时返回 `null`；测试事件不更新该字段。

> **说明**

> 失败分类包括：

* > `redirect`：回调地址返回 3xx。

* > `unsafe_url`：回调地址未通过公网地址安全校验。

* > `invalid_certificate`：HTTPS 证书或主机名校验失败。

* > `http_rejected`：收到不重试的 HTTP 4xx。

* > `http_retryable`：收到可重试的 HTTP 状态码，且全部尝试均失败。

* > `network_error`：网络错误，且全部尝试均失败。

**last_failure_at** `string / null`  |  最近失败时间

最近一次业务事件最终投递失败的时间。尚无最终失败时返回 `null`；测试事件不更新该字段。

**last_http_status** `integer / null`  |  最近失败状态码

最近一次业务事件最终投递失败时收到的 HTTP 状态码。因网络错误未收到响应或尚无最终失败时返回 `null`；测试事件不更新该字段。

**取值范围**：`[100, 599]`

**last_success_at** `string / null`  |  最近成功时间

最近一次业务事件成功投递的时间。尚无成功投递时返回 `null`；测试事件不更新该字段。

**status** `string`  |  接入点状态

Webhook 接入点的启用状态。`ACTIVE` 表示接收业务事件；`DISABLED` 表示暂停业务事件投递。

**updated_at** `string`  |  更新时间

Webhook 接入点配置、签名密钥或启停状态最后一次变化的时间，采用 RFC 3339 格式。业务投递统计变化不会更新该字段；自动停用会更新该字段。

**url** `string`  |  回调地址

平台发送 Webhook 请求的公网 HTTP 或 HTTPS 地址。平台不跟随重定向。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"停用 Webhook 接入点\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X POST \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/disable\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"HTTP/1.1 200 OK\\n\\n{\\n  \\\"id\\\": \\\"wep-20261012080000-a1b2c\\\",\\n  \\\"url\\\": \\\"https://example.com/webhooks/managed-agents\\\",\\n  \\\"description\\\": \\\"接收 Session 空闲和终止通知\\\",\\n  \\\"events\\\": [\\n    \\\"session.status_idled\\\",\\n    \\\"session.status_terminated\\\"\\n  ],\\n  \\\"status\\\": \\\"DISABLED\\\",\\n  \\\"created_at\\\": \\\"2026-10-12T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-12T08:10:00Z\\\",\\n  \\\"disabled_reason\\\": \\\"manual\\\",\\n  \\\"consecutive_failures\\\": 0,\\n  \\\"last_success_at\\\": null,\\n  \\\"last_failure_at\\\": null,\\n  \\\"last_error_code\\\": null,\\n  \\\"last_http_status\\\": null\\n}\",\"outputLanguage\":\"\",\"key\":\"WuronrCH\"}],\"key\":\"6hTaOcFa\"}]}"} />);
```

---

<a id="doc-2780813"></a>

## Webhooks / 重置 Webhook 签名密钥

> 来源：[https://docs.volcengine.com/docs/82379/2780813?lang=zh](https://docs.volcengine.com/docs/82379/2780813?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/{endpoint_id}/reset_secret`

为指定 Webhook 接入点生成新的签名密钥，并立即使旧密钥失效。启用和停用状态下均可调用。

重置只更新 `updated_at`，不改变接入点状态、停用原因、连续失败数或最近成功投递时间。

接口不提供新旧密钥并行生效窗口。新密钥仅在本次成功响应中返回，响应丢失时需要再次重置并同步接收端配置。

> **旧密钥立即失效**

> 重置成功后，平台不再使用旧密钥生成新签名。已经签名并发出的在途请求仍可能使用旧密钥到达。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**endpoint_id** `string` `必选`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。该 ID 可从创建或列表接口的响应中获取。

## 响应参数

**signing_secret** `string`  |  签名密钥

新生成的 Webhook 签名密钥，以 `whsec_` 开头。关闭响应后无法再次获取。

**updated_at** `string`  |  更新时间

签名密钥完成替换的时间，采用 RFC 3339 格式。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"重置 Webhook 签名密钥\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X POST \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/reset_secret\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"HTTP/1.1 200 OK\\n\\n{\\n  \\\"signing_secret\\\": \\\"whsec_<NEW_BASE64_SECRET>\\\",\\n  \\\"updated_at\\\": \\\"2026-10-12T08:10:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"uHkh6KON\"}],\"key\":\"EaQBqjsA\"}]}"} />);
```

---

<a id="doc-2780812"></a>

## Webhooks / 发送 Webhook 测试事件

> 来源：[https://docs.volcengine.com/docs/82379/2780812?lang=zh](https://docs.volcengine.com/docs/82379/2780812?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/{endpoint_id}/test`

生成并异步投递一个 `webhook.test` 测试事件。启用和停用状态下均可调用，测试事件不受订阅事件列表过滤。

接口返回 200 表示测试事件已生成并受理，不表示回调地址已经收到事件。测试事件只尝试投递一次；普通接收失败不改变接入点状态，不更新业务投递统计，也不会自动启用接入点。

每次调用都会生成新的测试事件。请求超时后直接重试可能导致接收端收到多个不同事件 ID 的测试通知。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**endpoint_id** `string` `必选`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。该 ID 可从创建或列表接口的响应中获取。

## 响应参数

**created_at** `string`  |  生成时间

Webhook 测试事件的生成时间，采用 RFC 3339 格式。

**data** `object`  |  事件数据

Webhook 测试事件的数据。

**id** `string`  |  接入点 ID

`data.id`

被测试的 Webhook 接入点 ID，与请求路径中的 `endpoint_id` 相同。

**type** `string`  |  事件类型

`data.type`

事件类型，固定为 `webhook.test`。

**id** `string`  |  事件 ID

Webhook 测试事件 ID，以 `whe-` 开头。回调正文和 `webhook-id` 请求头使用相同值。

**type** `string`  |  对象类型

对象类型，固定为 `event`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"发送 Webhook 测试事件\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X POST \\\\\\n  \\\"https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/test\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"HTTP/1.1 200 OK\\n\\n{\\n  \\\"type\\\": \\\"event\\\",\\n  \\\"id\\\": \\\"whe-20261012080500-f6g7h\\\",\\n  \\\"created_at\\\": \\\"2026-10-12T08:05:00Z\\\",\\n  \\\"data\\\": {\\n    \\\"type\\\": \\\"webhook.test\\\",\\n    \\\"id\\\": \\\"wep-20261012080000-a1b2c\\\"\\n  }\\n}\",\"outputLanguage\":\"\",\"key\":\"GY4Bhk0t\"}],\"key\":\"YtsU6pCM\"}]}"} />);
```

---

<a id="doc-2780815"></a>

## Webhooks / 查询 Webhook 事件详情

> 来源：[https://docs.volcengine.com/docs/82379/2780815?lang=zh](https://docs.volcengine.com/docs/82379/2780815?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/{endpoint_id}/events/{event_id}`

查询指定 Webhook 接入点在最近 7 天内关联的单个事件信封。响应是投递时保存的冻结信封，与回调请求体一致，并附带该事件针对当前接入点的投递信息。

接口不会重新读取业务资源，不提供逐次重试明细。接入点停用后仍可查询；删除接入点后，在 7 天墓碑保留期内仍可查询尚未过期的关联事件。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**endpoint_id** `string` `必选`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。该 ID 可从创建或接入点列表接口的响应中获取。

**event_id** `string` `必选`  |  事件 ID

Webhook 事件 ID，以 `whe-` 开头。该事件必须曾与指定接入点关联且仍在 7 天保留期内。

## 响应参数

**created_at** `string`  |  发生时间

事件发生时间，采用 RFC 3339 格式。

**data** `object`  |  事件数据

事件类型、资源 ID 和该事件需要的关联上下文。各事件的字段语义请参见 [Webhook 事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/webhook-events-reference)。

**id** `string`  |  资源 ID

`data.id`

触发事件的资源 ID。线程事件返回所属 Session ID；测试事件返回被测试的接入点 ID。

**type** `string`  |  事件类型

`data.type`

Webhook 事件类型。支持的取值和触发条件请参见 [Webhook 事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/webhook-events-reference)。

**file_path** `string`  |  文件路径

`data.file_path`

沙箱内 outputs 目录下的完整文件路径，以 `/mnt/session/outputs/` 开头。仅 Outputs 文件事件返回该字段。

**sandbox_instance_id** `string`  |  沙箱实例 ID

`data.sandbox_instance_id`

共享 沙箱实例 文件所属的实例 ID，与 `session_id` 互斥。仅 Outputs 文件事件返回该字段。

**session_id** `string`  |  Session ID

`data.session_id`

普通 Session 文件所属的 Session ID，与 `sandbox_instance_id` 互斥。仅 Outputs 文件事件返回该字段。

**session_thread_id** `string`  |  线程 ID

`data.session_thread_id`

发生状态变化的 Session 线程 ID。仅线程状态事件返回该字段。

**vault_id** `string`  |  Vault ID

`data.vault_id`

凭证所属的 Vault ID。仅 Vault 凭证事件返回该字段。

**id** `string`  |  事件 ID

Webhook 事件 ID，以 `whe-` 开头。该值与回调请求的 `webhook-id` 请求头一致。

**type** `string`  |  对象类型

对象类型，固定为 `event`。

**delivery** `object`  |  投递信息

该事件针对当前接入点的投递信息，仅查询接口返回。投递记录已清理或从未建立时省略该字段。

**status** `string`  |  投递状态

`delivery.status`

投递状态。`RUNNING` 表示投递尚未完成；`SUCCEEDED` 表示已成功投递；`FAILED` 表示最终失败；`CANCELED` 表示接入点停用或订阅的事件类型被移除时，取消了尚未开始或等待重试的投递；`EXPIRED` 表示超过 24 小时投递窗口仍未完成。

**attempt_count** `integer`  |  已尝试次数

`delivery.attempt_count`

已向回调地址尝试投递的次数。

**created_at** `string`  |  投递创建时间

`delivery.created_at`

投递记录创建时间，采用 RFC 3339 格式。

**finished_at** `string`  |  投递完成时间

`delivery.finished_at`

投递完成时间（成功、最终失败、取消或过期），采用 RFC 3339 格式；投递尚未完成时省略该字段。

**last_error_code** `string`  |  最近失败错误码

`delivery.last_error_code`

最近一次投递失败的错误码。

---

<a id="doc-2780814"></a>

## Webhooks / 查询 Webhook 事件列表

> 来源：[https://docs.volcengine.com/docs/82379/2780814?lang=zh](https://docs.volcengine.com/docs/82379/2780814?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/{endpoint_id}/events`

查询指定 Webhook 接入点在最近 7 天内关联的事件信封。列表按事件发生时间倒序排列，支持按事件 ID 或事件类型精确筛选。

事件重试不会产生重复列表项。查询结果来自投递时保存的冻结信封，不会重新读取业务资源；每项事件同时返回该事件针对当前接入点的投递信息，但不提供逐次重试明细。

接入点停用后仍可查询。删除接入点后，在 7 天墓碑保留期内仍可查询尚未过期的关联事件。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**endpoint_id** `string` `必选`  |  接入点 ID

Webhook 接入点 ID，以 `wep-` 开头。该 ID 可从创建或接入点列表接口的响应中获取。

### Query 参数

> 在 URL Query String 中传入。

**event_id** `string`  |  事件 ID 筛选

按 Webhook 事件 ID 精确筛选。填写以 `whe-` 开头的事件 ID；省略时不按事件 ID 筛选。

**event_type** `string`  |  事件类型筛选

按事件类型精确筛选。支持 Webhook 事件结构参考中列出的业务事件和 `webhook.test` 测试事件；省略时返回全部类型。取值：`session.status_run_started` / `session.status_idled` / `session.status_terminated` / `span.outcome_evaluation_end` / `session.error` / `session.thread_status_running` / `session.thread_status_idle` / `session.thread_status_terminated` / `session.updated` / `session.deleted` / `agent.created` / `agent.updated` / `agent.deleted` / `environment.created` / `environment.updated` / `environment.deleted` / `memory_store.created` / `memory_store.deleted` / `vault.created` / `vault.deleted` / `vault_credential.created` / `vault_credential.deleted` / `vault_credential.refresh_failed` / `output_file.created` / `output_file.updated` / `output_file.deleted` / `webhook.test`。

**limit** `integer` `默认值 20`  |  每页事件数

每页返回的 Webhook 事件数量。省略时默认返回 20 条。

**取值范围**：`[1, 100]`

**page** `string`  |  下一页标识

下一页标识。请将上一页响应中的 `next_page` 原样传入；省略时从第一页开始查询。

## 响应参数

**data** `object[]`  |  Webhook 事件列表

该接入点在保留期内关联的 Webhook 事件列表，按事件发生时间倒序排列。每项是投递时保存的完整事件信封；无匹配结果时返回空数组。

**created_at** `string`  |  发生时间

`data.created_at`

事件发生时间，采用 RFC 3339 格式。

**data** `object`  |  事件数据

`data.data`

事件类型、资源 ID 和该事件需要的关联上下文。各事件的字段语义请参见 [Webhook 事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/webhook-events-reference)。

**id** `string`  |  资源 ID

`data.data.id`

触发事件的资源 ID。线程事件返回所属 Session ID；测试事件返回被测试的接入点 ID。

**type** `string`  |  事件类型

`data.data.type`

Webhook 事件类型。支持的取值和触发条件请参见 [Webhook 事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/webhook-events-reference)。

**file_path** `string`  |  文件路径

`data.data.file_path`

沙箱内 outputs 目录下的完整文件路径，以 `/mnt/session/outputs/` 开头。仅 Outputs 文件事件返回该字段。

**sandbox_instance_id** `string`  |  沙箱实例 ID

`data.data.sandbox_instance_id`

共享 沙箱实例 文件所属的实例 ID，与 `session_id` 互斥。仅 Outputs 文件事件返回该字段。

**session_id** `string`  |  Session ID

`data.data.session_id`

普通 Session 文件所属的 Session ID，与 `sandbox_instance_id` 互斥。仅 Outputs 文件事件返回该字段。

**session_thread_id** `string`  |  线程 ID

`data.data.session_thread_id`

发生状态变化的 Session 线程 ID。仅线程状态事件返回该字段。

**vault_id** `string`  |  Vault ID

`data.data.vault_id`

凭证所属的 Vault ID。仅 Vault 凭证事件返回该字段。

**id** `string`  |  事件 ID

`data.id`

Webhook 事件 ID，以 `whe-` 开头。该值与回调请求的 `webhook-id` 请求头一致。

**type** `string`  |  对象类型

`data.type`

对象类型，固定为 `event`。

**delivery** `object`  |  投递信息

`data.delivery`

该事件针对当前接入点的投递信息，仅查询接口返回。投递记录已清理或从未建立时省略该字段。

**status** `string`  |  投递状态

`data.delivery.status`

投递状态。`RUNNING` 表示投递尚未完成；`SUCCEEDED` 表示已成功投递；`FAILED` 表示最终失败；`CANCELED` 表示接入点停用或订阅的事件类型被移除时，取消了尚未开始或等待重试的投递；`EXPIRED` 表示超过 24 小时投递窗口仍未完成。

**attempt_count** `integer`  |  已尝试次数

`data.delivery.attempt_count`

已向回调地址尝试投递的次数。

**created_at** `string`  |  投递创建时间

`data.delivery.created_at`

投递记录创建时间，采用 RFC 3339 格式。

**finished_at** `string`  |  投递完成时间

`data.delivery.finished_at`

投递完成时间（成功、最终失败、取消或过期），采用 RFC 3339 格式；投递尚未完成时省略该字段。

**last_error_code** `string`  |  最近失败错误码

`data.delivery.last_error_code`

最近一次投递失败的错误码。

**next_page** `string / null`  |  下一页标识

下一页标识。还有更多事件时返回字符串；已到最后一页时返回 `null`。

---

<a id="doc-2780816"></a>

## Webhooks / Webhook 事件结构参考

> 来源：[https://docs.volcengine.com/docs/82379/2780816?lang=zh](https://docs.volcengine.com/docs/82379/2780816?lang=zh)

当 Agent 运行状态、资源变更、Outputs 文件变更或凭证刷新等订阅事件发生时，Managed Agents Webhook 会向接入点推送统一事件信封。本文列出当前可订阅的业务事件，并说明用于验证接收链路的 `webhook.test` 测试事件。Webhook 事件是独立通知，不等同于 Session Events 查询或 SSE 返回的原始事件。

每个事件使用以下统一信封。外层 `type` 固定为 `event`，`id` 是以 `whe-` 开头的 Webhook 事件 ID；`data.type` 是业务事件类型，`data.id` 是触发事件的资源 ID。

```json
{
  "type": "event",
  "id": "whe-20261012080500-f6g7h",
  "created_at": "2026-10-12T08:05:00Z",
  "data": {
    "type": "session.status_idled",
    "id": "sesn-20261012080000-k1l2m"
  }
}
```

事件正文生成后保持不变；同一事件向多个接入点投递或重试时，外层 `id`、`created_at` 和正文均不变。

> **说明**

* > Webhook 不保证严格顺序或恰好一次投递。接收端应按外层 `id` 去重，并通过资源查询接口读取当前状态。

* > `session.status_running` 映射为 `session.status_run_started`；`session.status_idle` 映射为 `session.status_idled`。原 Session 事件名称不变。

* > `session.status_idled` 只表示 Session 已进入空闲状态，不表示当前轮次正常结束。使用 `data.id` 查询该 Session 的历史事件，并根据业务侧记录的本轮边界定位对应的 `session.status_idle`；无法确认对应关系时，不要仅凭最近一条 `end_turn` 自动推进业务。Webhook 外层 `whe-` ID 不能作为 Session Event ID 使用。

* > 线程事件的 `data.id` 是所属 Session ID，`data.session_thread_id` 是发生状态变化的线程 ID。

* > 凭证事件的 `data.id` 是凭证 ID，`data.vault_id` 是所属 Vault ID；删除事件保留删除前的所属关系。

* > 文件事件的 `data.file_path` 是 outputs 下的完整文件路径，以 `/mnt/session/outputs/` 开头。普通 Session 文件只返回 `data.session_id`，共享沙箱实例 文件只返回 `data.sandbox_instance_id`；两者互斥。`data.id` 为本次注册版本的 File API ID，更新后 ID 改变。

* > **查询事件信封**：使用 [查询 Webhook 事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-webhook-events-api) 或 [查询 Webhook 事件详情](https://ark.volcengine.com/region:cn-beijing/docs/get-webhook-event-api) 读取最近 7 天内与接入点关联的冻结事件信封。

* > **处理回调**：回调验签、重试和停用规则请参见 [使用 Webhook 接收事件通知](https://ark.volcengine.com/region:cn-beijing/docs/receive-webhook-events)。

## 服务端推送事件（响应）

### session.status_run_started

> Session 状态转换为运行中时触发。每次进入运行状态都会生成事件。

**type** `string`  |  对象类型

`session.status_run_started.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`session.status_run_started.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`session.status_run_started.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`session.status_run_started.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`session.status_run_started.data.type`

事件类型，固定为 `session.status_run_started`。

**id** `string`  |  资源 ID

`session.status_run_started.data.id`

触发事件的 Session ID。

---

### session.status_idled

> Session 状态转换为空闲时触发。该事件不携带 `stop_reason`，也不表示当前轮次正常结束；需要按业务侧记录的本轮边界查询 Session 历史中的 `session.status_idle` 事件判断停止原因。

**type** `string`  |  对象类型

`session.status_idled.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`session.status_idled.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`session.status_idled.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`session.status_idled.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`session.status_idled.data.type`

事件类型，固定为 `session.status_idled`。

**id** `string`  |  资源 ID

`session.status_idled.data.id`

触发事件的 Session ID。

---

### session.status_terminated

> Session 进入终止状态时触发。

**type** `string`  |  对象类型

`session.status_terminated.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`session.status_terminated.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`session.status_terminated.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`session.status_terminated.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`session.status_terminated.data.type`

事件类型，固定为 `session.status_terminated`。

**id** `string`  |  资源 ID

`session.status_terminated.data.id`

触发事件的 Session ID。

---

### span.outcome_evaluation_end

> 单次迭代的结果评估结束时触发，不表示整个 Session 已完成。

**type** `string`  |  对象类型

`span.outcome_evaluation_end.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`span.outcome_evaluation_end.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`span.outcome_evaluation_end.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`span.outcome_evaluation_end.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`span.outcome_evaluation_end.data.type`

事件类型，固定为 `span.outcome_evaluation_end`。

**id** `string`  |  资源 ID

`span.outcome_evaluation_end.data.id`

触发事件的 Session ID。

---

### session.error

> Session 执行过程中发生业务错误时触发，不表示投递失败或 Session 已终止。

**type** `string`  |  对象类型

`session.error.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`session.error.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`session.error.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`session.error.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`session.error.data.type`

事件类型，固定为 `session.error`。

**id** `string`  |  资源 ID

`session.error.data.id`

触发事件的 Session ID。

---

### session.thread_status_running

> Session 线程开始处理任务并进入运行状态时触发。

**type** `string`  |  对象类型

`session.thread_status_running.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`session.thread_status_running.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`session.thread_status_running.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`session.thread_status_running.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`session.thread_status_running.data.type`

事件类型，固定为 `session.thread_status_running`。

**id** `string`  |  资源 ID

`session.thread_status_running.data.id`

触发事件的 Session ID。

**session_thread_id** `string`  |  线程 ID

`session.thread_status_running.data.session_thread_id`

状态发生变化的 Session 线程 ID。

---

### session.thread_status_idle

> Session 线程处理完当前任务并进入空闲状态时触发。

**type** `string`  |  对象类型

`session.thread_status_idle.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`session.thread_status_idle.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`session.thread_status_idle.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`session.thread_status_idle.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`session.thread_status_idle.data.type`

事件类型，固定为 `session.thread_status_idle`。

**id** `string`  |  资源 ID

`session.thread_status_idle.data.id`

触发事件的 Session ID。

**session_thread_id** `string`  |  线程 ID

`session.thread_status_idle.data.session_thread_id`

状态发生变化的 Session 线程 ID。

---

### session.thread_status_terminated

> Session 线程进入终止状态时触发。

**type** `string`  |  对象类型

`session.thread_status_terminated.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`session.thread_status_terminated.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`session.thread_status_terminated.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`session.thread_status_terminated.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`session.thread_status_terminated.data.type`

事件类型，固定为 `session.thread_status_terminated`。

**id** `string`  |  资源 ID

`session.thread_status_terminated.data.id`

触发事件的 Session ID。

**session_thread_id** `string`  |  线程 ID

`session.thread_status_terminated.data.session_thread_id`

状态发生变化的 Session 线程 ID。

---

### session.updated

> 通过 Session 更新接口成功修改 Session 时触发。

**type** `string`  |  对象类型

`session.updated.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`session.updated.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`session.updated.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`session.updated.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`session.updated.data.type`

事件类型，固定为 `session.updated`。

**id** `string`  |  资源 ID

`session.updated.data.id`

触发事件的 Session ID。

---

### session.deleted

> 通过 Session 删除接口成功删除 Session 时触发。

**type** `string`  |  对象类型

`session.deleted.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`session.deleted.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`session.deleted.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`session.deleted.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`session.deleted.data.type`

事件类型，固定为 `session.deleted`。

**id** `string`  |  资源 ID

`session.deleted.data.id`

触发事件的 Session ID。

---

### agent.created

> Agent 创建成功时触发。

**type** `string`  |  对象类型

`agent.created.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`agent.created.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`agent.created.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`agent.created.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`agent.created.data.type`

事件类型，固定为 `agent.created`。

**id** `string`  |  资源 ID

`agent.created.data.id`

触发事件的 Agent ID。

---

### agent.updated

> Agent 更新成功时触发。

**type** `string`  |  对象类型

`agent.updated.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`agent.updated.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`agent.updated.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`agent.updated.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`agent.updated.data.type`

事件类型，固定为 `agent.updated`。

**id** `string`  |  资源 ID

`agent.updated.data.id`

触发事件的 Agent ID。

---

### agent.deleted

> Agent 删除成功时触发。

**type** `string`  |  对象类型

`agent.deleted.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`agent.deleted.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`agent.deleted.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`agent.deleted.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`agent.deleted.data.type`

事件类型，固定为 `agent.deleted`。

**id** `string`  |  资源 ID

`agent.deleted.data.id`

触发事件的 Agent ID。

---

### environment.created

> Environment 创建成功时触发。

**type** `string`  |  对象类型

`environment.created.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`environment.created.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`environment.created.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`environment.created.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`environment.created.data.type`

事件类型，固定为 `environment.created`。

**id** `string`  |  资源 ID

`environment.created.data.id`

触发事件的 Environment ID。

---

### environment.updated

> Environment 更新成功时触发。

**type** `string`  |  对象类型

`environment.updated.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`environment.updated.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`environment.updated.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`environment.updated.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`environment.updated.data.type`

事件类型，固定为 `environment.updated`。

**id** `string`  |  资源 ID

`environment.updated.data.id`

触发事件的 Environment ID。

---

### environment.deleted

> Environment 删除成功时触发。

**type** `string`  |  对象类型

`environment.deleted.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`environment.deleted.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`environment.deleted.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`environment.deleted.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`environment.deleted.data.type`

事件类型，固定为 `environment.deleted`。

**id** `string`  |  资源 ID

`environment.deleted.data.id`

触发事件的 Environment ID。

---

### memory_store.created

> Memory Store 创建成功时触发。

**type** `string`  |  对象类型

`memory_store.created.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`memory_store.created.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`memory_store.created.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`memory_store.created.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`memory_store.created.data.type`

事件类型，固定为 `memory_store.created`。

**id** `string`  |  资源 ID

`memory_store.created.data.id`

触发事件的 Memory Store ID。

---

### memory_store.deleted

> Memory Store 删除成功时触发。

**type** `string`  |  对象类型

`memory_store.deleted.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`memory_store.deleted.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`memory_store.deleted.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`memory_store.deleted.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`memory_store.deleted.data.type`

事件类型，固定为 `memory_store.deleted`。

**id** `string`  |  资源 ID

`memory_store.deleted.data.id`

触发事件的 Memory Store ID。

---

### vault.created

> Vault 创建成功时触发。

**type** `string`  |  对象类型

`vault.created.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`vault.created.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`vault.created.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`vault.created.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`vault.created.data.type`

事件类型，固定为 `vault.created`。

**id** `string`  |  资源 ID

`vault.created.data.id`

触发事件的 Vault ID。

---

### vault.deleted

> Vault 删除成功时触发。

**type** `string`  |  对象类型

`vault.deleted.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`vault.deleted.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`vault.deleted.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`vault.deleted.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`vault.deleted.data.type`

事件类型，固定为 `vault.deleted`。

**id** `string`  |  资源 ID

`vault.deleted.data.id`

触发事件的 Vault ID。

---

### vault_credential.created

> Vault 凭证创建成功时触发。

**type** `string`  |  对象类型

`vault_credential.created.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`vault_credential.created.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`vault_credential.created.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`vault_credential.created.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`vault_credential.created.data.type`

事件类型，固定为 `vault_credential.created`。

**id** `string`  |  资源 ID

`vault_credential.created.data.id`

触发事件的凭证 ID。

**vault_id** `string`  |  Vault ID

`vault_credential.created.data.vault_id`

凭证所属的 Vault ID。删除事件保留删除前的所属关系。

---

### vault_credential.deleted

> Vault 凭证被直接删除，或随所属 Vault 删除时触发。

**type** `string`  |  对象类型

`vault_credential.deleted.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`vault_credential.deleted.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`vault_credential.deleted.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`vault_credential.deleted.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`vault_credential.deleted.data.type`

事件类型，固定为 `vault_credential.deleted`。

**id** `string`  |  资源 ID

`vault_credential.deleted.data.id`

触发事件的凭证 ID。

**vault_id** `string`  |  Vault ID

`vault_credential.deleted.data.vault_id`

凭证所属的 Vault ID。删除事件保留删除前的所属关系。

---

### vault_credential.refresh_failed

> 平台刷新 OAuth 凭证失败时触发；未执行刷新时不产生该事件。

**type** `string`  |  对象类型

`vault_credential.refresh_failed.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`vault_credential.refresh_failed.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`vault_credential.refresh_failed.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`vault_credential.refresh_failed.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`vault_credential.refresh_failed.data.type`

事件类型，固定为 `vault_credential.refresh_failed`。

**id** `string`  |  资源 ID

`vault_credential.refresh_failed.data.id`

触发事件的凭证 ID。

**vault_id** `string`  |  Vault ID

`vault_credential.refresh_failed.data.vault_id`

凭证所属的 Vault ID。删除事件保留删除前的所属关系。

---

### output_file.created

> Agent 首次在 `/mnt/session/outputs/` 下写入一个新的非空产物时触发。空文件和 uploads 目录下的文件不生成事件；Checkpoint 恢复后成功注册的产物也按本事件通知。

**type** `string`  |  对象类型

`output_file.created.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`output_file.created.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`output_file.created.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`output_file.created.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`output_file.created.data.type`

事件类型，固定为 `output_file.created`。

**id** `string`  |  资源 ID

`output_file.created.data.id`

本次注册版本的 File API ID。

**file_path** `string`  |  文件路径

`output_file.created.data.file_path`

沙箱内 outputs 目录下的完整文件路径，以 `/mnt/session/outputs/` 开头，保留中文和子目录。

**session_id** `string`  |  Session ID

`output_file.created.data.session_id`

普通 Session 文件所属的 Session ID，与 `sandbox_instance_id` 互斥。文件事件必须携带恰好一种非空归属。

**sandbox_instance_id** `string`  |  沙箱实例 ID

`output_file.created.data.sandbox_instance_id`

共享沙箱实例 文件所属的实例 ID，与 `session_id` 互斥。即使只绑定一个 Session 也使用本字段；共享文件的通知数量不受 Session 绑定数影响。

---

### output_file.updated

> 沙箱内 `/mnt/session/outputs/` 目录下已注册产物的内容被替换（同名覆盖写）时触发。覆盖写会更换文件 ID；删除后重建按 `output_file.created` 事件通知。

**type** `string`  |  对象类型

`output_file.updated.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`output_file.updated.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`output_file.updated.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`output_file.updated.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`output_file.updated.data.type`

事件类型，固定为 `output_file.updated`。

**id** `string`  |  资源 ID

`output_file.updated.data.id`

本次注册版本的 File API ID。更新后 ID 改变，删除后重建不会被误判去重。

**file_path** `string`  |  文件路径

`output_file.updated.data.file_path`

沙箱内 outputs 目录下的完整文件路径，以 `/mnt/session/outputs/` 开头，保留中文和子目录。

**session_id** `string`  |  Session ID

`output_file.updated.data.session_id`

普通 Session 文件所属的 Session ID，与 `sandbox_instance_id` 互斥。文件事件必须携带恰好一种非空归属。

**sandbox_instance_id** `string`  |  沙箱实例 ID

`output_file.updated.data.sandbox_instance_id`

共享沙箱实例 文件所属的实例 ID，与 `session_id` 互斥。即使只绑定一个 Session 也使用本字段；共享文件的通知数量不受 Session 绑定数影响。

---

### output_file.deleted

> 沙箱内 `/mnt/session/outputs/` 目录下已注册产物被删除时触发，包括删除 Session 或产物存储过期导致的删除。产物已不存在时不生成事件。

**type** `string`  |  对象类型

`output_file.deleted.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`output_file.deleted.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`output_file.deleted.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`output_file.deleted.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`output_file.deleted.data.type`

事件类型，固定为 `output_file.deleted`。

**id** `string`  |  资源 ID

`output_file.deleted.data.id`

删除前已注册版本的 File API ID。

**file_path** `string`  |  文件路径

`output_file.deleted.data.file_path`

沙箱内 outputs 目录下的完整文件路径，以 `/mnt/session/outputs/` 开头，保留中文和子目录。

**session_id** `string`  |  Session ID

`output_file.deleted.data.session_id`

普通 Session 文件所属的 Session ID，与 `sandbox_instance_id` 互斥。文件事件必须携带恰好一种非空归属。

**sandbox_instance_id** `string`  |  沙箱实例 ID

`output_file.deleted.data.sandbox_instance_id`

共享沙箱实例 文件所属的实例 ID，与 `session_id` 互斥。即使只绑定一个 Session 也使用本字段；共享文件的通知数量不受 Session 绑定数影响。

---

### webhook.test

> 调用发送 Webhook 测试事件接口时生成。该事件不可订阅，只向目标接入点投递一次。

**type** `string`  |  对象类型

`webhook.test.type`

对象类型，固定为 `event`。

**id** `string`  |  事件 ID

`webhook.test.id`

Webhook 事件 ID，以 `whe-` 开头。该值与 `webhook-id` 请求头一致，用于幂等去重。

**created_at** `string`  |  发生时间

`webhook.test.created_at`

事件发生时间，采用 RFC 3339 格式。测试事件返回生成时间。

**data** `object`  |  事件数据

`webhook.test.data`

事件类型、资源 ID 和该事件需要的关联上下文。

**type** `string`  |  事件类型

`webhook.test.data.type`

事件类型，固定为 `webhook.test`。

**id** `string`  |  资源 ID

`webhook.test.data.id`

被测试的 Webhook 接入点 ID。

---

---

<a id="doc-2555957"></a>

## Vaults / 创建保管库

> 来源：[https://docs.volcengine.com/docs/82379/2555957?lang=zh](https://docs.volcengine.com/docs/82379/2555957?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/vaults`

创建保管库，用于集中管理 Session 运行时需要使用的凭证。保管库本身不存储密文，密文保存在其中的各条凭证内。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Body 参数

**display_name** `string` `必选`  |  保管库展示名

保管库的展示名称，用于在保管库列表和详情中识别该保管库。

**metadata** `object`  |  自定义元数据

用于分类或关联业务信息的字符串键值对。最多 16 对；键长度为 1～64 个字符，值最长 512 个字符。

> **说明**

> 用户级凭证场景推荐使用 `external_user_id` 键存储客户产品侧的用户唯一标识，用于将保管库与终端用户建立映射。例如 `{"external_user_id": "usr_abc123"}`。

**scene** `string` `默认值 default`  |  保管库场景

用于标记保管库的使用场景。

* `default`：普通业务场景。

* `dreams`：记忆整理场景。

## 响应参数

**created_at** `string`  |  创建时间

保管库的创建时间，采用 RFC 3339 格式。

**display_name** `string`  |  保管库展示名

保管库的展示名称，用于识别该保管库。

**id** `string`  |  保管库 ID

保管库 ID，以 `vlt-` 开头。

**type** `string`  |  对象类型

表示当前对象是一个保管库。

取值固定为 `vault`。

**updated_at** `string`  |  更新时间

保管库最后一次更新的时间，采用 RFC 3339 格式。

**metadata** `object`  |  自定义元数据

为保管库设置的字符串键值对，可用于分类或关联业务信息。未设置时返回 `null`。

**scene** `string`  |  保管库场景

保管库的使用场景。

* `default`：普通业务场景。

* `dreams`：记忆整理场景。

---

<a id="doc-2555958"></a>

## Vaults / 查询保管库列表

> 来源：[https://docs.volcengine.com/docs/82379/2555958?lang=zh](https://docs.volcengine.com/docs/82379/2555958?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/vaults`

查询当前项目中的保管库列表，结果按创建时间降序排列。

根据响应中是否包含 `next_page` 判断是否有更多结果：

* 包含 `next_page` 时，将该值原样传入下一次请求的 `page`。

* 不包含 `next_page` 时，表示没有更多结果，停止分页查询。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**limit** `integer` `默认值 20`  |  每页数量

每页返回的保管库数量。

**取值范围**：`[1, 100]`

**metadata** `string`  |  元数据过滤条件

按保管库的元数据过滤，传入 JSON 对象字符串。多个键值对之间为 AND 关系，所有键值对都匹配的保管库才会返回。

* 示例：`metadata={"env":"prod","team":"agent-infra"}`。

* 值必须是字符串；传入非法 JSON 或非字符串值时返回 400。

* 省略或传空值时不过滤。

**page** `string`  |  下一页标识

用于告诉服务端从上一页结束的位置继续返回数据。该值由服务端生成，不是页码。

首次请求 `GET /api/v3/vaults?limit=20` 时不传 `page`。后续翻页规则如下：

* 响应返回 `"next_page": "<NEXT_PAGE>"` 时，将该值传入下一次请求：`GET /api/v3/vaults?limit=20&page=<NEXT_PAGE>`。

* 响应不包含 `next_page` 时，表示没有更多结果。

不要自行生成或修改该值。

**scene** `string`  |  保管库场景

按保管库的使用场景过滤。省略或传空值时不过滤。

* `default`：普通业务场景。

* `dreams`：记忆整理场景。

传入其他值不会报错；没有匹配的场景时返回空列表。

## 响应参数

**data** `object[]`  |  保管库列表

查询到的保管库列表。

**created_at** `string`  |  创建时间

`data.created_at`

保管库的创建时间，采用 RFC 3339 格式。

**display_name** `string`  |  保管库展示名

`data.display_name`

保管库的展示名称，用于识别该保管库。

**id** `string`  |  保管库 ID

`data.id`

保管库 ID，以 `vlt-` 开头。

**type** `string`  |  对象类型

`data.type`

表示当前对象是一个保管库。

取值固定为 `vault`。

**updated_at** `string`  |  更新时间

`data.updated_at`

保管库最后一次更新的时间，采用 RFC 3339 格式。

**metadata** `object`  |  自定义元数据

`data.metadata`

为保管库设置的字符串键值对，可用于分类或关联业务信息。未设置时返回 `null`。

**scene** `string`  |  保管库场景

`data.scene`

保管库的使用场景。

* `default`：普通业务场景。

* `dreams`：记忆整理场景。

**next_page** `string`  |  下一页标识

下一页标识。无更多数据时不返回；后续请求需将该值原样作为 `page` 传入。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询保管库列表\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/vaults?limit=20\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"vlt-01hx3z9r0w8n3p5q6s7t8v9x40\\\",\\n      \\\"type\\\": \\\"vault\\\",\\n      \\\"display_name\\\": \\\"Agent Infra · 生产凭证\\\",\\n      \\\"metadata\\\": {\\n        \\\"team\\\": \\\"agent-infra\\\",\\n        \\\"env\\\": \\\"prod\\\"\\n      },\\n      \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"page_xxxxxxxx\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"UIRYUnqe\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\npage = client.vaults.list(limit=20)\\nprint(page)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"vlt-01hx3z9r0w8n3p5q6s7t8v9x40\\\",\\n      \\\"type\\\": \\\"vault\\\",\\n      \\\"display_name\\\": \\\"Agent Infra · 生产凭证\\\",\\n      \\\"metadata\\\": {\\n        \\\"team\\\": \\\"agent-infra\\\",\\n        \\\"env\\\": \\\"prod\\\"\\n      },\\n      \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"page_xxxxxxxx\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"m77FrHXM\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.vault.ListVaultsResponse;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        ListVaultsResponse page = service.listVaults(20, null);\\n        System.out.println(page);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"vlt-01hx3z9r0w8n3p5q6s7t8v9x40\\\",\\n      \\\"type\\\": \\\"vault\\\",\\n      \\\"display_name\\\": \\\"Agent Infra · 生产凭证\\\",\\n      \\\"metadata\\\": {\\n        \\\"team\\\": \\\"agent-infra\\\",\\n        \\\"env\\\": \\\"prod\\\"\\n      },\\n      \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"page_xxxxxxxx\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"B5csH6ov\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tvaultmodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/vault\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresp, err := client.ListVaults(ctx, &vaultmodel.VaultsListParams{\\n\\t\\tLimit: vaultmodel.NewOptInt32(20),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(resp)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"vlt-01hx3z9r0w8n3p5q6s7t8v9x40\\\",\\n      \\\"type\\\": \\\"vault\\\",\\n      \\\"display_name\\\": \\\"Agent Infra · 生产凭证\\\",\\n      \\\"metadata\\\": {\\n        \\\"team\\\": \\\"agent-infra\\\",\\n        \\\"env\\\": \\\"prod\\\"\\n      },\\n      \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"page_xxxxxxxx\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"XnSODANM\"}],\"key\":\"HfuTUC89\"}]}"} />);
```

---

<a id="doc-2555959"></a>

## Vaults / 查询保管库详情

> 来源：[https://docs.volcengine.com/docs/82379/2555959?lang=zh](https://docs.volcengine.com/docs/82379/2555959?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}`

查询指定保管库的详细信息。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**vault_id** `string` `必选`  |  保管库 ID

保管库 ID，以 `vlt-` 开头。

## 响应参数

**created_at** `string`  |  创建时间

保管库的创建时间，采用 RFC 3339 格式。

**display_name** `string`  |  保管库展示名

保管库的展示名称，用于识别该保管库。

**id** `string`  |  保管库 ID

保管库 ID，以 `vlt-` 开头。

**scene** `string`  |  保管库场景

保管库的使用场景。

* `default`：普通业务场景。

* `dreams`：记忆整理场景。

**type** `string`  |  对象类型

表示当前对象是一个保管库。

取值固定为 `vault`。

**updated_at** `string`  |  更新时间

保管库最后一次更新的时间，采用 RFC 3339 格式。

**metadata** `object`  |  自定义元数据

为保管库设置的字符串键值对，可用于分类或关联业务信息。未设置时返回 `null`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询保管库详情\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<VAULT_ID>\\\",\\n  \\\"type\\\": \\\"vault\\\",\\n  \\\"display_name\\\": \\\"Agent Infra · 生产凭证\\\",\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"env\\\": \\\"prod\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"mhkYkPxR\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nvault = client.vaults.retrieve(\\\"<VAULT_ID>\\\")\\nprint(vault)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<VAULT_ID>\\\",\\n  \\\"type\\\": \\\"vault\\\",\\n  \\\"display_name\\\": \\\"Agent Infra · 生产凭证\\\",\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"env\\\": \\\"prod\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"EVQcWLlM\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.vault.Vault;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Vault vault = service.getVault(\\\"<VAULT_ID>\\\");\\n        System.out.println(vault);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<VAULT_ID>\\\",\\n  \\\"type\\\": \\\"vault\\\",\\n  \\\"display_name\\\": \\\"Agent Infra · 生产凭证\\\",\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"env\\\": \\\"prod\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"xduiwedg\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tvault, err := client.GetVault(ctx, \\\"<VAULT_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(vault)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<VAULT_ID>\\\",\\n  \\\"type\\\": \\\"vault\\\",\\n  \\\"display_name\\\": \\\"Agent Infra · 生产凭证\\\",\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"env\\\": \\\"prod\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"C1wijPn6\"}],\"key\":\"jUoEhdsq\"}]}"} />);
```

---

<a id="doc-2555960"></a>

## Vaults / 更新保管库

> 来源：[https://docs.volcengine.com/docs/82379/2555960?lang=zh](https://docs.volcengine.com/docs/82379/2555960?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}`

更新指定保管库的展示名称或自定义元数据。请求体为空，或者只传入空的 `metadata` 对象时，服务端返回当前保管库信息，不修改数据或更新时间。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**vault_id** `string` `必选`  |  保管库 ID

保管库 ID，以 `vlt-` 开头。

### Body 参数

**display_name** `string`  |  保管库展示名

保管库的展示名称，用于在保管库列表和详情中识别该保管库。省略时保留原值。

**metadata** `object`  |  自定义元数据

用于分类或关联业务信息的字符串键值对：

* 省略或传入空对象时，保留全部原值。

* 提供非空值时，新增或覆盖对应键。

* 值为空字符串时，删除对应键。

更新后最多 16 对；键长度为 1～64 个字符，值最长 512 个字符。

## 响应参数

**created_at** `string`  |  创建时间

保管库的创建时间，采用 RFC 3339 格式。

**display_name** `string`  |  保管库展示名

保管库的展示名称，用于识别该保管库。

**id** `string`  |  保管库 ID

保管库 ID，以 `vlt-` 开头。

**scene** `string`  |  保管库场景

保管库的使用场景。

* `default`：普通业务场景。

* `dreams`：记忆整理场景。

**type** `string`  |  对象类型

表示当前对象是一个保管库。

取值固定为 `vault`。

**updated_at** `string`  |  更新时间

保管库最后一次更新的时间，采用 RFC 3339 格式。

**metadata** `object`  |  自定义元数据

为保管库设置的字符串键值对，可用于分类或关联业务信息。未设置时返回 `null`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"更新保管库\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d @- <<'EOF'\\n{\\n  \\\"display_name\\\": \\\"Agent Infra · 生产凭证 (2026H2)\\\",\\n  \\\"metadata\\\": {\\n    \\\"env\\\": \\\"prod\\\",\\n    \\\"review_cycle\\\": \\\"2026H2\\\"\\n  }\\n}\\nEOF\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<VAULT_ID>\\\",\\n  \\\"type\\\": \\\"vault\\\",\\n  \\\"display_name\\\": \\\"Agent Infra · 生产凭证 (2026H2)\\\",\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"env\\\": \\\"prod\\\",\\n    \\\"review_cycle\\\": \\\"2026H2\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"bOziUP46\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nvault = client.vaults.update(\\n    \\\"<VAULT_ID>\\\",\\n    display_name=\\\"Agent Infra · 生产凭证 (2026H2)\\\",\\n    metadata={\\\"env\\\": \\\"prod\\\", \\\"review_cycle\\\": \\\"2026H2\\\"},\\n)\\nprint(vault)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<VAULT_ID>\\\",\\n  \\\"type\\\": \\\"vault\\\",\\n  \\\"display_name\\\": \\\"Agent Infra · 生产凭证 (2026H2)\\\",\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"env\\\": \\\"prod\\\",\\n    \\\"review_cycle\\\": \\\"2026H2\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"ZRYDV3FY\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.vault.UpdateVaultRequest;\\nimport com.volcengine.ark.runtime.models.vault.Vault;\\nimport com.volcengine.ark.runtime.service.ArkService;\\nimport java.util.HashMap;\\nimport java.util.Map;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Map<String, String> metadata = new HashMap<>();\\n        metadata.put(\\\"env\\\", \\\"prod\\\");\\n        metadata.put(\\\"review_cycle\\\", \\\"2026H2\\\");\\n        Vault vault = service.updateVault(\\n                \\\"<VAULT_ID>\\\",\\n                UpdateVaultRequest.builder()\\n                        .displayName(\\\"Agent Infra · 生产凭证 (2026H2)\\\")\\n                        .metadata(metadata)\\n                        .build());\\n        System.out.println(vault);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<VAULT_ID>\\\",\\n  \\\"type\\\": \\\"vault\\\",\\n  \\\"display_name\\\": \\\"Agent Infra · 生产凭证 (2026H2)\\\",\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"env\\\": \\\"prod\\\",\\n    \\\"review_cycle\\\": \\\"2026H2\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"kKEQj8l2\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tvaultmodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/vault\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tvault, err := client.UpdateVault(ctx, \\\"<VAULT_ID>\\\", &vaultmodel.UpdateVaultRequest{\\n\\t\\tDisplayName: vaultmodel.NewOptString(\\\"Agent Infra · 生产凭证 (2026H2)\\\"),\\n\\t\\tMetadata: vaultmodel.NewOptUpdateVaultRequestMetadata(\\n\\t\\t\\tvaultmodel.UpdateVaultRequestMetadata{\\n\\t\\t\\t\\t\\\"env\\\":          \\\"prod\\\",\\n\\t\\t\\t\\t\\\"review_cycle\\\": \\\"2026H2\\\",\\n\\t\\t\\t},\\n\\t\\t),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(vault)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<VAULT_ID>\\\",\\n  \\\"type\\\": \\\"vault\\\",\\n  \\\"display_name\\\": \\\"Agent Infra · 生产凭证 (2026H2)\\\",\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"env\\\": \\\"prod\\\",\\n    \\\"review_cycle\\\": \\\"2026H2\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"mVRIIDix\"}],\"key\":\"nvS6wU76\"}]}"} />);
```

---

<a id="doc-2555961"></a>

## Vaults / 删除保管库

> 来源：[https://docs.volcengine.com/docs/82379/2555961?lang=zh](https://docs.volcengine.com/docs/82379/2555961?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}`

删除指定保管库及其中的全部凭证。

> **警告**

> 删除保管库会同时删除其中的全部凭证。

> 删除后无法恢复保管库或凭证，后续运行也无法再使用这些凭证。

> 删除前，确认业务不再使用该保管库。

保管库仍被 `running` 状态的 Session 引用时，返回 HTTP 409 `Conflict`。请先中断相关 Session 并等待其不再处于 `running` 状态，或等待本轮对话运行结束后重试。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/ark/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**vault_id** `string` `必选`  |  保管库 ID

保管库 ID，以 `vlt-` 开头。

## 响应参数

**id** `string`  |  保管库 ID

已删除的保管库 ID，以 `vlt-` 开头，与路径参数中的值相同。

**type** `string`  |  对象类型

表示当前对象是一个已删除的保管库记录。

取值固定为 `vault_deleted`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"删除保管库\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X DELETE \\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vlt-example\\\",\\n  \\\"type\\\": \\\"vault_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"bFRWRaNA\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nresponse = client.vaults.delete(\\\"<VAULT_ID>\\\")\\nprint(response)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vlt-example\\\",\\n  \\\"type\\\": \\\"vault_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"whyL09sr\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Object response = service.deleteVault(\\\"<VAULT_ID>\\\");\\n        System.out.println(response);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vlt-example\\\",\\n  \\\"type\\\": \\\"vault_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"Wx4PnNjQ\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresponse, err := client.DeleteVault(ctx, \\\"<VAULT_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(response)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vlt-example\\\",\\n  \\\"type\\\": \\\"vault_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"aRPnlcJi\"}],\"key\":\"ib65DMdr\"}]}"} />);
```

---

<a id="doc-2555962"></a>

## Vaults / 凭证管理 / 创建凭证

> 来源：[https://docs.volcengine.com/docs/82379/2555962?lang=zh](https://docs.volcengine.com/docs/82379/2555962?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}/credentials`

在指定保管库中创建凭证。创建成功后，可通过返回的凭证 ID 查询、更新或删除该凭证。

每个保管库最多包含 100 条凭证，超出时返回 HTTP 409 `Conflict`。

通过 `auth.type` 选择鉴权方式：

* `mcp_oauth`：使用 OAuth 访问令牌连接 MCP 服务。

* `static_bearer`：使用静态 Bearer 令牌连接 MCP 服务。

* `mcp_static`：将静态密钥注入 MCP 请求，支持请求头或查询参数等注入位置。

* `environment_variable`：通过环境变量向运行环境注入凭证。

* `env_oauth`：使用 OAuth 访问令牌，并通过环境变量向运行环境注入该令牌。

响应不返回以下密文字段：`access_token`、`token`、`secret_value`、`refresh_token` 和 `client_secret`。

本接口不支持幂等键，服务端不会自动识别或合并重复的创建请求。

如果创建请求超时，请先查询凭证列表，确认目标凭证是否已经创建，再决定是否重试。直接重试相同目标的创建请求会返回 HTTP 409 `Conflict`，且响应不包含已有凭证 ID。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**vault_id** `string` `必选`  |  保管库 ID

保管库 ID，以 `vlt-` 开头。

### Body 参数

**auth** `object` `必选`  |  鉴权配置

用于配置凭证的鉴权方式。根据 `type` 的值填写对应字段。

> **注意**

> 创建 `mcp_oauth`、`static_bearer` 或 `mcp_static` 凭证时，服务端会同步访问目标 MCP 服务：

* > 返回内容不符合 MCP 协议时，返回 HTTP 424 `MCPInvalidResponse`。

* > MCP 服务返回 5xx 或连接异常时，返回 HTTP 424 `UpstreamUnavailable`。

* > 校验失败时，不创建凭证。

> 同一保管库中的 MCP 凭证不能使用相同的 `mcp_server_url`，重复时返回 HTTP 409 `Conflict`。

MCP OAuth 凭证 `object`

调用方提供 OAuth 访问令牌和 MCP 服务地址，用于连接指定的 MCP 服务。

提供 `expires_at` 和 `refresh` 后，服务端在 Session 使用该凭据时自动刷新访问令牌。

**access_token** `string` `必选`  |  访问令牌

`auth.access_token`

用于访问 MCP 服务的 OAuth 访问令牌。

**mcp_server_url** `string` `必选`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

* 必须使用 HTTPS，不能包含用户信息，也不能指向本地或私有网络地址。

* URL 中 `#` 后的片段不参与请求，服务端保存时会移除该片段。

* 创建后不可修改。

**type** `string` `必选`  |  鉴权类型

`auth.type`

选择使用 OAuth 访问令牌连接 MCP 服务。

取值固定为 `mcp_oauth`。

**expires_at** `string`  |  过期时间

`auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。启用自动刷新时，与 `refresh` 一起提供；省略时，服务端无法判断主动刷新时机。

**refresh** `object`  |  访问令牌刷新

`auth.refresh`

用于在 Session 使用该凭据且访问令牌进入 `expires_at` 前 5 分钟刷新窗口时自动获取新令牌。

必须与 `expires_at` 同时配置。省略 `refresh` 时，服务端不会自动刷新访问令牌。

**client_id** `string`  |  客户端 ID

`auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。请求中包含 `refresh` 时必填。

**refresh_token** `string`  |  刷新令牌

`auth.refresh.refresh_token`

用于向 OAuth 令牌端点获取新访问令牌的刷新令牌。请求中包含 `refresh` 时必填。

**resource** `string`  |  资源标识

`auth.refresh.resource`

OAuth 授权请求对应的资源标识。

**scope** `string`  |  授权范围

`auth.refresh.scope`

OAuth 服务支持的授权范围。

* 多个范围通常使用空格分隔，例如 `read write`。

* 具体取值以 OAuth 服务提供方为准。

* 省略时，服务端刷新令牌时不传入 `scope`。

**token_endpoint** `string`  |  OAuth 令牌端点

`auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。请求中包含 `refresh` 时必填。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。

**type** `string` `必选`  |  鉴权方式

`auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交 `client_id` 和 `client_secret`。

* `client_secret_post`：在请求体中提交 `client_id` 和 `client_secret`。

**client_secret** `string`  |  客户端密钥

`auth.refresh.token_endpoint_auth.client_secret`

OAuth 客户端密钥。

* `type` 为 `client_secret_basic` 或 `client_secret_post` 时必填。

* `type` 为 `none` 时必须省略。

静态 Bearer 令牌凭证 `object`

调用方提供静态 Bearer 令牌，用于连接指定的 MCP 服务。

**mcp_server_url** `string` `必选`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

* 必须使用 HTTPS，不能包含用户信息，也不能指向本地或私有网络地址。

* URL 中 `#` 后的片段不参与请求，服务端保存时会移除该片段。

* 创建后不可修改。

**token** `string` `必选`  |  Bearer 令牌

`auth.token`

用于访问 MCP 服务的静态 Bearer 令牌。

**type** `string` `必选`  |  鉴权类型

`auth.type`

选择使用静态 Bearer 令牌连接 MCP 服务。

取值固定为 `static_bearer`。

MCP 静态凭证 `object`

调用方提供静态密钥及其注入方式，用于鉴权发往指定 MCP 服务的请求。

**mcp_server_url** `string` `必选`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

* 必须使用 HTTPS，不能包含用户信息，也不能指向本地或私有网络地址。

* URL 中 `#` 后的片段不参与请求，服务端保存时会移除该片段。

* 创建后不可修改。

**token** `string` `必选`  |  密钥值

`auth.token`

注入 MCP 请求的静态密钥。

不要包含 `Bearer` 前缀；`injection_type` 为 `bearer` 时，请求头使用 `Authorization: Bearer <token>`。

**type** `string` `必选`  |  鉴权类型

`auth.type`

选择将静态密钥注入 MCP 请求。通过 `injection_type` 指定请求头或查询参数等注入位置。

取值固定为 `mcp_static`。

**injection_name** `string`  |  注入名

`auth.injection_name`

自定义请求头名称或查询参数名。

* `injection_type` 为 `header` 时，必须传入该字段。请求头名称必须符合 HTTP token 规则，且不能使用 `Authorization`、`Host`、`Content-Length`、`Cookie` 或 `Proxy-Authorization`；传入这些名称会返回 HTTP 400 `InvalidParameter`。

* `injection_type` 为 `query` 时，必须传入该字段。该字段必须是单个参数名，不能包含 `?`、`&` 或 `=`。

* `injection_type` 为 `bearer` 时，不能传入该字段。

**injection_type** `string` `默认值 bearer`  |  注入方式

`auth.injection_type`

密钥注入到出向 MCP 请求的方式：

* `bearer`：使用 `Authorization: Bearer <token>`，且不能传入 `injection_name`。

* `header`：使用 `injection_name` 指定的自定义请求头名称。

* `query`：使用 `injection_name` 指定的 URL 查询参数名。

环境变量注入凭证 `object`

调用方提供环境变量名、凭证值和网络范围，用于向运行环境注入凭证。

**networking** `object` `必选`  |  网络范围

`auth.networking`

控制凭证可以注入的目标主机范围。

**type** `string` `必选`  |  网络范围类型

`auth.networking.type`

控制凭证可以注入的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`auth.networking.allowed_hosts`

`type` 为 `limited` 时必填，包含 1～16 个允许注入凭证的公网主机。

每项填写纯域名、通配域名或公网 IPv4 地址，例如 `api.example.com`、`*.example.com` 或 `192.0.2.1`。

不支持 URL、端口、路径、IPv6 地址或内网地址。`type` 为 `unrestricted` 时必须省略该字段。

**secret_name** `string` `必选`  |  环境变量名

`auth.secret_name`

向运行环境注入凭证时使用的环境变量名。名称必须匹配 `^[A-Za-z_][A-Za-z0-9_]*$`。

名称在当前保管库内必须唯一，重复时返回 HTTP 409 `Conflict`。创建后不可修改。

**secret_value** `string` `必选`  |  环境变量值

`auth.secret_value`

向运行环境注入的凭证值，不能为空，最大为 4096 字节。

**type** `string` `必选`  |  鉴权类型

`auth.type`

选择通过环境变量向运行环境注入凭证。

取值固定为 `environment_variable`。

环境 OAuth 凭证 `object`

调用方提供 OAuth 访问令牌、环境变量名和网络范围，用于向运行环境注入令牌。

提供 `expires_at` 和 `refresh` 后，服务端在 Session 使用该凭据时自动刷新访问令牌。

**access_token** `string` `必选`  |  访问令牌

`auth.access_token`

向运行环境注入并用于目标服务鉴权的 OAuth 访问令牌。

**networking** `object` `必选`  |  网络范围

`auth.networking`

控制访问令牌可以注入的目标主机范围。

**type** `string` `必选`  |  网络范围类型

`auth.networking.type`

控制凭证可以注入的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`auth.networking.allowed_hosts`

`type` 为 `limited` 时必填，包含 1～16 个允许注入凭证的公网主机。

每项填写纯域名、通配域名或公网 IPv4 地址，例如 `api.example.com`、`*.example.com` 或 `192.0.2.1`。

不支持 URL、端口、路径、IPv6 地址或内网地址。`type` 为 `unrestricted` 时必须省略该字段。

**secret_name** `string` `必选`  |  环境变量名

`auth.secret_name`

向运行环境注入访问令牌时使用的环境变量名。名称必须匹配 `^[A-Za-z_][A-Za-z0-9_]*$`。

名称在当前保管库内必须唯一，重复时返回 HTTP 409 `Conflict`。创建后不可修改。

**type** `string` `必选`  |  鉴权类型

`auth.type`

选择使用 OAuth 访问令牌，并通过环境变量向运行环境注入该令牌。

取值固定为 `env_oauth`。

**expires_at** `string`  |  过期时间

`auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。启用自动刷新时，与 `refresh` 一起提供；省略时，服务端无法判断主动刷新时机。

**provider_name** `string`  |  OAuth 服务标识

`auth.provider_name`

凭证关联的 OAuth 服务标识。仅 `auth.type=env_oauth` 支持。

**refresh** `object`  |  访问令牌刷新

`auth.refresh`

用于在 Session 使用该凭据且访问令牌进入 `expires_at` 前 5 分钟刷新窗口时自动获取新令牌。

启用自动刷新时，与 `expires_at` 一起提供；省略时，服务端不会自动刷新访问令牌。

**client_id** `string`  |  客户端 ID

`auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。请求中包含 `refresh` 时必填。

**refresh_token** `string`  |  刷新令牌

`auth.refresh.refresh_token`

用于向 OAuth 令牌端点获取新访问令牌的刷新令牌。请求中包含 `refresh` 时必填。

**resource** `string`  |  资源标识

`auth.refresh.resource`

OAuth 授权请求对应的资源标识。

**scope** `string`  |  授权范围

`auth.refresh.scope`

OAuth 服务支持的授权范围。

* 多个范围通常使用空格分隔，例如 `read write`。

* 具体取值以 OAuth 服务提供方为准。

* 省略时，服务端刷新令牌时不传入 `scope`。

**token_endpoint** `string`  |  OAuth 令牌端点

`auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。请求中包含 `refresh` 时必填。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。

**type** `string` `必选`  |  鉴权方式

`auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交 `client_id` 和 `client_secret`。

* `client_secret_post`：在请求体中提交 `client_id` 和 `client_secret`。

**client_secret** `string`  |  客户端密钥

`auth.refresh.token_endpoint_auth.client_secret`

OAuth 客户端密钥。

* `type` 为 `client_secret_basic` 或 `client_secret_post` 时必填。

* `type` 为 `none` 时必须省略。

**display_name** `string` `必选`  |  凭证展示名

凭证的展示名称，用于在凭证列表和详情中识别该凭证。

**metadata** `object`  |  自定义元数据

用于分类或关联业务信息的字符串键值对。创建时保存本次提供的完整对象，最多 16 对；键长度为 1～64 个字符，值最长 512 个字符。

## 响应参数

**auth** `object`  |  鉴权配置

凭证的鉴权方式及可公开返回的配置。字段结构由 `type` 决定，响应只返回与 `type` 匹配的一种结构。

MCP OAuth 凭证 `object`

服务端返回 MCP OAuth 凭证的鉴权类型和 MCP 服务地址。配置自动刷新时，还返回访问令牌过期时间和用于刷新访问令牌的字段。

响应不返回访问令牌、刷新令牌或客户端密钥。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证使用 OAuth 访问令牌连接 MCP 服务。

取值固定为 `mcp_oauth`。

**expires_at** `string`  |  过期时间

`auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。Session 使用该凭据且访问令牌进入 5 分钟刷新窗口时，服务端尝试自动刷新。

**refresh** `object`  |  访问令牌刷新

`auth.refresh`

服务端返回用于刷新访问令牌的字段，不返回刷新令牌或客户端密钥。

**client_id** `string`  |  客户端 ID

`auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。

**resource** `string`  |  资源标识

`auth.refresh.resource`

OAuth 授权请求对应的资源标识。

**scope** `string`  |  授权范围

`auth.refresh.scope`

OAuth 令牌允许访问的权限范围。

**token_endpoint** `string`  |  OAuth 令牌端点

`auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。

**type** `string`  |  鉴权方式

`auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交客户端信息。

* `client_secret_post`：在请求体中提交客户端信息。

静态 Bearer 令牌凭证 `object`

服务端返回静态 Bearer 令牌凭证的公开配置，不返回令牌。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证使用静态 Bearer 令牌连接 MCP 服务。

取值固定为 `static_bearer`。

MCP 静态凭证 `object`

服务端返回 MCP 静态凭证的公开注入配置，不返回密钥值。

**injection_type** `string`  |  注入方式

`auth.injection_type`

服务端返回的密钥注入方式：

* `bearer`：通过 `Authorization: Bearer <token>` 请求头注入。

* `header`：通过 `injection_name` 指定的自定义请求头注入。

* `query`：通过 `injection_name` 指定的 URL 查询参数注入。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证会将静态密钥注入 MCP 请求，注入位置由 `injection_type` 指定。

取值固定为 `mcp_static`。

**injection_name** `string`  |  注入名

`auth.injection_name`

自定义请求头名称或查询参数名。`injection_type` 为 `header` 或 `query` 时返回该字段；`injection_type` 为 `bearer` 时不返回。

环境变量注入凭证 `object`

服务端返回环境变量凭证的公开注入配置，不返回环境变量值。

**networking** `object`  |  网络范围

`auth.networking`

凭证可注入的目标主机范围。

**type** `string`  |  网络范围类型

`auth.networking.type`

凭证的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`auth.networking.allowed_hosts`

`type` 为 `limited` 时返回允许注入凭证的公网主机列表，每项为纯域名、通配域名或公网 IPv4 地址。`type` 为 `unrestricted` 时不返回。

**secret_name** `string`  |  环境变量名

`auth.secret_name`

向运行环境注入凭证时使用的环境变量名。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证通过环境变量向运行环境注入凭证。

取值固定为 `environment_variable`。

环境 OAuth 凭证 `object`

服务端返回环境 OAuth 凭证的鉴权类型、环境变量名和网络范围。配置自动刷新时，还返回访问令牌过期时间和用于刷新访问令牌的字段。

响应不返回访问令牌、刷新令牌或客户端密钥。

**networking** `object`  |  网络范围

`auth.networking`

访问令牌可注入的目标主机范围。

**type** `string`  |  网络范围类型

`auth.networking.type`

凭证的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`auth.networking.allowed_hosts`

`type` 为 `limited` 时返回允许注入凭证的公网主机列表，每项为纯域名、通配域名或公网 IPv4 地址。`type` 为 `unrestricted` 时不返回。

**secret_name** `string`  |  环境变量名

`auth.secret_name`

向运行环境注入访问令牌时使用的环境变量名。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证使用 OAuth 访问令牌，并通过环境变量向运行环境注入该令牌。

取值固定为 `env_oauth`。

**expires_at** `string`  |  过期时间

`auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。Session 使用该凭据且访问令牌进入 5 分钟刷新窗口时，服务端尝试自动刷新。

**provider_name** `string`  |  OAuth 服务标识

`auth.provider_name`

凭证关联的 OAuth 服务标识。仅 `auth.type=env_oauth` 支持。

**refresh** `object`  |  访问令牌刷新

`auth.refresh`

服务端返回用于刷新访问令牌的字段，不返回刷新令牌或客户端密钥。

**client_id** `string`  |  客户端 ID

`auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。

**resource** `string`  |  资源标识

`auth.refresh.resource`

OAuth 授权请求对应的资源标识。

**scope** `string`  |  授权范围

`auth.refresh.scope`

OAuth 令牌允许访问的权限范围。

**token_endpoint** `string`  |  OAuth 令牌端点

`auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。

**type** `string`  |  鉴权方式

`auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交客户端信息。

* `client_secret_post`：在请求体中提交客户端信息。

**created_at** `string`  |  创建时间

凭证的创建时间，采用 RFC 3339 格式。

**id** `string`  |  凭证 ID

凭证 ID，以 `vcrd-` 开头。

**type** `string`  |  对象类型

表示当前对象是一条保管库凭证。

取值固定为 `vault_credential`。

**updated_at** `string`  |  更新时间

凭证最后一次更新的时间，采用 RFC 3339 格式。

**vault_id** `string`  |  保管库 ID

凭证所属的保管库 ID，以 `vlt-` 开头。

**display_name** `string`  |  凭证展示名

凭证的展示名称，用于识别该凭证。

**metadata** `object`  |  自定义元数据

为凭证设置的字符串键值对，可用于分类或关联业务信息。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"创建凭证\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>/credentials\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d @- <<'EOF'\\n{\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"<MCP_SERVER_URL>\\\",\\n    \\\"token\\\": \\\"<STATIC_BEARER_TOKEN>\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\"\\n  }\\n}\\nEOF\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"<MCP_SERVER_URL>\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"s6ppLdVU\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\ncredential = client.vaults.credentials.create(\\n    \\\"<VAULT_ID>\\\",\\n    display_name=\\\"GitHub 只读 MCP\\\",\\n    auth={\\n        \\\"type\\\": \\\"static_bearer\\\",\\n        \\\"mcp_server_url\\\": \\\"<MCP_SERVER_URL>\\\",\\n        \\\"token\\\": \\\"<STATIC_BEARER_TOKEN>\\\",\\n    },\\n    metadata={\\\"team\\\": \\\"agent-infra\\\"},\\n)\\nprint(credential)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"<MCP_SERVER_URL>\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"253hauRg\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.vault.CreateCredentialRequest;\\nimport com.volcengine.ark.runtime.models.vault.Credential;\\nimport com.volcengine.ark.runtime.models.vault.CredentialAuth;\\nimport com.volcengine.ark.runtime.models.vault.CredentialAuthType;\\nimport com.volcengine.ark.runtime.service.ArkService;\\nimport java.util.Collections;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Credential credential = service.createCredential(\\n                \\\"<VAULT_ID>\\\",\\n                CreateCredentialRequest.builder()\\n                        .displayName(\\\"GitHub 只读 MCP\\\")\\n                        .metadata(Collections.singletonMap(\\\"team\\\", \\\"agent-infra\\\"))\\n                        .auth(CredentialAuth.builder()\\n                                .type(CredentialAuthType.STATIC_BEARER)\\n                                .mcpServerUrl(\\\"<MCP_SERVER_URL>\\\")\\n                                .token(\\\"<STATIC_BEARER_TOKEN>\\\")\\n                                .build())\\n                        .build());\\n        System.out.println(credential);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"<MCP_SERVER_URL>\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"T8vJfq56\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tvaultmodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/vault\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tcred, err := client.CreateCredential(ctx, \\\"<VAULT_ID>\\\", &vaultmodel.CreateCredentialRequest{\\n\\t\\tDisplayName: vaultmodel.NewOptString(\\\"GitHub 只读 MCP\\\"),\\n\\t\\tMetadata: vaultmodel.NewOptCreateCredentialRequestMetadata(\\n\\t\\t\\tvaultmodel.CreateCredentialRequestMetadata{\\\"team\\\": \\\"agent-infra\\\"},\\n\\t\\t),\\n\\t\\tAuth: vaultmodel.CredentialAuth{\\n\\t\\t\\tType:         vaultmodel.CredentialAuthTypeStaticBearer,\\n\\t\\t\\tMcpServerURL: vaultmodel.NewOptString(\\\"<MCP_SERVER_URL>\\\"),\\n\\t\\t\\tToken:        vaultmodel.NewOptString(\\\"<STATIC_BEARER_TOKEN>\\\"),\\n\\t\\t},\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(cred)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"<MCP_SERVER_URL>\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T08:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"EPxy6bB1\"}],\"key\":\"cSAJXzCX\"}]}"} />);
```

---

<a id="doc-2555963"></a>

## Vaults / 凭证管理 / 查询凭证列表

> 来源：[https://docs.volcengine.com/docs/82379/2555963?lang=zh](https://docs.volcengine.com/docs/82379/2555963?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}/credentials`

查询指定保管库中的凭证列表。结果按创建时间降序排列。

需要继续查询时，将响应中的 `next_page` 原样传入下一次请求的 `page`。响应不包含 `next_page` 时，表示没有更多结果。

已配置自动刷新的 OAuth 凭证会返回访问令牌过期时间和用于刷新访问令牌的非敏感字段。响应不返回以下密文字段：`access_token`、`token`、`secret_value`、`refresh_token` 和 `client_secret`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**vault_id** `string` `必选`  |  保管库 ID

保管库 ID，以 `vlt-` 开头。

### Query 参数

> 在 URL Query String 中传入。

**limit** `integer` `默认值 20`  |  每页数量

每页返回的凭证数量。

**取值范围**：`[1, 100]`

**page** `string`  |  下一页标识

用于告诉服务端从上一页结束的位置继续返回数据。该值由服务端生成，不是页码。

首次请求 `GET /api/v3/vaults/<VAULT_ID>/credentials?limit=20` 时不传 `page`。后续翻页规则如下：

* 响应返回 `"next_page": "<NEXT_PAGE>"` 时，将该值传入下一次请求：`GET /api/v3/vaults/<VAULT_ID>/credentials?limit=20&page=<NEXT_PAGE>`。

* 响应不包含 `next_page` 时，表示没有更多结果。

不要自行生成或修改该值。

## 响应参数

**data** `object[]`  |  凭证列表

查询到的凭证列表。

**auth** `object`  |  鉴权配置

`data.auth`

凭证的鉴权方式及可公开返回的配置。字段结构由 `type` 决定，响应只返回与 `type` 匹配的一种结构。

MCP OAuth 凭证 `object`

服务端返回 MCP OAuth 凭证的鉴权类型和 MCP 服务地址。配置自动刷新时，还返回访问令牌过期时间和用于刷新访问令牌的字段。

响应不返回访问令牌、刷新令牌或客户端密钥。

**mcp_server_url** `string`  |  MCP 服务器 URL

`data.auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`data.auth.type`

表示该凭证使用 OAuth 访问令牌连接 MCP 服务。

取值固定为 `mcp_oauth`。

**expires_at** `string`  |  过期时间

`data.auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。Session 使用该凭据且访问令牌进入 5 分钟刷新窗口时，服务端尝试自动刷新。

**refresh** `object`  |  访问令牌刷新

`data.auth.refresh`

服务端返回用于刷新访问令牌的字段，不返回刷新令牌或客户端密钥。

**client_id** `string`  |  客户端 ID

`data.auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。

**resource** `string`  |  资源标识

`data.auth.refresh.resource`

OAuth 授权请求对应的资源标识。

**scope** `string`  |  授权范围

`data.auth.refresh.scope`

OAuth 令牌允许访问的权限范围。

**token_endpoint** `string`  |  OAuth 令牌端点

`data.auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`data.auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。

**type** `string`  |  鉴权方式

`data.auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交客户端信息。

* `client_secret_post`：在请求体中提交客户端信息。

静态 Bearer 令牌凭证 `object`

服务端返回静态 Bearer 令牌凭证的公开配置，不返回令牌。

**mcp_server_url** `string`  |  MCP 服务器 URL

`data.auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`data.auth.type`

表示该凭证使用静态 Bearer 令牌连接 MCP 服务。

取值固定为 `static_bearer`。

MCP 静态凭证 `object`

服务端返回 MCP 静态凭证的公开注入配置，不返回密钥值。

**injection_type** `string`  |  注入方式

`data.auth.injection_type`

服务端返回的密钥注入方式：

* `bearer`：通过 `Authorization: Bearer <token>` 请求头注入。

* `header`：通过 `injection_name` 指定的自定义请求头注入。

* `query`：通过 `injection_name` 指定的 URL 查询参数注入。

**mcp_server_url** `string`  |  MCP 服务器 URL

`data.auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`data.auth.type`

表示该凭证会将静态密钥注入 MCP 请求，注入位置由 `injection_type` 指定。

取值固定为 `mcp_static`。

**injection_name** `string`  |  注入名

`data.auth.injection_name`

自定义请求头名称或查询参数名。`injection_type` 为 `header` 或 `query` 时返回该字段；`injection_type` 为 `bearer` 时不返回。

环境变量注入凭证 `object`

服务端返回环境变量凭证的公开注入配置，不返回环境变量值。

**networking** `object`  |  网络范围

`data.auth.networking`

凭证可注入的目标主机范围。

**type** `string`  |  网络范围类型

`data.auth.networking.type`

凭证的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`data.auth.networking.allowed_hosts`

`type` 为 `limited` 时返回允许注入凭证的公网主机列表，每项为纯域名、通配域名或公网 IPv4 地址。`type` 为 `unrestricted` 时不返回。

**secret_name** `string`  |  环境变量名

`data.auth.secret_name`

向运行环境注入凭证时使用的环境变量名。

**type** `string`  |  鉴权类型

`data.auth.type`

表示该凭证通过环境变量向运行环境注入凭证。

取值固定为 `environment_variable`。

环境 OAuth 凭证 `object`

服务端返回环境 OAuth 凭证的鉴权类型、环境变量名和网络范围。配置自动刷新时，还返回访问令牌过期时间和用于刷新访问令牌的字段。

响应不返回访问令牌、刷新令牌或客户端密钥。

**networking** `object`  |  网络范围

`data.auth.networking`

访问令牌可注入的目标主机范围。

**type** `string`  |  网络范围类型

`data.auth.networking.type`

凭证的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`data.auth.networking.allowed_hosts`

`type` 为 `limited` 时返回允许注入凭证的公网主机列表，每项为纯域名、通配域名或公网 IPv4 地址。`type` 为 `unrestricted` 时不返回。

**secret_name** `string`  |  环境变量名

`data.auth.secret_name`

向运行环境注入访问令牌时使用的环境变量名。

**type** `string`  |  鉴权类型

`data.auth.type`

表示该凭证使用 OAuth 访问令牌，并通过环境变量向运行环境注入该令牌。

取值固定为 `env_oauth`。

**expires_at** `string`  |  过期时间

`data.auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。Session 使用该凭据且访问令牌进入 5 分钟刷新窗口时，服务端尝试自动刷新。

**provider_name** `string`  |  OAuth 服务标识

`data.auth.provider_name`

凭证关联的 OAuth 服务标识。仅 `auth.type=env_oauth` 支持。

**refresh** `object`  |  访问令牌刷新

`data.auth.refresh`

服务端返回用于刷新访问令牌的字段，不返回刷新令牌或客户端密钥。

**client_id** `string`  |  客户端 ID

`data.auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。

**resource** `string`  |  资源标识

`data.auth.refresh.resource`

OAuth 授权请求对应的资源标识。

**scope** `string`  |  授权范围

`data.auth.refresh.scope`

OAuth 令牌允许访问的权限范围。

**token_endpoint** `string`  |  OAuth 令牌端点

`data.auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`data.auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。

**type** `string`  |  鉴权方式

`data.auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交客户端信息。

* `client_secret_post`：在请求体中提交客户端信息。

**created_at** `string`  |  创建时间

`data.created_at`

凭证的创建时间，采用 RFC 3339 格式。

**id** `string`  |  凭证 ID

`data.id`

凭证 ID，以 `vcrd-` 开头。

**type** `string`  |  对象类型

`data.type`

表示当前对象是一条保管库凭证。

取值固定为 `vault_credential`。

**updated_at** `string`  |  更新时间

`data.updated_at`

凭证最后一次更新的时间，采用 RFC 3339 格式。

**vault_id** `string`  |  保管库 ID

`data.vault_id`

凭证所属的保管库 ID，以 `vlt-` 开头。

**display_name** `string`  |  凭证展示名

`data.display_name`

凭证的展示名称，用于识别该凭证。

**metadata** `object`  |  自定义元数据

`data.metadata`

为凭证设置的字符串键值对，可用于分类或关联业务信息。

**next_page** `string`  |  下一页标识

下一页标识。无更多数据时不返回；后续请求需将该值原样作为 `page` 传入。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询凭证列表\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>/credentials?limit=20\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>/credentials?limit=20&page=<NEXT_PAGE>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"outputLanguage\":\"Bash\",\"key\":\"9V7QLjKi\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\nimport urllib.parse\\nimport urllib.request\\n\\nquery = urllib.parse.urlencode({\\\"limit\\\": 20})\\nreq = urllib.request.Request(\\n    \\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>/credentials?\\\" + query,\\n    headers={\\\"Authorization\\\": f\\\"Bearer {os.environ['ARK_API_KEY']}\\\"},\\n)\\n\\nwith urllib.request.urlopen(req) as resp:\\n    print(resp.read().decode())\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"vcrd-example\\\",\\n      \\\"type\\\": \\\"vault_credential\\\",\\n      \\\"vault_id\\\": \\\"vlt-example\\\",\\n      \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n      \\\"auth\\\": {\\n        \\\"type\\\": \\\"static_bearer\\\",\\n        \\\"mcp_server_url\\\": \\\"https://mcp.example.com/github\\\"\\n      },\\n      \\\"metadata\\\": {\\\"team\\\": \\\"agent-infra\\\"},\\n      \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"page_xxxxxxxx\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"YhJtL8IQ\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import okhttp3.OkHttpClient;\\nimport okhttp3.Request;\\nimport okhttp3.Response;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        Request req = new Request.Builder()\\n                .url(\\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>/credentials?limit=20\\\")\\n                .addHeader(\\\"Authorization\\\", \\\"Bearer \\\" + System.getenv(\\\"ARK_API_KEY\\\"))\\n                .build();\\n        try (Response resp = new OkHttpClient().newCall(req).execute()) {\\n            String responseBody = resp.body() == null ? \\\"\\\" : resp.body().string();\\n            if (!resp.isSuccessful()) {\\n                throw new IllegalStateException(\\n                        \\\"HTTP \\\" + resp.code() + \\\": \\\" + responseBody);\\n            }\\n            System.out.println(responseBody);\\n        }\\n\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"vcrd-example\\\",\\n      \\\"type\\\": \\\"vault_credential\\\",\\n      \\\"vault_id\\\": \\\"vlt-example\\\",\\n      \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n      \\\"auth\\\": {\\n        \\\"type\\\": \\\"static_bearer\\\",\\n        \\\"mcp_server_url\\\": \\\"https://mcp.example.com/github\\\"\\n      },\\n      \\\"metadata\\\": {\\\"team\\\": \\\"agent-infra\\\"},\\n      \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"page_xxxxxxxx\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"Cim8scCO\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"io\\\"\\n\\t\\\"net/http\\\"\\n\\t\\\"os\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n\\treq, err := http.NewRequestWithContext(\\n\\t\\tctx,\\n\\t\\thttp.MethodGet,\\n\\t\\t\\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>/credentials?limit=20\\\",\\n\\t\\tnil,\\n\\t)\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\treq.Header.Set(\\\"Authorization\\\", \\\"Bearer \\\"+os.Getenv(\\\"ARK_API_KEY\\\"))\\n\\tresp, err := http.DefaultClient.Do(req)\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tdefer resp.Body.Close()\\n\\tif resp.StatusCode >= http.StatusBadRequest {\\n\\t\\tbody, _ := io.ReadAll(resp.Body)\\n\\t\\tpanic(fmt.Sprintf(\\\"HTTP %d: %s\\\", resp.StatusCode, body))\\n\\t}\\n\\tif _, err := io.Copy(os.Stdout, resp.Body); err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println()\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"vcrd-example\\\",\\n      \\\"type\\\": \\\"vault_credential\\\",\\n      \\\"vault_id\\\": \\\"vlt-example\\\",\\n      \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n      \\\"auth\\\": {\\n        \\\"type\\\": \\\"static_bearer\\\",\\n        \\\"mcp_server_url\\\": \\\"https://mcp.example.com/github\\\"\\n      },\\n      \\\"metadata\\\": {\\\"team\\\": \\\"agent-infra\\\"},\\n      \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"page_xxxxxxxx\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"YNEO2Sta\"}],\"key\":\"iS078IaQ\"}]}"} />);
```

---

<a id="doc-2555964"></a>

## Vaults / 凭证管理 / 查询凭证详情

> 来源：[https://docs.volcengine.com/docs/82379/2555964?lang=zh](https://docs.volcengine.com/docs/82379/2555964?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}/credentials/{credential_id}`

查询指定凭证的详细信息。

已配置自动刷新的 OAuth 凭证会返回访问令牌过期时间和用于刷新访问令牌的非敏感字段。响应不返回以下密文字段：`access_token`、`token`、`secret_value`、`refresh_token` 和 `client_secret`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**credential_id** `string` `必选`  |  凭证 ID

凭证 ID，以 `vcrd-` 开头。

**vault_id** `string` `必选`  |  保管库 ID

保管库 ID，以 `vlt-` 开头。

## 响应参数

**auth** `object`  |  鉴权配置

凭证的鉴权方式及可公开返回的配置。字段结构由 `type` 决定，响应只返回与 `type` 匹配的一种结构。

MCP OAuth 凭证 `object`

服务端返回 MCP OAuth 凭证的鉴权类型和 MCP 服务地址。配置自动刷新时，还返回访问令牌过期时间和用于刷新访问令牌的字段。

响应不返回访问令牌、刷新令牌或客户端密钥。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证使用 OAuth 访问令牌连接 MCP 服务。

取值固定为 `mcp_oauth`。

**expires_at** `string`  |  过期时间

`auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。Session 使用该凭据且访问令牌进入 5 分钟刷新窗口时，服务端尝试自动刷新。

**refresh** `object`  |  访问令牌刷新

`auth.refresh`

服务端返回用于刷新访问令牌的字段，不返回刷新令牌或客户端密钥。

**client_id** `string`  |  客户端 ID

`auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。

**resource** `string`  |  资源标识

`auth.refresh.resource`

OAuth 授权请求对应的资源标识。

**scope** `string`  |  授权范围

`auth.refresh.scope`

OAuth 令牌允许访问的权限范围。

**token_endpoint** `string`  |  OAuth 令牌端点

`auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。

**type** `string`  |  鉴权方式

`auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交客户端信息。

* `client_secret_post`：在请求体中提交客户端信息。

静态 Bearer 令牌凭证 `object`

服务端返回静态 Bearer 令牌凭证的公开配置，不返回令牌。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证使用静态 Bearer 令牌连接 MCP 服务。

取值固定为 `static_bearer`。

MCP 静态凭证 `object`

服务端返回 MCP 静态凭证的公开注入配置，不返回密钥值。

**injection_type** `string`  |  注入方式

`auth.injection_type`

服务端返回的密钥注入方式：

* `bearer`：通过 `Authorization: Bearer <token>` 请求头注入。

* `header`：通过 `injection_name` 指定的自定义请求头注入。

* `query`：通过 `injection_name` 指定的 URL 查询参数注入。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证会将静态密钥注入 MCP 请求，注入位置由 `injection_type` 指定。

取值固定为 `mcp_static`。

**injection_name** `string`  |  注入名

`auth.injection_name`

自定义请求头名称或查询参数名。`injection_type` 为 `header` 或 `query` 时返回该字段；`injection_type` 为 `bearer` 时不返回。

环境变量注入凭证 `object`

服务端返回环境变量凭证的公开注入配置，不返回环境变量值。

**networking** `object`  |  网络范围

`auth.networking`

凭证可注入的目标主机范围。

**type** `string`  |  网络范围类型

`auth.networking.type`

凭证的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`auth.networking.allowed_hosts`

`type` 为 `limited` 时返回允许注入凭证的公网主机列表，每项为纯域名、通配域名或公网 IPv4 地址。`type` 为 `unrestricted` 时不返回。

**secret_name** `string`  |  环境变量名

`auth.secret_name`

向运行环境注入凭证时使用的环境变量名。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证通过环境变量向运行环境注入凭证。

取值固定为 `environment_variable`。

环境 OAuth 凭证 `object`

服务端返回环境 OAuth 凭证的鉴权类型、环境变量名和网络范围。配置自动刷新时，还返回访问令牌过期时间和用于刷新访问令牌的字段。

响应不返回访问令牌、刷新令牌或客户端密钥。

**networking** `object`  |  网络范围

`auth.networking`

访问令牌可注入的目标主机范围。

**type** `string`  |  网络范围类型

`auth.networking.type`

凭证的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`auth.networking.allowed_hosts`

`type` 为 `limited` 时返回允许注入凭证的公网主机列表，每项为纯域名、通配域名或公网 IPv4 地址。`type` 为 `unrestricted` 时不返回。

**secret_name** `string`  |  环境变量名

`auth.secret_name`

向运行环境注入访问令牌时使用的环境变量名。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证使用 OAuth 访问令牌，并通过环境变量向运行环境注入该令牌。

取值固定为 `env_oauth`。

**expires_at** `string`  |  过期时间

`auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。Session 使用该凭据且访问令牌进入 5 分钟刷新窗口时，服务端尝试自动刷新。

**provider_name** `string`  |  OAuth 服务标识

`auth.provider_name`

凭证关联的 OAuth 服务标识。仅 `auth.type=env_oauth` 支持。

**refresh** `object`  |  访问令牌刷新

`auth.refresh`

服务端返回用于刷新访问令牌的字段，不返回刷新令牌或客户端密钥。

**client_id** `string`  |  客户端 ID

`auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。

**resource** `string`  |  资源标识

`auth.refresh.resource`

OAuth 授权请求对应的资源标识。

**scope** `string`  |  授权范围

`auth.refresh.scope`

OAuth 令牌允许访问的权限范围。

**token_endpoint** `string`  |  OAuth 令牌端点

`auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。

**type** `string`  |  鉴权方式

`auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交客户端信息。

* `client_secret_post`：在请求体中提交客户端信息。

**created_at** `string`  |  创建时间

凭证的创建时间，采用 RFC 3339 格式。

**id** `string`  |  凭证 ID

凭证 ID，以 `vcrd-` 开头。

**type** `string`  |  对象类型

表示当前对象是一条保管库凭证。

取值固定为 `vault_credential`。

**updated_at** `string`  |  更新时间

凭证最后一次更新的时间，采用 RFC 3339 格式。

**vault_id** `string`  |  保管库 ID

凭证所属的保管库 ID，以 `vlt-` 开头。

**display_name** `string`  |  凭证展示名

凭证的展示名称，用于识别该凭证。

**metadata** `object`  |  自定义元数据

为凭证设置的字符串键值对，可用于分类或关联业务信息。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询凭证详情\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>/credentials/<CRED_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"https://mcp.example.com/github\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"PE7ZShdC\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\ncredential = client.vaults.credentials.retrieve(\\\"<VAULT_ID>\\\", \\\"<CRED_ID>\\\")\\nprint(credential)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"https://mcp.example.com/github\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"Qj10DExW\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.vault.Credential;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Credential credential = service.getCredential(\\\"<VAULT_ID>\\\", \\\"<CRED_ID>\\\");\\n        System.out.println(credential);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"https://mcp.example.com/github\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"nhYpmGfi\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tcred, err := client.GetCredential(ctx, \\\"<VAULT_ID>\\\", \\\"<CRED_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(cred)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"https://mcp.example.com/github\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T09:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"EC9nR31y\"}],\"key\":\"j1tXH6HL\"}]}"} />);
```

---

<a id="doc-2555965"></a>

## Vaults / 凭证管理 / 更新凭证

> 来源：[https://docs.volcengine.com/docs/82379/2555965?lang=zh](https://docs.volcengine.com/docs/82379/2555965?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}/credentials/{credential_id}`

更新指定凭证的展示信息、元数据或可轮换的鉴权信息。请求体不包含任何可更新字段时，接口返回当前凭证信息，不修改内容或更新时间。

对于 OAuth 凭证，可以轮换访问令牌、更新过期时间、启用自动刷新或更新自动刷新所需信息。省略的字段保留原值。

响应不返回以下密文字段：`access_token`、`token`、`secret_value`、`refresh_token` 和 `client_secret`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**credential_id** `string` `必选`  |  凭证 ID

凭证 ID，以 `vcrd-` 开头。

**vault_id** `string` `必选`  |  保管库 ID

保管库 ID，以 `vlt-` 开头。

### Body 参数

**auth** `object`  |  鉴权配置

用于更新凭证的鉴权信息。

* 省略时，保留全部原值。

* 提供时，只需填写 `type` 和需要修改的字段，其他未修改字段无需重复提供。

* `type` 用于标识当前凭证类型，必须与当前值一致。

> **注意**

> 更新 `mcp_static.token` 时，服务端会同步访问目标 MCP 服务：

* > 返回内容不符合 MCP 协议时，返回 HTTP 424 `MCPInvalidResponse`。

* > MCP 服务返回 5xx 或连接异常时，返回 HTTP 424 `UpstreamUnavailable`。

* > 校验失败时，不更新凭证。

MCP OAuth 凭证 `object`

用于更新 MCP OAuth 凭证，可轮换访问令牌、启用自动刷新或更新自动刷新所需信息。

**type** `string` `必选`  |  鉴权类型

`auth.type`

用于标识当前凭证为 MCP OAuth 类型。更新 `auth` 时必填，不能修改为其他类型。

取值固定为 `mcp_oauth`。

**access_token** `string`  |  访问令牌

`auth.access_token`

用于访问 MCP 服务的 OAuth 访问令牌。省略时保留原值，提供时整体替换。

**expires_at** `string`  |  过期时间

`auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。服务端根据该时间判断是否需要自动刷新；省略时保留原值，提供时整体替换。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。更新时无需提供；如果提供，必须与当前值一致，否则返回 HTTP 409 `Conflict`。

**refresh** `object`  |  访问令牌刷新

`auth.refresh`

用于启用或更新访问令牌自动刷新。启用自动刷新时，提供完整对象；已启用自动刷新后，只需提供需要更新的字段，未提供的字段保留原值。

**client_id** `string`  |  客户端 ID

`auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。启用自动刷新时必填；更新自动刷新信息时无需提供，如果提供则必须与当前值一致。

**refresh_token** `string`  |  刷新令牌

`auth.refresh.refresh_token`

用于向 OAuth 令牌端点获取新访问令牌的刷新令牌。启用自动刷新时必填；更新自动刷新信息时，省略该字段会保留原值，提供时会整体替换。

**resource** `string`  |  资源标识

`auth.refresh.resource`

OAuth 授权请求对应的资源标识。省略时保留原值，提供时整体替换。

**scope** `string`  |  授权范围

`auth.refresh.scope`

OAuth 令牌允许访问的权限范围。省略时保留原值，提供时整体替换。

**token_endpoint** `string`  |  OAuth 令牌端点

`auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。启用自动刷新时必填；更新自动刷新信息时无需提供，如果提供则必须与当前值一致。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。启用自动刷新时，根据鉴权方式提供完整对象；更新自动刷新信息时，仅更新显式传入的字段。

**type** `string` `必选`  |  鉴权方式

`auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交 `client_id` 和 `client_secret`。

* `client_secret_post`：在请求体中提交 `client_id` 和 `client_secret`。

**client_secret** `string`  |  客户端密钥

`auth.refresh.token_endpoint_auth.client_secret`

OAuth 客户端密钥。

* 启用自动刷新时，如果 `type` 为 `client_secret_basic` 或 `client_secret_post`，必须提供该字段；如果 `type` 为 `none`，必须省略该字段。

* 更新自动刷新信息时，省略该字段会保留原值，提供时会整体替换。

静态 Bearer 令牌凭证 `object`

用于更新静态 Bearer 令牌凭证，可轮换令牌但不能更改 MCP 服务地址。

**type** `string` `必选`  |  鉴权类型

`auth.type`

用于标识当前凭证为静态 Bearer 令牌类型。更新 `auth` 时必填，不能修改为其他类型。

取值固定为 `static_bearer`。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。更新时无需提供；如果提供，必须与当前值一致，否则返回 HTTP 409 `Conflict`。

**token** `string`  |  Bearer 令牌

`auth.token`

用于访问 MCP 服务的静态 Bearer 令牌。省略时保留原值，提供时整体替换。

MCP 静态凭证 `object`

用于更新 MCP 静态凭证，可轮换密钥但不能更改目标地址或注入方式。

**type** `string` `必选`  |  鉴权类型

`auth.type`

用于标识当前凭证为 MCP 静态密钥类型。更新 `auth` 时必填，不能修改为其他类型。

取值固定为 `mcp_static`。

**injection_name** `string`  |  注入名

`auth.injection_name`

自定义请求头名称或查询参数名。更新时无需提供；如果提供，必须与当前值一致，否则返回 HTTP 409 `Conflict`。

**injection_type** `string`  |  注入方式

`auth.injection_type`

静态密钥的注入方式。更新时无需提供；如果提供，必须与当前值一致，否则返回 HTTP 409 `Conflict`。取值：`bearer` / `header` / `query`。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。更新时无需提供；如果提供，必须与当前值一致，否则返回 HTTP 409 `Conflict`。

**token** `string`  |  密钥值

`auth.token`

注入 MCP 请求的静态密钥。

* 省略时，保留原值。

* 提供时，整体替换且不能为空。

* `injection_type` 为 `bearer` 时，不要包含 `Bearer` 前缀。

环境变量注入凭证 `object`

用于更新环境变量凭证，可替换凭证值和网络范围但不能更改环境变量名。

**type** `string` `必选`  |  鉴权类型

`auth.type`

用于标识当前凭证为环境变量类型。更新 `auth` 时必填，不能修改为其他类型。

取值固定为 `environment_variable`。

**networking** `object`  |  网络范围

`auth.networking`

控制凭证可以注入的目标主机范围。省略时保留原值，提供时整体替换并重新校验。

**type** `string` `必选`  |  网络范围类型

`auth.networking.type`

控制凭证可以注入的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`auth.networking.allowed_hosts`

`type` 为 `limited` 时允许注入的主机列表。

* 提供 1～16 个不重复的主机。

* 每项可为域名、IPv4 地址或 `*.example.com` 形式的通配域名。

* 不接受 URL、端口、路径或 IPv6 地址。

**secret_name** `string`  |  环境变量名

`auth.secret_name`

向运行环境注入凭证时使用的环境变量名。更新时无需提供；如果提供，必须与当前值一致，否则返回 HTTP 409 `Conflict`。

**secret_value** `string`  |  环境变量值

`auth.secret_value`

向运行环境注入的凭证值。省略时保留原值，提供时整体替换且不能为空，最大为 4096 字节。

环境 OAuth 凭证 `object`

用于更新环境 OAuth 凭证，可轮换访问令牌、启用自动刷新、更新自动刷新所需信息或更新网络范围。

**type** `string` `必选`  |  鉴权类型

`auth.type`

用于标识当前凭证为环境 OAuth 类型。更新 `auth` 时必填，不能修改为其他类型。

取值固定为 `env_oauth`。

**access_token** `string`  |  访问令牌

`auth.access_token`

向运行环境注入并用于目标服务鉴权的 OAuth 访问令牌。省略时保留原值，提供时整体替换。

**expires_at** `string`  |  过期时间

`auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。服务端根据该时间判断是否需要自动刷新；省略时保留原值，提供时整体替换。

**networking** `object`  |  网络范围

`auth.networking`

控制访问令牌可以注入的目标主机范围。省略时保留原值，提供时整体替换并重新校验。

**type** `string` `必选`  |  网络范围类型

`auth.networking.type`

控制凭证可以注入的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`auth.networking.allowed_hosts`

`type` 为 `limited` 时允许注入的主机列表。

* 提供 1～16 个不重复的主机。

* 每项可为域名、IPv4 地址或 `*.example.com` 形式的通配域名。

* 不接受 URL、端口、路径或 IPv6 地址。

**provider_name** `string`  |  OAuth 服务标识

`auth.provider_name`

凭证关联的 OAuth 服务标识。仅 `auth.type=env_oauth` 支持；更新时无需提供，提供时值必须与当前一致。

**refresh** `object`  |  访问令牌刷新

`auth.refresh`

用于启用或更新访问令牌自动刷新。启用自动刷新时，提供完整对象；已启用自动刷新后，只需提供需要更新的字段，未提供的字段保留原值。

**client_id** `string`  |  客户端 ID

`auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。启用自动刷新时必填；更新自动刷新信息时无需提供，如果提供则必须与当前值一致。

**refresh_token** `string`  |  刷新令牌

`auth.refresh.refresh_token`

用于向 OAuth 令牌端点获取新访问令牌的刷新令牌。启用自动刷新时必填；更新自动刷新信息时，省略该字段会保留原值，提供时会整体替换。

**resource** `string`  |  资源标识

`auth.refresh.resource`

OAuth 授权请求对应的资源标识。省略时保留原值，提供时整体替换。

**scope** `string`  |  授权范围

`auth.refresh.scope`

OAuth 令牌允许访问的权限范围。省略时保留原值，提供时整体替换。

**token_endpoint** `string`  |  OAuth 令牌端点

`auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。启用自动刷新时必填；更新自动刷新信息时无需提供，如果提供则必须与当前值一致。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。启用自动刷新时，根据鉴权方式提供完整对象；更新自动刷新信息时，仅更新显式传入的字段。

**type** `string` `必选`  |  鉴权方式

`auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交 `client_id` 和 `client_secret`。

* `client_secret_post`：在请求体中提交 `client_id` 和 `client_secret`。

**client_secret** `string`  |  客户端密钥

`auth.refresh.token_endpoint_auth.client_secret`

OAuth 客户端密钥。

* 启用自动刷新时，如果 `type` 为 `client_secret_basic` 或 `client_secret_post`，必须提供该字段；如果 `type` 为 `none`，必须省略该字段。

* 更新自动刷新信息时，省略该字段会保留原值，提供时会整体替换。

**secret_name** `string`  |  环境变量名

`auth.secret_name`

向运行环境注入访问令牌时使用的环境变量名。更新时无需提供；如果提供，必须与当前值一致，否则返回 HTTP 409 `Conflict`。

**display_name** `string`  |  凭证展示名

凭证的展示名称，用于在凭证列表和详情中识别该凭证。不能只包含空白字符；省略时保留原值。

**metadata** `object`  |  自定义元数据

用于分类或关联业务信息的字符串键值对。按键新增或覆盖，未出现的键保留，空字符串作为普通值保存；更新后最多 16 对，键长度为 1～64 个字符，值最长 512 个字符。

## 响应参数

**auth** `object`  |  鉴权配置

凭证的鉴权方式及可公开返回的配置。字段结构由 `type` 决定，响应只返回与 `type` 匹配的一种结构。

MCP OAuth 凭证 `object`

服务端返回 MCP OAuth 凭证的鉴权类型和 MCP 服务地址。配置自动刷新时，还返回访问令牌过期时间和用于刷新访问令牌的字段。

响应不返回访问令牌、刷新令牌或客户端密钥。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证使用 OAuth 访问令牌连接 MCP 服务。

取值固定为 `mcp_oauth`。

**expires_at** `string`  |  过期时间

`auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。Session 使用该凭据且访问令牌进入 5 分钟刷新窗口时，服务端尝试自动刷新。

**refresh** `object`  |  访问令牌刷新

`auth.refresh`

服务端返回用于刷新访问令牌的字段，不返回刷新令牌或客户端密钥。

**client_id** `string`  |  客户端 ID

`auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。

**resource** `string`  |  资源标识

`auth.refresh.resource`

OAuth 授权请求对应的资源标识。

**scope** `string`  |  授权范围

`auth.refresh.scope`

OAuth 令牌允许访问的权限范围。

**token_endpoint** `string`  |  OAuth 令牌端点

`auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。

**type** `string`  |  鉴权方式

`auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交客户端信息。

* `client_secret_post`：在请求体中提交客户端信息。

静态 Bearer 令牌凭证 `object`

服务端返回静态 Bearer 令牌凭证的公开配置，不返回令牌。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证使用静态 Bearer 令牌连接 MCP 服务。

取值固定为 `static_bearer`。

MCP 静态凭证 `object`

服务端返回 MCP 静态凭证的公开注入配置，不返回密钥值。

**injection_type** `string`  |  注入方式

`auth.injection_type`

服务端返回的密钥注入方式：

* `bearer`：通过 `Authorization: Bearer <token>` 请求头注入。

* `header`：通过 `injection_name` 指定的自定义请求头注入。

* `query`：通过 `injection_name` 指定的 URL 查询参数注入。

**mcp_server_url** `string`  |  MCP 服务器 URL

`auth.mcp_server_url`

MCP 服务的访问地址。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证会将静态密钥注入 MCP 请求，注入位置由 `injection_type` 指定。

取值固定为 `mcp_static`。

**injection_name** `string`  |  注入名

`auth.injection_name`

自定义请求头名称或查询参数名。`injection_type` 为 `header` 或 `query` 时返回该字段；`injection_type` 为 `bearer` 时不返回。

环境变量注入凭证 `object`

服务端返回环境变量凭证的公开注入配置，不返回环境变量值。

**networking** `object`  |  网络范围

`auth.networking`

凭证可注入的目标主机范围。

**type** `string`  |  网络范围类型

`auth.networking.type`

凭证的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`auth.networking.allowed_hosts`

`type` 为 `limited` 时返回允许注入凭证的公网主机列表，每项为纯域名、通配域名或公网 IPv4 地址。`type` 为 `unrestricted` 时不返回。

**secret_name** `string`  |  环境变量名

`auth.secret_name`

向运行环境注入凭证时使用的环境变量名。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证通过环境变量向运行环境注入凭证。

取值固定为 `environment_variable`。

环境 OAuth 凭证 `object`

服务端返回环境 OAuth 凭证的鉴权类型、环境变量名和网络范围。配置自动刷新时，还返回访问令牌过期时间和用于刷新访问令牌的字段。

响应不返回访问令牌、刷新令牌或客户端密钥。

**networking** `object`  |  网络范围

`auth.networking`

访问令牌可注入的目标主机范围。

**type** `string`  |  网络范围类型

`auth.networking.type`

凭证的目标主机范围：

* `unrestricted`：可以注入发往任意公网主机的请求。

* `limited`：仅可以注入发往 `allowed_hosts` 所列主机的请求。

**allowed_hosts** `string[]`  |  允许主机列表

`auth.networking.allowed_hosts`

`type` 为 `limited` 时返回允许注入凭证的公网主机列表，每项为纯域名、通配域名或公网 IPv4 地址。`type` 为 `unrestricted` 时不返回。

**secret_name** `string`  |  环境变量名

`auth.secret_name`

向运行环境注入访问令牌时使用的环境变量名。

**type** `string`  |  鉴权类型

`auth.type`

表示该凭证使用 OAuth 访问令牌，并通过环境变量向运行环境注入该令牌。

取值固定为 `env_oauth`。

**expires_at** `string`  |  过期时间

`auth.expires_at`

访问令牌的过期时间，采用 RFC 3339 格式。Session 使用该凭据且访问令牌进入 5 分钟刷新窗口时，服务端尝试自动刷新。

**provider_name** `string`  |  OAuth 服务标识

`auth.provider_name`

凭证关联的 OAuth 服务标识。仅 `auth.type=env_oauth` 支持。

**refresh** `object`  |  访问令牌刷新

`auth.refresh`

服务端返回用于刷新访问令牌的字段，不返回刷新令牌或客户端密钥。

**client_id** `string`  |  客户端 ID

`auth.refresh.client_id`

向 OAuth 令牌端点请求访问令牌时使用的客户端 ID。

**resource** `string`  |  资源标识

`auth.refresh.resource`

OAuth 授权请求对应的资源标识。

**scope** `string`  |  授权范围

`auth.refresh.scope`

OAuth 令牌允许访问的权限范围。

**token_endpoint** `string`  |  OAuth 令牌端点

`auth.refresh.token_endpoint`

用于刷新访问令牌的 OAuth 端点地址。

**token_endpoint_auth** `object`  |  OAuth 客户端鉴权

`auth.refresh.token_endpoint_auth`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权配置。

**type** `string`  |  鉴权方式

`auth.refresh.token_endpoint_auth.type`

服务端向 OAuth 令牌端点提交刷新请求时使用的客户端鉴权方式：

* `none`：仅提交 `client_id`，不使用客户端密钥。

* `client_secret_basic`：通过 HTTP Basic Authentication 提交客户端信息。

* `client_secret_post`：在请求体中提交客户端信息。

**created_at** `string`  |  创建时间

凭证的创建时间，采用 RFC 3339 格式。

**id** `string`  |  凭证 ID

凭证 ID，以 `vcrd-` 开头。

**type** `string`  |  对象类型

表示当前对象是一条保管库凭证。

取值固定为 `vault_credential`。

**updated_at** `string`  |  更新时间

凭证最后一次更新的时间，采用 RFC 3339 格式。

**vault_id** `string`  |  保管库 ID

凭证所属的保管库 ID，以 `vlt-` 开头。

**display_name** `string`  |  凭证展示名

凭证的展示名称，用于识别该凭证。

**metadata** `object`  |  自定义元数据

为凭证设置的字符串键值对，可用于分类或关联业务信息。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"更新凭证\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>/credentials/<CRED_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d @- <<'EOF'\\n{\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP (rotated)\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"token\\\": \\\"<NEW_STATIC_BEARER_TOKEN>\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"rotated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n  }\\n}\\nEOF\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP (rotated)\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"<MCP_SERVER_URL>\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"rotated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"tYTekLJy\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\ncredential = client.vaults.credentials.update(\\n    \\\"<VAULT_ID>\\\",\\n    \\\"<CRED_ID>\\\",\\n    display_name=\\\"GitHub 只读 MCP (rotated)\\\",\\n    auth={\\n        \\\"type\\\": \\\"static_bearer\\\",\\n        \\\"token\\\": \\\"<NEW_STATIC_BEARER_TOKEN>\\\",\\n    },\\n    metadata={\\\"rotated_at\\\": \\\"2026-07-15T10:00:00Z\\\"},\\n)\\nprint(credential)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP (rotated)\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"<MCP_SERVER_URL>\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"rotated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"iXG8wzxv\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.vault.Credential;\\nimport com.volcengine.ark.runtime.models.vault.CredentialAuth;\\nimport com.volcengine.ark.runtime.models.vault.CredentialAuthType;\\nimport com.volcengine.ark.runtime.models.vault.UpdateCredentialRequest;\\nimport com.volcengine.ark.runtime.service.ArkService;\\nimport java.util.Collections;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Credential credential = service.updateCredential(\\n                \\\"<VAULT_ID>\\\", \\\"<CRED_ID>\\\",\\n                UpdateCredentialRequest.builder()\\n                        .displayName(\\\"GitHub 只读 MCP (rotated)\\\")\\n                        .metadata(Collections.singletonMap(\\n                                \\\"rotated_at\\\", \\\"2026-07-15T10:00:00Z\\\"))\\n                        .auth(CredentialAuth.builder()\\n                                .type(CredentialAuthType.STATIC_BEARER)\\n                                .token(\\\"<NEW_STATIC_BEARER_TOKEN>\\\")\\n                                .build())\\n                        .build());\\n        System.out.println(credential);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP (rotated)\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"<MCP_SERVER_URL>\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"rotated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"UYMhXtGa\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tvaultmodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/vault\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tcred, err := client.UpdateCredential(ctx, \\\"<VAULT_ID>\\\", \\\"<CRED_ID>\\\", &vaultmodel.UpdateCredentialRequest{\\n\\t\\tDisplayName: vaultmodel.NewOptString(\\\"GitHub 只读 MCP (rotated)\\\"),\\n\\t\\tMetadata: vaultmodel.NewOptUpdateCredentialRequestMetadata(\\n\\t\\t\\tvaultmodel.UpdateCredentialRequestMetadata{\\n\\t\\t\\t\\t\\\"rotated_at\\\": \\\"2026-07-15T10:00:00Z\\\",\\n\\t\\t\\t},\\n\\t\\t),\\n\\t\\tAuth: vaultmodel.NewOptCredentialAuth(vaultmodel.CredentialAuth{\\n\\t\\t\\tType:  vaultmodel.CredentialAuthTypeStaticBearer,\\n\\t\\t\\tToken: vaultmodel.NewOptString(\\\"<NEW_STATIC_BEARER_TOKEN>\\\"),\\n\\t\\t}),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(cred)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential\\\",\\n  \\\"vault_id\\\": \\\"vlt-example\\\",\\n  \\\"display_name\\\": \\\"GitHub 只读 MCP (rotated)\\\",\\n  \\\"auth\\\": {\\n    \\\"type\\\": \\\"static_bearer\\\",\\n    \\\"mcp_server_url\\\": \\\"<MCP_SERVER_URL>\\\"\\n  },\\n  \\\"metadata\\\": {\\n    \\\"team\\\": \\\"agent-infra\\\",\\n    \\\"rotated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-07-15T08:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-07-15T10:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"TD59nSCb\"}],\"key\":\"Z6uyUbLs\"}]}"} />);
```

---

<a id="doc-2555966"></a>

## Vaults / 凭证管理 / 删除凭证

> 来源：[https://docs.volcengine.com/docs/82379/2555966?lang=zh](https://docs.volcengine.com/docs/82379/2555966?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}/credentials/{credential_id}`

删除指定凭证。

> **警告**

> 删除后无法恢复或读取该凭证。后续运行也无法再使用该凭证访问 MCP 服务或注入环境变量。删除前请确认业务不再使用该凭证。

如果首次删除请求超时，可以使用相同的凭证 ID 重试。

在鉴权信息和项目均未改变的情况下，重试返回 404 `InvalidCredential.NotFound` 表示该凭证已不存在，此时停止重试。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/ark/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**credential_id** `string` `必选`  |  凭证 ID

凭证 ID，以 `vcrd-` 开头。

**vault_id** `string` `必选`  |  保管库 ID

保管库 ID，以 `vlt-` 开头。

## 响应参数

**id** `string`  |  凭证 ID

已删除的凭证 ID，以 `vcrd-` 开头，与路径参数中的值相同。

**type** `string`  |  对象类型

表示当前对象是一条已删除的凭证记录。

取值固定为 `vault_credential_deleted`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"删除凭证\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X DELETE \\\"https://ark.cn-beijing.volces.com/api/v3/vaults/<VAULT_ID>/credentials/<CRED_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"aAwsB95W\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nresponse = client.vaults.credentials.delete(\\\"<VAULT_ID>\\\", \\\"<CRED_ID>\\\")\\nprint(response)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"hVXxstqe\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.8.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Object response = service.deleteCredential(\\\"<VAULT_ID>\\\", \\\"<CRED_ID>\\\");\\n        System.out.println(response);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"Ka4ljTSb\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresponse, err := client.DeleteCredential(ctx, \\\"<VAULT_ID>\\\", \\\"<CRED_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(response)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"vcrd-example\\\",\\n  \\\"type\\\": \\\"vault_credential_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"tx2aI8NM\"}],\"key\":\"0n8wHBuf\"}]}"} />);
```

---

<a id="doc-2555968"></a>

## Memory Stores / 创建记忆库

> 来源：[https://docs.volcengine.com/docs/82379/2555968?lang=zh](https://docs.volcengine.com/docs/82379/2555968?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/memory_stores`

创建一个记忆库，用于集中存放智能体的长期记忆。创建后可向库内写入带路径的记忆条目，并将记忆库挂载到会话。

> **说明**

* > 新建记忆库的 `memory_count`、`storage_bytes` 和 `session_count` 均为 0。

* > **常见失败原因**：名称为空或超过 64 个字符、描述采用 UTF\-8 编码后超过 2048 字节、元数据不符合限制，或当前账号和项目已达到 300 个记忆库。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Body 参数

**name** `string` `必选`  |  记忆库名称

用于识别和管理记忆库的名称。同一账号和项目下允许存在同名记忆库，可通过各自的记忆库 ID 区分。

> **注意**

> 长度为 1–64 个字符。

**description** `string`  |  记忆库描述

用于说明记忆库的用途和存储内容。

> **注意**

> UTF\-8 编码后不得超过 2048 字节。

**metadata** `object`  |  自定义元数据

用于标记和分类记忆库的自定义键值对。

> **注意**

> 最多包含 64 个非空键；键和值均为字符串，UTF\-8 序列化后不得超过 8192 字节。

## 响应参数

**created_at** `string`  |  创建时间

记忆库创建时间，采用 RFC 3339 UTC 格式。

**created_by** `object`  |  创建者

创建该记忆库的操作者信息。

**type** `string`  |  操作者类型

`created_by.type`

创建者类型，固定为 `user_actor`。

**user_id** `string`  |  用户 ID

`created_by.user_id`

创建该记忆库的用户 ID，由服务端根据当前请求的身份自动记录，可用于按创建者筛选记忆库。

**id** `string`  |  记忆库 ID

服务端生成的记忆库 ID，以 `memstore-` 开头。后续查询、更新或删除记忆库时，作为 `memory_store_id` 路径参数传入。

**memory_count** `integer`  |  记忆条目数量

记忆库当前包含的记忆条目数量。

**metadata** `object`  |  自定义元数据

创建或更新记忆库时设置的自定义元数据。

**name** `string`  |  记忆库名称

记忆库名称，用于识别和管理该记忆库。

**session_count** `integer`  |  活跃会话数

当前挂载该记忆库的活跃会话数量。

**storage_bytes** `integer`  |  内容总字节数

记忆库当前所有记忆正文的总字节数。

**type** `string`  |  对象类型

对象类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

记忆库更新时间，采用 RFC 3339 UTC 格式。

**description** `string`  |  记忆库描述

记忆库的用途和存储内容说明。

**dream_id** `string`  |  Dream 任务 ID

仅 Dream 输出记忆库返回，表示创建该输出 Memory Store 的 Dream ID；普通 Memory Store 不返回该字段。

**dream_status** `string`  |  Dream 任务状态

仅 Dream 输出记忆库返回，表示创建该输出 Memory Store 的 Dream 当前状态；普通 Memory Store 不返回该字段。可选值：`pending`、`running`、`completed`、`failed`、`canceled`。

**mountable** `boolean`  |  是否可挂载

表示当前是否可以挂载、读取或修改该 Memory Store。普通 Memory Store 返回 `true`；Dream 输出记忆库在 `pending` 或 `running` 状态时返回 `false`，在 `completed`、`failed` 或 `canceled` 状态时返回 `true`。

**project_name** `string`  |  项目名称

记忆库实际所属的项目名称。

**usage_ready** `boolean`  |  用量是否就绪

表示 `memory_count` 和 `storage_bytes` 是否已可作为准确统计值。普通 Memory Store 返回 `true`；Dream 输出记忆库在 `pending` 或 `running` 状态时返回 `false`，在 `completed`、`failed` 或 `canceled` 状态时返回 `true`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"创建记忆库\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/memory_stores\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d @- <<'EOF'\\n{\\n  \\\"name\\\": \\\"<MEMORY_STORE_NAME>\\\",\\n  \\\"description\\\": \\\"用于存放团队常用规范和历史决策的长期记忆库\\\"\\n}\\nEOF\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"memstore-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory_store\\\",\\n  \\\"name\\\": \\\"<MEMORY_STORE_NAME>\\\",\\n  \\\"description\\\": \\\"用于存放团队常用规范和历史决策的长期记忆库\\\",\\n  \\\"memory_count\\\": 0,\\n  \\\"storage_bytes\\\": 0,\\n  \\\"session_count\\\": 0,\\n  \\\"created_by\\\": {\\n    \\\"type\\\": \\\"user_actor\\\",\\n    \\\"user_id\\\": \\\"<USER_ID>\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:42Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:42Z\\\",\\n  \\\"metadata\\\": {}\\n}\",\"outputLanguage\":\"\",\"key\":\"6ihgEun0\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nmemory_store = client.memory_stores.create(\\n    name=\\\"<MEMORY_STORE_NAME>\\\",\\n    description=\\\"用于存放团队常用规范和历史决策的长期记忆库\\\",\\n)\\nprint(memory_store)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"memstore-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory_store\\\",\\n  \\\"name\\\": \\\"<MEMORY_STORE_NAME>\\\",\\n  \\\"description\\\": \\\"用于存放团队常用规范和历史决策的长期记忆库\\\",\\n  \\\"memory_count\\\": 0,\\n  \\\"storage_bytes\\\": 0,\\n  \\\"session_count\\\": 0,\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:42Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:42Z\\\",\\n  \\\"metadata\\\": {}\\n}\",\"outputLanguage\":\"\",\"key\":\"GsMQChF7\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.memory.CreateMemoryStoreRequest;\\nimport com.volcengine.ark.runtime.models.memory.MemoryStore;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        MemoryStore store = service.createMemoryStore(\\n                CreateMemoryStoreRequest.builder()\\n                        .name(\\\"<MEMORY_STORE_NAME>\\\")\\n                        .description(\\\"用于存放团队常用规范和历史决策的长期记忆库\\\")\\n                        .build());\\n        System.out.println(store);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"memstore-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory_store\\\",\\n  \\\"name\\\": \\\"<MEMORY_STORE_NAME>\\\",\\n  \\\"description\\\": \\\"用于存放团队常用规范和历史决策的长期记忆库\\\",\\n  \\\"memory_count\\\": 0,\\n  \\\"storage_bytes\\\": 0,\\n  \\\"session_count\\\": 0,\\n  \\\"created_by\\\": {\\n    \\\"type\\\": \\\"user_actor\\\",\\n    \\\"user_id\\\": \\\"<USER_ID>\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:42Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:42Z\\\",\\n  \\\"metadata\\\": {}\\n}\",\"outputLanguage\":\"\",\"key\":\"AKWkxm4o\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tmemorymodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/memory\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tstore, err := client.CreateMemoryStore(ctx, &memorymodel.CreateMemoryStoreRequest{\\n\\t\\tName:        \\\"<MEMORY_STORE_NAME>\\\",\\n\\t\\tDescription: memorymodel.NewOptString(\\\"用于存放团队常用规范和历史决策的长期记忆库\\\"),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(store)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"memstore-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory_store\\\",\\n  \\\"name\\\": \\\"<MEMORY_STORE_NAME>\\\",\\n  \\\"description\\\": \\\"用于存放团队常用规范和历史决策的长期记忆库\\\",\\n  \\\"memory_count\\\": 0,\\n  \\\"storage_bytes\\\": 0,\\n  \\\"session_count\\\": 0,\\n  \\\"created_by\\\": {\\n    \\\"type\\\": \\\"user_actor\\\",\\n    \\\"user_id\\\": \\\"<USER_ID>\\\"\\n  },\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:42Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:42Z\\\",\\n  \\\"metadata\\\": {}\\n}\",\"outputLanguage\":\"\",\"key\":\"vZl5hjqR\"}],\"key\":\"hHtN0rdy\"}]}"} />);
```

---

<a id="doc-2555969"></a>

## Memory Stores / 查询记忆库列表

> 来源：[https://docs.volcengine.com/docs/82379/2555969?lang=zh](https://docs.volcengine.com/docs/82379/2555969?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/memory_stores`

查询当前账号和项目下的记忆库。支持按创建者和记忆库名称筛选，结果默认按创建时间倒序排列。每个列表项包含记忆条数、活跃会话数等信息。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**created_by** `string[]`  |  创建者 ID

按创建者用户 ID 筛选。用户 ID 可从记忆库响应的 `created_by.user_id` 获取。

* 传入多个用户 ID 时，重复使用同名查询参数，例如 `created_by=<USER_ID_1>&created_by=<USER_ID_2>`。

* **多个 ID**：多个 ID 之间为“或”关系，返回创建者 ID 与任一传入值相同的记忆库。

* 省略时不按创建者筛选。

**exclude_dreaming** `boolean` `默认值 false`  |  排除未完成记忆库

返回结果可包含普通记忆库和 Dream 输出记忆库。`true` 表示排除 `pending` 或 `running` 状态的 Dream 输出记忆库；`false` 或省略表示不排除这些记忆库。

**limit** `integer` `默认值 20`  |  每页数量

单页返回的记忆库数量。

**取值范围**：`[1, 100]`

**name** `string`  |  记忆库名称

按记忆库名称进行子串包含匹配。例如，`name=demo` 可匹配名称中包含 `demo` 的记忆库；`%` 和 `_` 按普通字符处理，不作为通配符。

**page** `string`  |  下一页标识

上一页返回的下一页标识；首次请求省略，后续将 `next_page` 原样传入，且标识与当前筛选条件绑定。筛选条件变化或标识无效时返回 400 `InvalidParameter`，请从第一页查询。

## 响应参数

**data** `object[]`  |  记忆库列表

符合筛选条件的记忆库列表。

**created_at** `string`  |  创建时间

`data.created_at`

记忆库创建时间，采用 RFC 3339 UTC 格式。

**created_by** `object`  |  创建者

`data.created_by`

创建该记忆库的操作者信息。

**type** `string`  |  操作者类型

`data.created_by.type`

创建者类型，固定为 `user_actor`。

**user_id** `string`  |  用户 ID

`data.created_by.user_id`

创建该记忆库的用户 ID，由服务端根据当前请求的身份自动记录，可用于按创建者筛选记忆库。

**id** `string`  |  记忆库 ID

`data.id`

服务端生成的记忆库 ID，以 `memstore-` 开头。后续查询、更新或删除记忆库时，作为 `memory_store_id` 路径参数传入。

**memory_count** `integer`  |  记忆条目数量

`data.memory_count`

记忆库当前包含的记忆条目数量。

**metadata** `object`  |  自定义元数据

`data.metadata`

创建或更新记忆库时设置的自定义元数据。

**name** `string`  |  记忆库名称

`data.name`

记忆库名称，用于识别和管理该记忆库。

**session_count** `integer`  |  活跃会话数

`data.session_count`

当前挂载该记忆库的活跃会话数量。

**storage_bytes** `integer`  |  内容总字节数

`data.storage_bytes`

记忆库当前所有记忆正文的总字节数。

**type** `string`  |  对象类型

`data.type`

对象类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

`data.updated_at`

记忆库更新时间，采用 RFC 3339 UTC 格式。

**description** `string`  |  记忆库描述

`data.description`

记忆库的用途和存储内容说明。

**dream_id** `string`  |  Dream 任务 ID

`data.dream_id`

仅 Dream 输出记忆库返回，表示创建该输出 Memory Store 的 Dream ID；普通 Memory Store 不返回该字段。

**dream_status** `string`  |  Dream 任务状态

`data.dream_status`

仅 Dream 输出记忆库返回，表示创建该输出 Memory Store 的 Dream 当前状态；普通 Memory Store 不返回该字段。可选值：`pending`、`running`、`completed`、`failed`、`canceled`。

**mountable** `boolean`  |  是否可挂载

`data.mountable`

表示当前是否可以挂载、读取或修改该 Memory Store。普通 Memory Store 返回 `true`；Dream 输出记忆库在 `pending` 或 `running` 状态时返回 `false`，在 `completed`、`failed` 或 `canceled` 状态时返回 `true`。

**project_name** `string`  |  项目名称

`data.project_name`

记忆库实际所属的项目名称。

**usage_ready** `boolean`  |  用量是否就绪

`data.usage_ready`

表示 `memory_count` 和 `storage_bytes` 是否已可作为准确统计值。普通 Memory Store 返回 `true`；Dream 输出记忆库在 `pending` 或 `running` 状态时返回 `false`，在 `completed`、`failed` 或 `canceled` 状态时返回 `true`。

**next_page** `string`  |  下一页标识

下一页标识。返回非空值时，将其原样传入下一次请求的 `page` 参数；无更多数据时不返回该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询记忆库列表\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/memory_stores?limit=20\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"memstore-<VALUE>\\\",\\n      \\\"type\\\": \\\"memory_store\\\",\\n      \\\"name\\\": \\\"<MEMORY_STORE_NAME>\\\",\\n      \\\"memory_count\\\": 12,\\n      \\\"storage_bytes\\\": 34567,\\n      \\\"session_count\\\": 2,\\n      \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n      \\\"created_at\\\": \\\"2026-09-17T06:36:52Z\\\",\\n      \\\"updated_at\\\": \\\"2026-09-17T06:37:03Z\\\",\\n      \\\"metadata\\\": {}\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"<NEXT_PAGE>\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"3QoDlTGB\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\npage = client.memory_stores.list(limit=20)\\nprint(page)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"memstore-<VALUE>\\\",\\n      \\\"type\\\": \\\"memory_store\\\",\\n      \\\"name\\\": \\\"<MEMORY_STORE_NAME>\\\",\\n      \\\"memory_count\\\": 12,\\n      \\\"storage_bytes\\\": 34567,\\n      \\\"session_count\\\": 2,\\n      \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n      \\\"created_at\\\": \\\"2026-09-17T06:36:52Z\\\",\\n      \\\"updated_at\\\": \\\"2026-09-17T06:37:03Z\\\",\\n      \\\"metadata\\\": {}\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"<NEXT_PAGE>\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"5qOJF7vP\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.memory.ListMemoryStoresResponse;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        ListMemoryStoresResponse page = service.listMemoryStores(20, null, null, null);\\n        System.out.println(page);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"memstore-<VALUE>\\\",\\n      \\\"type\\\": \\\"memory_store\\\",\\n      \\\"name\\\": \\\"<MEMORY_STORE_NAME>\\\",\\n      \\\"memory_count\\\": 12,\\n      \\\"storage_bytes\\\": 34567,\\n      \\\"session_count\\\": 2,\\n      \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n      \\\"created_at\\\": \\\"2026-09-17T06:36:52Z\\\",\\n      \\\"updated_at\\\": \\\"2026-09-17T06:37:03Z\\\",\\n      \\\"metadata\\\": {}\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"<NEXT_PAGE>\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"suKZl5RN\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tmemorymodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/memory\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresp, err := client.ListMemoryStores(ctx, &memorymodel.MemoryStoresListParams{\\n\\t\\tLimit: memorymodel.NewOptInt32(20),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(resp)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"id\\\": \\\"memstore-<VALUE>\\\",\\n      \\\"type\\\": \\\"memory_store\\\",\\n      \\\"name\\\": \\\"<MEMORY_STORE_NAME>\\\",\\n      \\\"memory_count\\\": 12,\\n      \\\"storage_bytes\\\": 34567,\\n      \\\"session_count\\\": 2,\\n      \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n      \\\"created_at\\\": \\\"2026-09-17T06:36:52Z\\\",\\n      \\\"updated_at\\\": \\\"2026-09-17T06:37:03Z\\\",\\n      \\\"metadata\\\": {}\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"<NEXT_PAGE>\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"qksu7dvK\"}],\"key\":\"RPzMmEHz\"}]}"} />);
```

---

<a id="doc-2555970"></a>

## Memory Stores / 查询记忆库详情

> 来源：[https://docs.volcengine.com/docs/82379/2555970?lang=zh](https://docs.volcengine.com/docs/82379/2555970?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/memory_stores/{memory_store_id}`

按 ID 查询单个记忆库的配置、自定义元数据和当前统计值。需要浏览多个记忆库时，使用查询记忆库列表接口。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**memory_store_id** `string` `必选`  |  记忆库 ID

用于定位要查询的记忆库，以 `memstore-` 开头。传入创建或列表接口返回的完整 ID，不要自行拼接。

## 响应参数

**created_at** `string`  |  创建时间

记忆库创建时间，采用 RFC 3339 UTC 格式。

**created_by** `object`  |  创建者

创建该记忆库的操作者信息。

**type** `string`  |  操作者类型

`created_by.type`

创建者类型，固定为 `user_actor`。

**user_id** `string`  |  用户 ID

`created_by.user_id`

创建该记忆库的用户 ID，由服务端根据当前请求的身份自动记录，可用于按创建者筛选记忆库。

**id** `string`  |  记忆库 ID

服务端生成的记忆库 ID，以 `memstore-` 开头。后续查询、更新或删除记忆库时，作为 `memory_store_id` 路径参数传入。

**memory_count** `integer`  |  记忆条目数量

记忆库当前包含的记忆条目数量。

**metadata** `object`  |  自定义元数据

创建或更新记忆库时设置的自定义元数据。

**name** `string`  |  记忆库名称

记忆库名称，用于识别和管理该记忆库。

**session_count** `integer`  |  活跃会话数

当前挂载该记忆库的活跃会话数量。

**storage_bytes** `integer`  |  内容总字节数

记忆库当前所有记忆正文的总字节数。

**type** `string`  |  对象类型

对象类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

记忆库更新时间，采用 RFC 3339 UTC 格式。

**description** `string`  |  记忆库描述

记忆库的用途和存储内容说明。

**dream_id** `string`  |  Dream 任务 ID

仅 Dream 输出记忆库返回，表示创建该输出 Memory Store 的 Dream ID；普通 Memory Store 不返回该字段。

**dream_status** `string`  |  Dream 任务状态

仅 Dream 输出记忆库返回，表示创建该输出 Memory Store 的 Dream 当前状态；普通 Memory Store 不返回该字段。可选值：`pending`、`running`、`completed`、`failed`、`canceled`。

**mountable** `boolean`  |  是否可挂载

表示当前是否可以挂载、读取或修改该 Memory Store。普通 Memory Store 返回 `true`；Dream 输出记忆库在 `pending` 或 `running` 状态时返回 `false`，在 `completed`、`failed` 或 `canceled` 状态时返回 `true`。

**project_name** `string`  |  项目名称

记忆库实际所属的项目名称。

**usage_ready** `boolean`  |  用量是否就绪

表示 `memory_count` 和 `storage_bytes` 是否已可作为准确统计值。普通 Memory Store 返回 `true`；Dream 输出记忆库在 `pending` 或 `running` 状态时返回 `false`，在 `completed`、`failed` 或 `canceled` 状态时返回 `true`。

---

<a id="doc-2555971"></a>

## Memory Stores / 更新记忆库

> 来源：[https://docs.volcengine.com/docs/82379/2555971?lang=zh](https://docs.volcengine.com/docs/82379/2555971?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/memory_stores/{memory_store_id}`

按字段更新记忆库的名称、描述或自定义元数据。请求至少包含 `name`、`description` 和 `metadata` 中的一个字段。未传入的字段保持不变。

> **说明**

> 多个请求同时更新同一字段时，以服务端最后成功处理的值为准。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**memory_store_id** `string` `必选`  |  记忆库 ID

用于定位要更新的记忆库，以 `memstore-` 开头。传入创建或查询接口返回的完整 ID，不要自行拼接。

### Body 参数

**description** `string`  |  记忆库描述

用于替换现有描述的用途和存储内容说明。传空字符串会清空已有描述。

> **注意**

> UTF\-8 编码后不得超过 2048 字节。

**metadata** `object`  |  自定义元数据

用于整体替换记忆库现有的自定义元数据。省略或传 `null` 时保留原值，传空对象 `{}` 时清空全部键。

> **说明**

> 传入对象时，如需保留已有键，更新前先查询现有元数据，将需要保留的键与新值合并后再传。对象最多包含 64 个非空键；键和值均为字符串，UTF\-8 序列化后不得超过 8192 字节。

**name** `string`  |  记忆库名称

用于替换现有名称的记忆库名称。同一账号和项目下允许存在同名记忆库，可通过各自的记忆库 ID 区分。

> **注意**

> 长度为 1–64 个字符。

## 响应参数

**created_at** `string`  |  创建时间

记忆库创建时间，采用 RFC 3339 UTC 格式。

**created_by** `object`  |  创建者

创建该记忆库的操作者信息。

**type** `string`  |  操作者类型

`created_by.type`

创建者类型，固定为 `user_actor`。

**user_id** `string`  |  用户 ID

`created_by.user_id`

创建该记忆库的用户 ID，由服务端根据当前请求的身份自动记录，可用于按创建者筛选记忆库。

**id** `string`  |  记忆库 ID

服务端生成的记忆库 ID，以 `memstore-` 开头。后续查询、更新或删除记忆库时，作为 `memory_store_id` 路径参数传入。

**memory_count** `integer`  |  记忆条目数量

记忆库当前包含的记忆条目数量。

**metadata** `object`  |  自定义元数据

创建或更新记忆库时设置的自定义元数据。

**name** `string`  |  记忆库名称

记忆库名称，用于识别和管理该记忆库。

**session_count** `integer`  |  活跃会话数

当前挂载该记忆库的活跃会话数量。

**storage_bytes** `integer`  |  内容总字节数

记忆库当前所有记忆正文的总字节数。

**type** `string`  |  对象类型

对象类型，固定为 `memory_store`。

**updated_at** `string`  |  更新时间

记忆库更新时间，采用 RFC 3339 UTC 格式。

**description** `string`  |  记忆库描述

记忆库的用途和存储内容说明。

**dream_id** `string`  |  Dream 任务 ID

仅 Dream 输出记忆库返回，表示创建该输出 Memory Store 的 Dream ID；普通 Memory Store 不返回该字段。

**dream_status** `string`  |  Dream 任务状态

仅 Dream 输出记忆库返回，表示创建该输出 Memory Store 的 Dream 当前状态；普通 Memory Store 不返回该字段。可选值：`pending`、`running`、`completed`、`failed`、`canceled`。

**mountable** `boolean`  |  是否可挂载

表示当前是否可以挂载、读取或修改该 Memory Store。普通 Memory Store 返回 `true`；Dream 输出记忆库在 `pending` 或 `running` 状态时返回 `false`，在 `completed`、`failed` 或 `canceled` 状态时返回 `true`。

**project_name** `string`  |  项目名称

记忆库实际所属的项目名称。

**usage_ready** `boolean`  |  用量是否就绪

表示 `memory_count` 和 `storage_bytes` 是否已可作为准确统计值。普通 Memory Store 返回 `true`；Dream 输出记忆库在 `pending` 或 `running` 状态时返回 `false`，在 `completed`、`failed` 或 `canceled` 状态时返回 `true`。

---

<a id="doc-2555972"></a>

## Memory Stores / 删除记忆库

> 来源：[https://docs.volcengine.com/docs/82379/2555972?lang=zh](https://docs.volcengine.com/docs/82379/2555972?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/memory_stores/{memory_store_id}`

删除指定记忆库及其中的全部记忆条目。删除后不支持恢复；如需继续使用，需重新创建记忆库并写入内容。需要删除整个记忆库及全部记忆时使用本接口；仅删除一条记忆时，使用删除记忆条目接口。

> **注意**

> 即使记忆库已挂载到会话，也可以删除。删除后，相关会话将无法继续访问该记忆库及其中的记忆；删除前需确认业务影响。

> **说明**

> 当记忆库不存在或当前账号、项目无权访问时，统一返回 404 `InvalidMemoryStore.NotFound`。重复删除已不存在的记忆库时，可将该错误视为目标记忆库已不存在。请求路径参数无效时返回 400 `InvalidParameter`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/ark/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**memory_store_id** `string` `必选`  |  记忆库 ID

用于定位要删除的记忆库，以 `memstore-` 开头。传入创建或查询接口返回的完整 ID，不要自行拼接。

## 响应参数

**id** `string`  |  记忆库 ID

已删除的记忆库 ID，与请求中的 `memory_store_id` 相同。

**type** `string`  |  对象类型

对象类型，固定为 `memory_store_deleted`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"删除记忆库\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X DELETE \\\"https://ark.cn-beijing.volces.com/api/v3/memory_stores/<MEMORY_STORE_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"type\\\": \\\"memory_store_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"BjcrTpNd\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nresponse = client.memory_stores.delete(\\\"<MEMORY_STORE_ID>\\\")\\nprint(response)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"type\\\": \\\"memory_store_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"cw5zSs9f\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Object response = service.deleteMemoryStore(\\\"<MEMORY_STORE_ID>\\\");\\n        System.out.println(response);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"type\\\": \\\"memory_store_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"r6fqE0oY\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresponse, err := client.DeleteMemoryStore(ctx, \\\"<MEMORY_STORE_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(response)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"type\\\": \\\"memory_store_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"MFM53WCG\"}],\"key\":\"k3yvQdKd\"}]}"} />);
```

---

<a id="doc-2555973"></a>

## Memory Stores / 记忆条目 / 创建记忆

> 来源：[https://docs.volcengine.com/docs/82379/2555973?lang=zh](https://docs.volcengine.com/docs/82379/2555973?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/memory_stores/{memory_store_id}/memories`

在指定记忆库中创建一条文本记忆。创建后可将该记忆库挂载到会话，供智能体读取或更新其中的记忆。调用前需先创建记忆库，并使用创建或查询记忆库接口返回的 ID。

> **说明**

> 创建记忆时，响应不返回记忆内容（`content`）。需要正文时，调用查询记忆详情接口。

> **创建失败的常见原因**：

* > 记忆库不存在或不可访问。

* > 路径格式不合法。

* > 记忆内容不是有效的 UTF\-8 文本。

* > 记忆内容超过 100 KiB。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/ark/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**memory_store_id** `string` `必选`  |  记忆库 ID

用于指定目标记忆库，以 `memstore-` 开头。传入创建或查询记忆库接口返回的完整 ID，不要自行拼接。

### Body 参数

**content** `string` `必选`  |  记忆内容

写入记忆文件的正文。

> **注意**

> 记忆内容必须是有效的 UTF\-8 文本，允许空字符串，且不得超过 102400 字节（100 KiB）。

**path** `string` `必选`  |  记忆路径

记忆在记忆库中的文件路径。

> **注意**

> 路径必须以 `/` 开头，以 `.md` 或 `.txt` 结尾，UTF\-8 编码后不超过 1024 字节，且不得包含控制字符、`%`、`;` 或 `?`；路径段不得为空、`.` 或 `..`。

## 响应参数

**content_sha256** `string`  |  内容摘要

记忆正文的 SHA\-256 摘要，以小写十六进制字符串表示，可用于校验内容完整性。

**content_size_bytes** `integer`  |  内容字节数

记忆正文采用 UTF\-8 编码后的字节数。

**created_at** `string`  |  创建时间

记忆创建时间，采用 RFC 3339 UTC 格式。

**created_by** `object`  |  创建者

创建该记忆的操作者信息。

**type** `string`  |  操作者类型

`created_by.type`

操作者类型，固定为 `user_actor`，表示该 Memory 由当前 API 调用方创建。

**user_id** `string`  |  用户 ID

`created_by.user_id`

写入该记忆的用户 ID。

**id** `string`  |  记忆 ID

服务端生成的记忆 ID，以 `mem-` 开头。后续查询、更新或删除记忆时，作为 `memory_id` 路径参数传入。

**memory_store_id** `string`  |  记忆库 ID

该记忆所属的记忆库 ID。

**memory_version_id** `string`  |  版本 ID

记忆条目的当前版本标识。内容或路径成功更新后，该值会变化。

**path** `string`  |  记忆路径

记忆在记忆库中的文件路径。

**type** `string`  |  对象类型

对象类型，固定为 `memory`。

**updated_at** `string`  |  更新时间

记忆最后更新时间，采用 RFC 3339 UTC 格式。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"创建记忆条目\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/memory_stores/<MEMORY_STORE_ID>/memories\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d @- <<'EOF'\\n{\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content\\\": \\\"Q3 目标：完成托管智能体接口全量上线。\\\"\\n}\\nEOF\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"mem-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content_sha256\\\": \\\"e774ea541686b734b4d19d3460264bc350ecaebef7f45e7ca2bc31a712b2a694\\\",\\n  \\\"content_size_bytes\\\": 54,\\n  \\\"memory_version_id\\\": \\\"<MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:51Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"NExfvKSj\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nmemory = client.memory_stores.memories.create(\\n    \\\"<MEMORY_STORE_ID>\\\",\\n    path=\\\"/notes/2026/q3-plan.md\\\",\\n    content=\\\"Q3 目标：完成托管智能体接口全量上线。\\\",\\n)\\nprint(memory)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"mem-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content_sha256\\\": \\\"e774ea541686b734b4d19d3460264bc350ecaebef7f45e7ca2bc31a712b2a694\\\",\\n  \\\"content_size_bytes\\\": 54,\\n  \\\"memory_version_id\\\": \\\"<MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:51Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"2aaJKHTs\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.memory.CreateMemoryRequest;\\nimport com.volcengine.ark.runtime.models.memory.Memory;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Memory memory = service.createMemory(\\n                \\\"<MEMORY_STORE_ID>\\\",\\n                CreateMemoryRequest.builder()\\n                        .path(\\\"/notes/2026/q3-plan.md\\\")\\n                        .content(\\\"Q3 目标：完成托管智能体接口全量上线。\\\")\\n                        .build());\\n        System.out.println(memory);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"mem-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content_sha256\\\": \\\"e774ea541686b734b4d19d3460264bc350ecaebef7f45e7ca2bc31a712b2a694\\\",\\n  \\\"content_size_bytes\\\": 54,\\n  \\\"memory_version_id\\\": \\\"<MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:51Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"ht2kGBD5\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tmemorymodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/memory\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tmem, err := client.CreateMemory(ctx, \\\"<MEMORY_STORE_ID>\\\", &memorymodel.CreateMemoryRequest{\\n\\t\\tPath:    \\\"/notes/2026/q3-plan.md\\\",\\n\\t\\tContent: \\\"Q3 目标：完成托管智能体接口全量上线。\\\",\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(mem)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"mem-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content_sha256\\\": \\\"e774ea541686b734b4d19d3460264bc350ecaebef7f45e7ca2bc31a712b2a694\\\",\\n  \\\"content_size_bytes\\\": 54,\\n  \\\"memory_version_id\\\": \\\"<MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:51Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"Xgyz6YJU\"}],\"key\":\"mzL74C0B\"}]}"} />);
```

---

<a id="doc-2555974"></a>

## Memory Stores / 记忆条目 / 批量创建记忆

> 来源：[https://docs.volcengine.com/docs/82379/2555974?lang=zh](https://docs.volcengine.com/docs/82379/2555974?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/memory_stores/{memory_store_id}/memories/batch_create`

在指定记忆库中批量创建多条文本记忆，适合一次导入多个文件。仅写入一条时，可使用创建记忆接口。调用前需先创建记忆库，并使用创建或查询记忆库接口返回的 ID。

> **说明**

> **批量限制**

* > 单批必须包含 1–100 条记忆，总内容不超过 50 MiB。每条内容必须是有效的 UTF\-8 文本，且不超过 100 KiB。

* > 批内路径重复时，整个请求返回 400 `InvalidParameter`。请求总量超限、批次参数非法或记忆库不可访问时，整个请求失败。

* > 每个记忆库最多保存 2000 条记忆。

> **处理结果**

* > 批次通过整体校验后，各条目独立处理。响应中的 `results` 与请求 `items` 按顺序一一对应；单条路径、内容或冲突校验失败时，请求仍返回 200，并在对应的 `results[].error` 中给出错误。

* > 成功条目的 `results[].memory` 不返回记忆正文（`content`）。需要正文时，调用查询记忆详情接口。

> **重试**

* > 重试前先核对各条结果。使用默认 `overwrite` 重试成功条目会再次更新其当前版本标识。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**memory_store_id** `string` `必选`  |  记忆库 ID

用于指定目标记忆库，以 `memstore-` 开头。传入创建或查询记忆库接口返回的完整 ID，不要自行拼接。

### Body 参数

**items** `object[]` `必选`  |  记忆列表

本次批量创建的记忆条目。

> **注意**

> 单批包含 1–100 条记忆。批内 `path` 不得重复；重复时整个请求返回 400 `InvalidParameter`。

**content** `string` `必选`  |  记忆内容

`items.content`

写入记忆文件的正文。

> **注意**

> 记忆内容必须是有效的 UTF\-8 文本，单条不得超过 102400 字节（100 KiB）。

**path** `string` `必选`  |  记忆路径

`items.path`

记忆在记忆库中的文件路径。

> **注意**

> 路径必须以 `/` 开头，以 `.md` 或 `.txt` 结尾，UTF\-8 编码后不得超过 1024 字节，且不得包含控制字符、`%`、`;` 或 `?`；路径段不得为空、`.` 或 `..`。

**on_conflict** `string` `默认值 overwrite`  |  冲突策略

指定目标 `path` 已存在同名记忆时的处理方式：

* `overwrite`：用新内容覆盖已有记忆，并更新其当前版本标识。

* `fail`：保留已有记忆，该条目返回冲突错误，其他条目继续处理。

## 响应参数

**results** `object[]`  |  创建结果

各条记忆的创建结果，与请求 `items` 顺序一一对应。成功时返回 `memory`，失败时返回 `error`。

**path** `string`  |  记忆路径

`results.path`

对应请求中的 `items[].path`，用于关联输入条目和创建结果。

**error** `object`  |  错误信息

`results.error`

该条记忆失败时的错误信息；成功时不返回。

**message** `string`  |  错误描述

`results.error.message`

该条记忆失败的原因说明，用于定位并修正输入。

**type** `string`  |  错误类型

`results.error.type`

错误类型标识，用于分类该条记忆的失败原因。

**memory** `object`  |  记忆详情

`results.memory`

成功创建或覆盖后的记忆详情；该条记忆失败时不返回。

**content_sha256** `string`  |  内容摘要

`results.memory.content_sha256`

记忆正文的 SHA\-256 摘要，以小写十六进制字符串表示，可用于校验内容完整性。

**content_size_bytes** `integer`  |  内容字节数

`results.memory.content_size_bytes`

记忆正文采用 UTF\-8 编码后的字节数。

**created_at** `string`  |  创建时间

`results.memory.created_at`

记忆创建时间，采用 RFC 3339 UTC 格式。

**created_by** `object`  |  创建者

`results.memory.created_by`

创建该记忆的操作者信息。

**type** `string`  |  操作者类型

`results.memory.created_by.type`

操作者类型。`user_actor` 表示通过用户身份写入，`session_actor` 表示会话中的智能体写入。

**session_id** `string`  |  会话 ID

`results.memory.created_by.session_id`

写入该记忆的会话 ID，仅 `type` 为 `session_actor` 时返回。

**user_id** `string`  |  用户 ID

`results.memory.created_by.user_id`

写入该记忆的用户 ID，仅 `type` 为 `user_actor` 时返回。

**id** `string`  |  记忆 ID

`results.memory.id`

服务端生成的记忆 ID，以 `mem-` 开头。后续查询、更新或删除记忆时，作为 `memory_id` 路径参数传入。

**memory_store_id** `string`  |  记忆库 ID

`results.memory.memory_store_id`

该记忆所属的记忆库 ID。

**memory_version_id** `string`  |  版本 ID

`results.memory.memory_version_id`

记忆条目的当前版本标识。内容或路径成功更新后，该值会变化。

**path** `string`  |  记忆路径

`results.memory.path`

记忆在记忆库中的文件路径。

**type** `string`  |  对象类型

`results.memory.type`

对象类型，固定为 `memory`。

**updated_at** `string`  |  更新时间

`results.memory.updated_at`

记忆最后更新时间，采用 RFC 3339 UTC 格式。

---

<a id="doc-2555975"></a>

## Memory Stores / 记忆条目 / 查询记忆列表

> 来源：[https://docs.volcengine.com/docs/82379/2555975?lang=zh](https://docs.volcengine.com/docs/82379/2555975?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/memory_stores/{memory_store_id}/memories`

查询指定记忆库中的记忆条目。支持按 `path_prefix` 筛选，并通过 `depth` 折叠子目录。列表项仅包含路径和精简信息，不含 `content`；需要正文时，调用查询记忆详情接口。

> **说明**

> 记忆库不存在或不可访问时返回 404 `InvalidMemoryStore.NotFound`。`path_prefix`、`depth`、`order_by`、`limit` 或下一页标识不合法时返回 400 `InvalidParameter`；翻页期间保持筛选条件和每页数量不变。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**memory_store_id** `string` `必选`  |  记忆库 ID

用于指定目标记忆库，以 `memstore-` 开头。传入创建或查询记忆库接口返回的完整 ID，不要自行拼接。

### Query 参数

> 在 URL Query String 中传入。

**depth** `integer`  |  折叠层数

控制从 `path_prefix` 之后展示的目录层数。省略时，平铺返回全部匹配的记忆。

例如，`path_prefix` 为 `/preferences/` 且 `depth` 为 `1` 时：

* `/preferences/language.md` 作为 `memory` 返回。

* 更深层级的记忆合并为 `/preferences/editors/` 等 `memory_prefix` 项。

> **说明**

> 取值必须大于等于 1。取值大于匹配路径的实际目录层级时，所有匹配的记忆均以 `memory` 类型返回，不再生成 `memory_prefix` 折叠项。

**最小值**：`1`

**limit** `integer` `默认值 100`  |  每页数量

单页返回的记忆条目数量。

**取值范围**：`[1, 2000]`

**order_by** `string` `默认值 path`  |  排序字段

指定列表排序方式。可选值：`path`、`updated_at`、`created_at`。

> **说明**

* > `path`：按路径字典序排列。

* > `updated_at`：按更新时间倒序排列。

* > `created_at`：按创建时间倒序排列。

**page** `string`  |  下一页标识

上一页响应返回的下一页标识。首次请求时省略；后续请求将 `next_page` 的值原样传入。

> **说明**

> 下一页标识与 `path_prefix`、`depth`、`order_by` 和 `limit` 绑定。翻页过程中修改任一参数会返回 400 `InvalidParameter`。

**path_prefix** `string`  |  路径前缀

按记忆 `path` 字段的目录前缀筛选。非空值必须以 `/` 开头；服务端按目录边界匹配，`/foo` 与 `/foo/` 等价，不会匹配 `/foobar.md`。

## 响应参数

**data** `object[]`  |  记忆列表

记忆列表项。`type` 为 `memory` 时返回文件元信息；`type` 为 `memory_prefix` 时返回折叠目录的 `path` 和 `memory_count`。

**path** `string`  |  记忆路径

`data.path`

记忆文件或折叠目录的路径；`memory_prefix` 类型时以 `/` 结尾。

**type** `string`  |  列表项类型

`data.type`

列表项类型。`memory` 表示记忆文件，`memory_prefix` 表示折叠目录。

**content_sha256** `string`  |  内容摘要

`data.content_sha256`

记忆正文的 SHA\-256 摘要，以小写十六进制字符串表示，仅 `type` 为 `memory` 时返回。

**content_size_bytes** `integer`  |  内容字节数

`data.content_size_bytes`

记忆正文采用 UTF\-8 编码后的字节数，仅 `type` 为 `memory` 时返回。

**created_at** `string`  |  创建时间

`data.created_at`

创建时间，仅 `type` 为 `memory` 时返回，采用 RFC 3339 UTC 格式。

**id** `string`  |  记忆 ID

`data.id`

服务端生成的记忆 ID，仅 `type` 为 `memory` 时返回。后续查询、更新或删除记忆时，作为 `memory_id` 路径参数传入。

**memory_count** `integer`  |  记忆条数

`data.memory_count`

折叠目录下的记忆条数，仅 `type` 为 `memory_prefix` 时返回。

**memory_store_id** `string`  |  记忆库 ID

`data.memory_store_id`

该记忆所属的记忆库 ID，仅 `type` 为 `memory` 时返回。

**memory_version_id** `string`  |  版本 ID

`data.memory_version_id`

记忆条目的当前版本标识，仅 `type` 为 `memory` 时返回。内容或路径成功更新后，该值会变化。

**updated_at** `string`  |  更新时间

`data.updated_at`

最后更新时间，仅 `type` 为 `memory` 时返回，采用 RFC 3339 UTC 格式。

**next_page** `string`  |  下一页标识

下一页标识。返回非空值时，将其原样传入下一次请求的 `page` 参数；无更多数据时不返回该字段。

**prefixes** `string[]`  |  折叠前缀列表

当前返回空数组。折叠目录通过 `data[]` 中 `type` 为 `memory_prefix` 的列表项返回。

---

<a id="doc-2555976"></a>

## Memory Stores / 记忆条目 / 查询记忆详情

> 来源：[https://docs.volcengine.com/docs/82379/2555976?lang=zh](https://docs.volcengine.com/docs/82379/2555976?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/memory_stores/{memory_store_id}/memories/{memory_id}`

按 ID 查询单条记忆的完整信息，包括 `content` 正文。

* 浏览路径和精简元信息时，使用查询记忆列表接口。

* 获取某条记忆的完整正文时，使用本接口，并传入同一记忆库下的完整记忆 ID。

调用前需已创建记忆库和记忆条目。

> **说明**

> 记忆库不存在或不可访问时返回 404 `InvalidMemoryStore.NotFound`；记忆不存在时返回 404 `ResourceNotFound`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/ark/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**memory_id** `string` `必选`  |  记忆 ID

用于定位要查询的记忆，以 `mem-` 开头。传入创建、列表或更新接口返回的完整 ID，不要自行拼接。

**memory_store_id** `string` `必选`  |  记忆库 ID

用于指定记忆所属的记忆库，以 `memstore-` 开头。传入创建或列表接口返回的完整 ID，不要自行拼接。

## 响应参数

**content** `string`  |  记忆内容

记忆正文，为 UTF\-8 文本。本接口返回 `content`；可结合 `content_sha256` 和 `content_size_bytes` 校验完整性。

**content_sha256** `string`  |  内容摘要

记忆正文的 SHA\-256 摘要，以小写十六进制字符串表示，可用于校验内容完整性。

**content_size_bytes** `integer`  |  内容字节数

记忆正文采用 UTF\-8 编码后的字节数。

**created_at** `string`  |  创建时间

记忆创建时间，采用 RFC 3339 UTC 格式。

**created_by** `object`  |  创建者

创建该记忆的操作者信息。

**type** `string`  |  操作者类型

`created_by.type`

操作者类型。`user_actor` 表示通过用户身份写入，`session_actor` 表示会话中的智能体写入。

**session_id** `string`  |  会话 ID

`created_by.session_id`

写入该记忆的会话 ID，仅 `type` 为 `session_actor` 时返回。

**user_id** `string`  |  用户 ID

`created_by.user_id`

写入该记忆的用户 ID，仅 `type` 为 `user_actor` 时返回。

**id** `string`  |  记忆 ID

服务端生成的记忆 ID，以 `mem-` 开头。后续查询、更新或删除记忆时，作为 `memory_id` 路径参数传入。

**memory_store_id** `string`  |  记忆库 ID

该记忆所属的记忆库 ID。

**memory_version_id** `string`  |  版本 ID

记忆条目的当前版本标识。内容或路径成功更新后，该值会变化。

**path** `string`  |  记忆路径

记忆在记忆库中的文件路径。

**type** `string`  |  对象类型

对象类型，固定为 `memory`。

**updated_at** `string`  |  更新时间

记忆最后更新时间，采用 RFC 3339 UTC 格式。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询记忆详情\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/memory_stores/<MEMORY_STORE_ID>/memories/<MEMORY_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"mem-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content\\\": \\\"Q3 目标：完成托管智能体接口全量上线。\\\",\\n  \\\"content_sha256\\\": \\\"e774ea541686b734b4d19d3460264bc350ecaebef7f45e7ca2bc31a712b2a694\\\",\\n  \\\"content_size_bytes\\\": 54,\\n  \\\"memory_version_id\\\": \\\"<MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:51Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"7Atn8Adx\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nmemory = client.memory_stores.memories.retrieve(\\n    \\\"<MEMORY_STORE_ID>\\\", \\\"<MEMORY_ID>\\\"\\n)\\nprint(memory)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"mem-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content\\\": \\\"Q3 目标：完成托管智能体接口全量上线。\\\",\\n  \\\"content_sha256\\\": \\\"e774ea541686b734b4d19d3460264bc350ecaebef7f45e7ca2bc31a712b2a694\\\",\\n  \\\"content_size_bytes\\\": 54,\\n  \\\"memory_version_id\\\": \\\"<MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:51Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"OP2i48rI\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.memory.Memory;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Memory memory = service.getMemory(\\\"<MEMORY_STORE_ID>\\\", \\\"<MEMORY_ID>\\\");\\n        System.out.println(memory);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"mem-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content\\\": \\\"Q3 目标：完成托管智能体接口全量上线。\\\",\\n  \\\"content_sha256\\\": \\\"e774ea541686b734b4d19d3460264bc350ecaebef7f45e7ca2bc31a712b2a694\\\",\\n  \\\"content_size_bytes\\\": 54,\\n  \\\"memory_version_id\\\": \\\"<MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:51Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"zNxZCQfp\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tmem, err := client.GetMemory(ctx, \\\"<MEMORY_STORE_ID>\\\", \\\"<MEMORY_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(mem)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"mem-<VALUE>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content\\\": \\\"Q3 目标：完成托管智能体接口全量上线。\\\",\\n  \\\"content_sha256\\\": \\\"e774ea541686b734b4d19d3460264bc350ecaebef7f45e7ca2bc31a712b2a694\\\",\\n  \\\"content_size_bytes\\\": 54,\\n  \\\"memory_version_id\\\": \\\"<MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:51Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"BHof6cpu\"}],\"key\":\"o61a0ed3\"}]}"} />);
```

---

<a id="doc-2555977"></a>

## Memory Stores / 记忆条目 / 更新记忆

> 来源：[https://docs.volcengine.com/docs/82379/2555977?lang=zh](https://docs.volcengine.com/docs/82379/2555977?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/memory_stores/{memory_store_id}/memories/{memory_id}`

按字段更新记忆的正文、路径或两者；未传字段保持不变。更新 `path` 后，响应会返回新的记忆 ID，旧 ID 立即失效，继续使用旧 ID 查询、更新或删除会返回 404 `ResourceNotFound`；后续请求必须改用响应中的新 ID。

> **说明**

* > 并发修改导致冲突时，重新查询最新记忆后再重试。

* > 更新响应不返回记忆正文（`content`）。需要确认更新后的正文时，调用查询记忆详情接口。

* > 仅传入与当前值相同的 `path` 且不传 `content` 时，不会产生实际更新，ID、版本标识和更新时间保持不变。

* > **常见失败原因**：包括记忆库或记忆不存在、路径或内容不合法、目标路径已存在、正文超过 100 KiB，以及并发修改冲突。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**memory_id** `string` `必选`  |  记忆 ID

用于定位要更新的记忆，以 `mem-` 开头。传入创建、列表或更新接口返回的完整 ID，不要自行拼接。

**memory_store_id** `string` `必选`  |  记忆库 ID

用于指定记忆所属的记忆库，以 `memstore-` 开头。传入创建或查询记忆库接口返回的完整 ID，不要自行拼接。

### Body 参数

**content** `string`  |  记忆内容

用于替换现有正文的记忆内容。省略时保持现有正文不变。

> **注意**

> 记忆正文必须是有效的 UTF\-8 文本，且不得超过 102400 字节（100 KiB）。`content` 与 `path` 至少提供一个。

**path** `string`  |  记忆路径

用于重命名记忆的文件路径。省略时保持现有路径不变。

> **注意**

> 路径必须以 `/` 开头，以 `.md` 或 `.txt` 结尾，UTF\-8 编码后不得超过 1024 字节，且不得包含控制字符、`%`、`;` 或 `?`；路径段不得为空、`.` 或 `..`。`content` 与 `path` 至少提供一个。

## 响应参数

**content_sha256** `string`  |  内容摘要

记忆正文的 SHA\-256 摘要，以小写十六进制字符串表示，可用于校验内容完整性。

**content_size_bytes** `integer`  |  内容字节数

记忆正文采用 UTF\-8 编码后的字节数。

**created_at** `string`  |  创建时间

记忆创建时间，采用 RFC 3339 UTC 格式。

**created_by** `object`  |  创建者

创建该记忆的操作者信息。

**type** `string`  |  操作者类型

`created_by.type`

操作者类型。`user_actor` 表示通过用户身份写入，`session_actor` 表示会话中的智能体写入。

**session_id** `string`  |  会话 ID

`created_by.session_id`

写入该记忆的会话 ID，仅 `type` 为 `session_actor` 时返回。

**user_id** `string`  |  用户 ID

`created_by.user_id`

写入该记忆的用户 ID，仅 `type` 为 `user_actor` 时返回。

**id** `string`  |  记忆 ID

服务端生成的记忆 ID，以 `mem-` 开头。后续查询、更新或删除记忆时，作为 `memory_id` 路径参数传入。

**memory_store_id** `string`  |  记忆库 ID

该记忆所属的记忆库 ID。

**memory_version_id** `string`  |  版本 ID

记忆条目的当前版本标识。内容或路径成功更新后，该值会变化。

**path** `string`  |  记忆路径

记忆在记忆库中的文件路径。

**type** `string`  |  对象类型

对象类型，固定为 `memory`。

**updated_at** `string`  |  更新时间

记忆最后更新时间，采用 RFC 3339 UTC 格式。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"更新记忆条目\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/memory_stores/<MEMORY_STORE_ID>/memories/<MEMORY_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d @- <<'EOF'\\n{\\n  \\\"content\\\": \\\"Q3 目标（已修订）：完成托管智能体接口全量上线，并接入 skill hub。\\\"\\n}\\nEOF\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_ID>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content_sha256\\\": \\\"046f9e0b839a060b93aca62932d586e2d6d70f03b6c248d02345dc98c4d8ec3d\\\",\\n  \\\"content_size_bytes\\\": 91,\\n  \\\"memory_version_id\\\": \\\"<NEW_MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:57Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"l96mJDZU\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nmemory = client.memory_stores.memories.update(\\n    \\\"<MEMORY_STORE_ID>\\\",\\n    \\\"<MEMORY_ID>\\\",\\n    content=\\\"Q3 目标（已修订）：完成托管智能体接口全量上线，并接入 skill hub。\\\",\\n)\\nprint(memory)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_ID>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content_sha256\\\": \\\"046f9e0b839a060b93aca62932d586e2d6d70f03b6c248d02345dc98c4d8ec3d\\\",\\n  \\\"content_size_bytes\\\": 91,\\n  \\\"memory_version_id\\\": \\\"<NEW_MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:57Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"yopEeJdX\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.models.memory.Memory;\\nimport com.volcengine.ark.runtime.models.memory.UpdateMemoryRequest;\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Memory memory = service.updateMemory(\\n                \\\"<MEMORY_STORE_ID>\\\", \\\"<MEMORY_ID>\\\",\\n                UpdateMemoryRequest.builder()\\n                        .content(\\\"Q3 目标（已修订）：完成托管智能体接口全量上线，并接入 skill hub。\\\")\\n                        .build());\\n        System.out.println(memory);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_ID>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content_sha256\\\": \\\"046f9e0b839a060b93aca62932d586e2d6d70f03b6c248d02345dc98c4d8ec3d\\\",\\n  \\\"content_size_bytes\\\": 91,\\n  \\\"memory_version_id\\\": \\\"<NEW_MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:57Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"C9d7UeGM\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n\\tmemorymodel \\\"github.com/volcengine/ark-runtime-go/arkruntime/model/memory\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tmem, err := client.UpdateMemory(ctx, \\\"<MEMORY_STORE_ID>\\\", \\\"<MEMORY_ID>\\\", &memorymodel.UpdateMemoryRequest{\\n\\t\\tContent: memorymodel.NewOptString(\\\"Q3 目标（已修订）：完成托管智能体接口全量上线，并接入 skill hub。\\\"),\\n\\t})\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(mem)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_ID>\\\",\\n  \\\"type\\\": \\\"memory\\\",\\n  \\\"memory_store_id\\\": \\\"<MEMORY_STORE_ID>\\\",\\n  \\\"path\\\": \\\"/notes/2026/q3-plan.md\\\",\\n  \\\"content_sha256\\\": \\\"046f9e0b839a060b93aca62932d586e2d6d70f03b6c248d02345dc98c4d8ec3d\\\",\\n  \\\"content_size_bytes\\\": 91,\\n  \\\"memory_version_id\\\": \\\"<NEW_MEMORY_VERSION_ID>\\\",\\n  \\\"created_by\\\": {\\\"type\\\": \\\"user_actor\\\", \\\"user_id\\\": \\\"<USER_ID>\\\"},\\n  \\\"created_at\\\": \\\"2026-09-17T16:02:50Z\\\",\\n  \\\"updated_at\\\": \\\"2026-09-17T16:02:57Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"VFcKnKah\"}],\"key\":\"tOsCq2iN\"}]}"} />);
```

---

<a id="doc-2555978"></a>

## Memory Stores / 记忆条目 / 删除记忆

> 来源：[https://docs.volcengine.com/docs/82379/2555978?lang=zh](https://docs.volcengine.com/docs/82379/2555978?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/memory_stores/{memory_store_id}/memories/{memory_id}`

删除单条记忆条目。删除后，原 `path` 可用于重新创建同名记忆。仅删除单条记忆时使用本接口；需要删除整个记忆库及其中全部记忆时，使用删除记忆库接口。

> **注意**

> 即使所属记忆库已挂载到会话，也可以删除该记忆。删除后，相关会话将无法再读取该条目；删除前需确认业务影响。

> **说明**

> 当记忆库不存在或当前账号、项目无权访问时，统一返回 404 `InvalidMemoryStore.NotFound`；记忆不存在时返回 404 `ResourceNotFound`。重复删除已不存在的记忆时，可将 404 `ResourceNotFound` 视为目标记忆已不存在。并发修改导致删除失败时返回 409 `ResourceConflict`，重新查询后再重试。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/ark/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**memory_id** `string` `必选`  |  记忆 ID

用于定位要删除的记忆，以 `mem-` 开头。传入创建、列表或更新接口返回的完整 ID，不要自行拼接。

**memory_store_id** `string` `必选`  |  记忆库 ID

用于指定记忆所属的记忆库，以 `memstore-` 开头。传入创建或查询接口返回的完整 ID，不要自行拼接。

## 响应参数

**id** `string`  |  记忆 ID

已删除的记忆条目 ID，与请求中的 `memory_id` 相同。

**type** `string`  |  对象类型

对象类型，固定为 `memory_deleted`。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"删除记忆条目\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":true,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X DELETE \\\"https://ark.cn-beijing.volces.com/api/v3/memory_stores/<MEMORY_STORE_ID>/memories/<MEMORY_ID>\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"Bash\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_ID>\\\",\\n  \\\"type\\\": \\\"memory_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"OazOgIXa\"},{\"title\":\"Python\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"import os\\n\\nfrom arkruntime import Ark\\n\\nclient = Ark(\\n    api_key=os.environ[\\\"ARK_API_KEY\\\"],\\n    base_url=\\\"https://ark.cn-beijing.volces.com/api/v3\\\",\\n)\\n\\nresponse = client.memory_stores.memories.delete(\\\"<MEMORY_STORE_ID>\\\", \\\"<MEMORY_ID>\\\")\\nprint(response)\",\"inputLanguage\":\"python\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_ID>\\\",\\n  \\\"type\\\": \\\"memory_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"5wkzqTcP\"},{\"title\":\"Java\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"// pom.xml 依赖：\\n//   <dependency>\\n//     <groupId>com.volcengine</groupId>\\n//     <artifactId>ark-runtime</artifactId>\\n//     <version>0.9.0</version>\\n//   </dependency>\\nimport com.volcengine.ark.runtime.service.ArkService;\\n\\npublic class Main {\\n    public static void main(String[] args) throws Exception {\\n        ArkService service = ArkService.builder()\\n                .apiKey(System.getenv(\\\"ARK_API_KEY\\\"))\\n                .baseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\")\\n                .build();\\n\\n        Object response = service.deleteMemory(\\\"<MEMORY_STORE_ID>\\\", \\\"<MEMORY_ID>\\\");\\n        System.out.println(response);\\n\\n        service.shutdownExecutor();\\n    }\\n}\",\"inputLanguage\":\"java\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_ID>\\\",\\n  \\\"type\\\": \\\"memory_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"OXrehSDK\"},{\"title\":\"Go\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"package main\\n\\nimport (\\n\\t\\\"context\\\"\\n\\t\\\"fmt\\\"\\n\\t\\\"os\\\"\\n\\n\\t\\\"github.com/volcengine/ark-runtime-go/arkruntime\\\"\\n)\\n\\nfunc main() {\\n\\tctx := context.Background()\\n    client := arkruntime.NewClientWithApiKey(\\n\\t\\tos.Getenv(\\\"ARK_API_KEY\\\"),\\n        arkruntime.WithBaseUrl(\\\"https://ark.cn-beijing.volces.com/api/v3\\\"),\\n\\t)\\n\\n\\tresponse, err := client.DeleteMemory(ctx, \\\"<MEMORY_STORE_ID>\\\", \\\"<MEMORY_ID>\\\")\\n\\tif err != nil {\\n\\t\\tpanic(err)\\n\\t}\\n\\tfmt.Println(response)\\n}\",\"inputLanguage\":\"go\",\"outputCode\":\"{\\n  \\\"id\\\": \\\"<MEMORY_ID>\\\",\\n  \\\"type\\\": \\\"memory_deleted\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"MWNzQaBw\"}],\"key\":\"QqKQdgHQ\"}]}"} />);
```

---

<a id="doc-2709556"></a>

## Dreams / 创建 Dream

> 来源：[https://docs.volcengine.com/docs/82379/2709556?lang=zh](https://docs.volcengine.com/docs/82379/2709556?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/dreams`

创建一个异步记忆整理任务。每个任务读取一个已有 Memory Store 和 1～100 个历史 Session，生成一个新的 Memory Store，不修改输入 Memory Store。

输出 Memory Store 会与任务一起创建，但在任务处于 `pending` 或 `running` 状态时不可挂载、读取或修改。任务最长执行 48 小时。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Body 参数

**inputs** `object[]` `必选`  |  任务输入

任务输入，必须恰好包含一个 `memory_store` 输入和一个 `sessions` 输入。

源记忆库输入 `object`

指定一个源 Memory Store。

**memory_store_id** `string` `必选`  |  源记忆库 ID

`inputs.memory_store_id`

源 Memory Store ID，不能仅包含空白字符。

**type** `string` `必选`  |  输入类型

`inputs.type`

输入类型，固定为 `memory_store`。

历史会话输入 `object`

指定一组历史 Session。

**session_ids** `string[]` `必选`  |  历史会话 ID

`inputs.session_ids`

历史 Session ID 列表，需包含 1～100 个不重复且不能仅包含空白字符的 ID。

**type** `string` `必选`  |  输入类型

`inputs.type`

输入类型，固定为 `sessions`。

**model** `string` `必选`  |  模型 ID

执行记忆整理任务的模型 ID。模型必须已在当前项目中开通。

**output_memory_store_name** `string` `必选`  |  输出记忆库名称

输出 Memory Store 的名称，长度为 1～64 个 Unicode 字符，不能仅包含空白字符。

**instructions** `string`  |  整理指令

记忆整理要求，例如主题筛选、隐私信息剥离和归档规则。最多包含 4096 个 Unicode 字符。

**output_memory_store_description** `string`  |  输出记忆库描述

输出 Memory Store 的描述，最多包含 300 个 Unicode 字符。省略时使用空描述。

## 响应参数

**created_at** `string`  |  创建时间

任务创建时间，RFC 3339 格式。

**id** `string`  |  Dream ID

Dream 任务的唯一标识符，格式为 `drm-` 开头的字符串。

**inputs** `object[]`  |  任务输入

创建任务时保存的输入快照。

源记忆库输入 `object`

创建任务时保存的源 Memory Store 输入。

**memory_store_id** `string`  |  源记忆库 ID

`inputs.memory_store_id`

源 Memory Store ID。

**type** `string`  |  输入类型

`inputs.type`

输入类型，固定为 `memory_store`。

历史会话输入 `object`

创建任务时保存的历史 Session 输入。

**session_ids** `string[]`  |  历史会话 ID

`inputs.session_ids`

创建任务时保存的历史 Session ID 列表。

**type** `string`  |  输入类型

`inputs.type`

输入类型，固定为 `sessions`。

**model** `object`  |  模型信息

执行记忆整理任务的模型信息。

**id** `string`  |  模型 ID

`model.id`

执行记忆整理任务的模型 ID。

**outputs** `object[]`  |  任务输出

Dream 创建的输出 Memory Store。访问时机和内容完整性由 `status` 表示。

**memory_store_id** `string`  |  输出记忆库 ID

`outputs.memory_store_id`

Dream 创建的输出 Memory Store ID。

**type** `string`  |  输出类型

`outputs.type`

输出类型，固定为 `memory_store`。

**status** `string`  |  任务状态

Dream 任务状态。创建成功后通常为 `pending`。

* `pending`：任务已受理，正在等待执行，输出 Memory Store 尚不可访问。

* `running`：任务正在执行，输出 Memory Store 尚不可访问。

* `completed`：任务已完成，输出 Memory Store 可以使用。

* `failed`：任务执行失败，输出 Memory Store 可以访问，但内容可能为空或不完整；可通过 `error` 查看原因。

* `canceled`：任务已取消，输出 Memory Store 可以访问，但内容可能为空或不完整。

**type** `string`  |  对象类型

对象类型，固定为 `dream`。

**ended_at** `string`  |  结束时间

任务进入终态的时间，RFC 3339 格式。任务未结束时为 `null`。

**error** `object`  |  失败信息

任务异步执行失败的信息。任务未失败时为 `null`。

**message** `string`  |  错误信息

`error.message`

Dream 执行失败的原因，用于定位任务失败问题。

**type** `string`  |  错误类型

`error.type`

错误类型。`timeout` 表示任务超时；`internal_error` 表示任务执行期间发生内部错误。

**instructions** `string`  |  整理指令

创建任务时传入的记忆整理要求。未传入时为 `null`。

**running_time** `number`  |  累计运行时长

Dream 排除空闲间隔后的累计运行时长，单位为秒。暂未获得时为 `null`。

**usage** `object`  |  用量统计

任务的 Token 用量。值为 `null` 时表示用量未知，不能解释为零消耗。

**cache_creation_input_tokens** `integer`  |  缓存创建 Token 数

`usage.cache_creation_input_tokens`

写入缓存的输入 Token 数。

**cache_read_input_tokens** `integer`  |  缓存读取 Token 数

`usage.cache_read_input_tokens`

从缓存读取的输入 Token 数。

**input_tokens** `integer`  |  输入 Token 数

`usage.input_tokens`

本次 Dream 执行消耗的输入 token 数。

**output_tokens** `integer`  |  输出 Token 数

`usage.output_tokens`

本次 Dream 执行生成的输出 token 数。

---

<a id="doc-2709557"></a>

## Dreams / 查询 Dream 列表

> 来源：[https://docs.volcengine.com/docs/82379/2709557?lang=zh](https://docs.volcengine.com/docs/82379/2709557?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/dreams`

分页查询当前账号和项目下的 Dream 任务。支持按任务状态和输入 Memory Store 筛选，并按创建时间升序或降序返回。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**limit** `integer` `默认值 20`  |  每页数量

每页返回的 Dream 数量，取值范围为 1～100。

**取值范围**：`[1, 100]`

**order** `string` `默认值 desc`  |  排序方式

Dream 的创建时间排序方式。`asc` 表示升序，`desc` 表示降序。

**page** `string`  |  下一页标识

首次请求时省略该参数。

后续请求将上一次响应返回的 `next_page` 原样传入该参数。

不要解析、生成或修改该值；该值必须与当前账号、项目、状态、输入 Memory Store 筛选条件和排序方式匹配。

**source_memory_store_query** `string`  |  输入记忆库筛选

按输入 Memory Store 筛选 Dream。传入完整 ID 时精确匹配；传入名称时执行子串匹配，其中 `%`、`_` 和反斜线均按普通字符处理。

**status** `string[]`  |  状态过滤

按 Dream 状态过滤。可以重复传入该 query 参数，匹配任一指定状态；省略时返回所有状态。可选值：`pending`、`running`、`completed`、`failed`、`canceled`。

## 响应参数

**data** `object[]`  |  Dream 列表

当前页的 Dream 列表，按 `order` 指定的创建时间顺序返回。

**created_at** `string`  |  创建时间

`data.created_at`

任务创建时间，RFC 3339 格式。

**id** `string`  |  Dream ID

`data.id`

Dream 任务的唯一标识符，格式为 `drm-` 开头的字符串。

**inputs** `object[]`  |  任务输入

`data.inputs`

创建任务时保存的输入快照。

源记忆库输入 `object`

创建任务时保存的源 Memory Store 输入。

**memory_store_id** `string`  |  源记忆库 ID

`data.inputs.memory_store_id`

源 Memory Store ID。

**type** `string`  |  输入类型

`data.inputs.type`

输入类型，固定为 `memory_store`。

**memory_store_name** `string`  |  输入记忆库名称

`data.inputs.memory_store_name`

输入 Memory Store 的当前名称。关联的 Memory Store 已删除时省略。

历史会话输入 `object`

创建任务时保存的历史 Session 输入。

**session_ids** `string[]`  |  历史会话 ID

`data.inputs.session_ids`

创建任务时保存的历史 Session ID 列表。

**type** `string`  |  输入类型

`data.inputs.type`

输入类型，固定为 `sessions`。

**model** `object`  |  模型信息

`data.model`

执行记忆整理任务的模型信息。

**id** `string`  |  模型 ID

`data.model.id`

执行记忆整理任务的模型 ID。

**outputs** `object[]`  |  任务输出

`data.outputs`

Dream 创建的输出 Memory Store。访问时机和内容完整性由 `status` 表示。

**memory_store_id** `string`  |  输出记忆库 ID

`data.outputs.memory_store_id`

Dream 创建的输出 Memory Store ID。

**type** `string`  |  输出类型

`data.outputs.type`

输出类型，固定为 `memory_store`。

**memory_store_name** `string`  |  输出记忆库名称

`data.outputs.memory_store_name`

输出 Memory Store 的当前名称。关联的 Memory Store 已删除时省略。

**status** `string`  |  任务状态

`data.status`

Dream 任务状态。

* `pending`：任务已受理，正在等待执行，输出 Memory Store 尚不可访问。

* `running`：任务正在执行，输出 Memory Store 尚不可访问。

* `completed`：任务已完成，输出 Memory Store 可以使用。

* `failed`：任务执行失败，输出 Memory Store 可以访问，但内容可能为空或不完整；可通过 `error` 查看原因。

* `canceled`：任务已取消，输出 Memory Store 可以访问，但内容可能为空或不完整。

**type** `string`  |  对象类型

`data.type`

对象类型，固定为 `dream`。

**ended_at** `string`  |  结束时间

`data.ended_at`

任务进入终态的时间，RFC 3339 格式。任务未结束时为 `null`。

**error** `object`  |  失败信息

`data.error`

任务异步执行失败的信息。任务未失败时为 `null`。

**message** `string`  |  错误信息

`data.error.message`

Dream 执行失败的原因，用于定位任务失败问题。

**type** `string`  |  错误类型

`data.error.type`

错误类型。`timeout` 表示任务超时；`internal_error` 表示任务执行期间发生内部错误。

**instructions** `string`  |  整理指令

`data.instructions`

创建任务时传入的记忆整理要求。未传入时为 `null`。

**running_time** `number`  |  累计运行时长

`data.running_time`

Dream 排除空闲间隔后的累计运行时长，单位为秒。暂未获得时为 `null`。

**usage** `object`  |  用量统计

`data.usage`

任务的 Token 用量。值为 `null` 时表示用量未知，不能解释为零消耗。

**cache_creation_input_tokens** `integer`  |  缓存创建 Token 数

`data.usage.cache_creation_input_tokens`

写入缓存的输入 Token 数。

**cache_read_input_tokens** `integer`  |  缓存读取 Token 数

`data.usage.cache_read_input_tokens`

从缓存读取的输入 Token 数。

**input_tokens** `integer`  |  输入 Token 数

`data.usage.input_tokens`

本次 Dream 执行消耗的输入 token 数。

**output_tokens** `integer`  |  输出 Token 数

`data.usage.output_tokens`

本次 Dream 执行生成的输出 token 数。

**next_page** `string`  |  下一页标识

下一页标识。响应未返回 `next_page` 时，表示无更多数据，应停止分页查询。

**total_count** `integer`  |  Dream 总数

满足当前筛选条件的 Dream 总数，不受分页影响。

---

<a id="doc-2709558"></a>

## Dreams / 查询 Dream

> 来源：[https://docs.volcengine.com/docs/82379/2709558?lang=zh](https://docs.volcengine.com/docs/82379/2709558?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/dreams/{dream_id}`

查询指定 Dream 任务的状态、输入、输出、累计运行时长、用量和失败信息。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**dream_id** `string` `必选`  |  Dream ID

要查询的 Dream 任务 ID，格式为 `drm-` 开头的字符串。

## 响应参数

**created_at** `string`  |  创建时间

任务创建时间，RFC 3339 格式。

**id** `string`  |  Dream ID

Dream 任务的唯一标识符，格式为 `drm-` 开头的字符串。

**inputs** `object[]`  |  任务输入

创建任务时保存的输入快照。

源记忆库输入 `object`

创建任务时保存的源 Memory Store 输入。

**memory_store_id** `string`  |  源记忆库 ID

`inputs.memory_store_id`

源 Memory Store ID。

**type** `string`  |  输入类型

`inputs.type`

输入类型，固定为 `memory_store`。

历史会话输入 `object`

创建任务时保存的历史 Session 输入。

**session_ids** `string[]`  |  历史会话 ID

`inputs.session_ids`

创建任务时保存的历史 Session ID 列表。

**type** `string`  |  输入类型

`inputs.type`

输入类型，固定为 `sessions`。

**model** `object`  |  模型信息

执行记忆整理任务的模型信息。

**id** `string`  |  模型 ID

`model.id`

执行记忆整理任务的模型 ID。

**outputs** `object[]`  |  任务输出

Dream 创建的输出 Memory Store。访问时机和内容完整性由 `status` 表示。

**memory_store_id** `string`  |  输出记忆库 ID

`outputs.memory_store_id`

Dream 创建的输出 Memory Store ID。

**type** `string`  |  输出类型

`outputs.type`

输出类型，固定为 `memory_store`。

**status** `string`  |  任务状态

Dream 任务状态。

* `pending`：任务已受理，正在等待执行，输出 Memory Store 尚不可访问。

* `running`：任务正在执行，输出 Memory Store 尚不可访问。

* `completed`：任务已完成，输出 Memory Store 可以使用。

* `failed`：任务执行失败，输出 Memory Store 可以访问，但内容可能为空或不完整；可通过 `error` 查看原因。

* `canceled`：任务已取消，输出 Memory Store 可以访问，但内容可能为空或不完整。

**type** `string`  |  对象类型

对象类型，固定为 `dream`。

**ended_at** `string`  |  结束时间

任务进入终态的时间，RFC 3339 格式。任务未结束时为 `null`。

**error** `object`  |  失败信息

任务异步执行失败的信息。任务未失败时为 `null`。

**message** `string`  |  错误信息

`error.message`

Dream 执行失败的原因，用于定位任务失败问题。

**type** `string`  |  错误类型

`error.type`

错误类型。`timeout` 表示任务超时；`internal_error` 表示任务执行期间发生内部错误。

**instructions** `string`  |  整理指令

创建任务时传入的记忆整理要求。未传入时为 `null`。

**running_time** `number`  |  累计运行时长

Dream 排除空闲间隔后的累计运行时长，单位为秒。暂未获得时为 `null`。

**usage** `object`  |  用量统计

任务的 Token 用量。值为 `null` 时表示用量未知，不能解释为零消耗。

**cache_creation_input_tokens** `integer`  |  缓存创建 Token 数

`usage.cache_creation_input_tokens`

写入缓存的输入 Token 数。

**cache_read_input_tokens** `integer`  |  缓存读取 Token 数

`usage.cache_read_input_tokens`

从缓存读取的输入 Token 数。

**input_tokens** `integer`  |  输入 Token 数

`usage.input_tokens`

本次 Dream 执行消耗的输入 token 数。

**output_tokens** `integer`  |  输出 Token 数

`usage.output_tokens`

本次 Dream 执行生成的输出 token 数。

---

<a id="doc-2709559"></a>

## Dreams / 取消 Dream

> 来源：[https://docs.volcengine.com/docs/82379/2709559?lang=zh](https://docs.volcengine.com/docs/82379/2709559?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/dreams/{dream_id}/cancel`

请求取消处于 `pending` 或 `running` 状态的 Dream。已经处于 `canceled` 状态的任务会直接返回当前任务；其他终态任务不能取消。

接口先记录取消意图，再由后台任务确认执行停止。响应中的 `status` 可能仍为 `pending` 或 `running`，需要继续查询任务，直到进入终态。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**dream_id** `string` `必选`  |  Dream ID

要取消的 Dream 任务 ID，格式为 `drm-` 开头的字符串。

## 响应参数

**created_at** `string`  |  创建时间

任务创建时间，RFC 3339 格式。

**id** `string`  |  Dream ID

Dream 任务的唯一标识符，格式为 `drm-` 开头的字符串。

**inputs** `object[]`  |  任务输入

创建任务时保存的输入快照。

源记忆库输入 `object`

创建任务时保存的源 Memory Store 输入。

**memory_store_id** `string`  |  源记忆库 ID

`inputs.memory_store_id`

源 Memory Store ID。

**type** `string`  |  输入类型

`inputs.type`

输入类型，固定为 `memory_store`。

历史会话输入 `object`

创建任务时保存的历史 Session 输入。

**session_ids** `string[]`  |  历史会话 ID

`inputs.session_ids`

创建任务时保存的历史 Session ID 列表。

**type** `string`  |  输入类型

`inputs.type`

输入类型，固定为 `sessions`。

**model** `object`  |  模型信息

执行记忆整理任务的模型信息。

**id** `string`  |  模型 ID

`model.id`

执行记忆整理任务的模型 ID。

**outputs** `object[]`  |  任务输出

Dream 创建的输出 Memory Store。访问时机和内容完整性由 `status` 表示。

**memory_store_id** `string`  |  输出记忆库 ID

`outputs.memory_store_id`

Dream 创建的输出 Memory Store ID。

**type** `string`  |  输出类型

`outputs.type`

输出类型，固定为 `memory_store`。

**status** `string`  |  任务状态

Dream 任务的当前状态。取消请求被记录后，响应仍可能为 `pending` 或 `running`。

* `pending`：任务已受理，正在等待执行，输出 Memory Store 尚不可访问。

* `running`：任务正在执行，输出 Memory Store 尚不可访问。

* `completed`：任务已完成，输出 Memory Store 可以使用。

* `failed`：任务执行失败，输出 Memory Store 可以访问，但内容可能为空或不完整；可通过 `error` 查看原因。

* `canceled`：任务已取消，输出 Memory Store 可以访问，但内容可能为空或不完整。

**type** `string`  |  对象类型

对象类型，固定为 `dream`。

**ended_at** `string`  |  结束时间

任务进入终态的时间，RFC 3339 格式。任务未结束时为 `null`。

**error** `object`  |  失败信息

任务异步执行失败的信息。任务未失败时为 `null`。

**message** `string`  |  错误信息

`error.message`

Dream 执行失败的原因，用于定位任务失败问题。

**type** `string`  |  错误类型

`error.type`

错误类型。`timeout` 表示任务超时；`internal_error` 表示任务执行期间发生内部错误。

**instructions** `string`  |  整理指令

创建任务时传入的记忆整理要求。未传入时为 `null`。

**running_time** `number`  |  累计运行时长

Dream 排除空闲间隔后的累计运行时长，单位为秒。暂未获得时为 `null`。

**usage** `object`  |  用量统计

任务的 Token 用量。值为 `null` 时表示用量未知，不能解释为零消耗。

**cache_creation_input_tokens** `integer`  |  缓存创建 Token 数

`usage.cache_creation_input_tokens`

写入缓存的输入 Token 数。

**cache_read_input_tokens** `integer`  |  缓存读取 Token 数

`usage.cache_read_input_tokens`

从缓存读取的输入 Token 数。

**input_tokens** `integer`  |  输入 Token 数

`usage.input_tokens`

本次 Dream 执行消耗的输入 token 数。

**output_tokens** `integer`  |  输出 Token 数

`usage.output_tokens`

本次 Dream 执行生成的输出 token 数。

---

<a id="doc-2555979"></a>

## Skills / 创建技能

> 来源：[https://docs.volcengine.com/docs/82379/2555979?lang=zh](https://docs.volcengine.com/docs/82379/2555979?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/skills`

上传技能文件并创建自定义技能。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Body 参数

**display_title** `string`  |  展示名称

用于设置技能的展示名称。省略时，服务端使用 `SKILL.md` 中的 `name`。

**files** `file[]`  |  技能文件

使用 `files` 字段名上传技能文件。`files[]` 是兼容字段名，两者表示同一组技能文件。

`files` 与 `files[]` 至少传入一项。任选一种字段名即可；同时传入时，服务端会合并处理文件。

该字段支持以下上传方式：

* 单个 ZIP 文件。

* 单个 `SKILL.md` 文件。

* 重复传入该字段，上传保留相对路径的多个文件。

上传内容必须满足以下限制：

* 每次请求最多上传 500 个文件，所有上传文件的原始大小合计不超过 30 MiB。

* 上传 ZIP 文件时，解压后单个文件不超过 30 MiB，所有文件总大小不超过 120 MiB。

* ZIP 文件或多文件目录只能包含一个顶层目录，且该目录下必须直接包含且只能包含一个 `SKILL.md`。

* `SKILL.md` 的 YAML frontmatter 必须包含非空的 `name` 和 `description`。

* `name` 去除首尾空白后长度为 1～64 个字符，只能包含小写英文字母、数字和连字符（`-`），不能以连字符开头或结尾，也不能包含连续连字符。

**files[]**  `file[]`  |  技能文件

`files` 的兼容字段名。上传方式和校验规则与 `files` 相同。

重复传入 `files[]` 时，每个文件的 `filename` 需要保留相对于技能目录的路径。同时传入两个字段时，服务端会合并处理文件。

**protection_enabled** `boolean` `默认值 false`  |  内容保护开关

用于控制是否为技能启用内容保护。

* `true`：方舟平台在运行技能时注入保护指令，降低技能内容被直接输出的风险。

* `false`：方舟平台不启用该保护。

## 响应参数

**created_at** `integer`  |  创建时间

技能创建时间，为 Unix 时间戳，单位为秒。

**display_title** `string`  |  展示名称

技能的展示名称。未配置时，服务端返回 `SKILL.md` 中的 `name`。

**id** `string`  |  技能 ID

用于唯一标识新建的技能，值以 `skill-` 开头。后续查询、更新、删除技能和管理技能的不同版本时需要使用该 ID。

**latest_version** `string`  |  最新版本

表示新建技能的版本号，固定为 `1`。

**object** `string`  |  资源类型

用于标识响应对象的资源类型，固定为 `skill`。

**protection_enabled** `boolean`  |  内容保护开关

表示技能是否已启用内容保护。`true` 表示已启用：运行技能时，方舟平台会注入保护指令，降低技能内容被直接输出的风险。`false` 表示未启用。

**source** `string`  |  技能来源

表示技能来源，固定为 `custom`。该值表示当前账号上传的自定义技能。

**updated_at** `integer`  |  技能更新时间

技能最后更新时间，为 Unix 时间戳，单位为秒。创建技能时，该值与 `created_at` 相同。

**description** `string`  |  技能描述

表示方舟平台从 `SKILL.md` 中解析出的技能描述。

**name** `string`  |  技能名称

表示 `SKILL.md` 中定义的技能名称。

---

<a id="doc-2702207"></a>

## Skills / 查询技能列表

> 来源：[https://docs.volcengine.com/docs/82379/2702207?lang=zh](https://docs.volcengine.com/docs/82379/2702207?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/skills`

查询方舟平台预置技能或自定义技能列表。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**limit** `integer` `默认值 20`  |  每页数量

用于设置单页最多返回的记录数。

**取值范围**：`[1, 100]`

**name** `string`  |  技能名称

用于按 `SKILL.md` 中的技能名称筛选技能。

**page** `string`  |  下一页标识

首次请求时省略该参数。后续请求将上一次响应返回的 `next_page` 原样传入该参数。

该值由服务端生成，不是页码。不要解析、生成或修改该值。

**source** `string`  |  技能来源

用于按技能来源筛选技能：

* `custom`：返回当前账号的自定义技能。

* `ark`：返回方舟平台预置技能。

省略时，服务端返回这两类技能。该接口不支持查询 Skill Hub 技能，传入 `skill_hub` 时返回参数错误。

## 响应参数

**data** `object[]`  |  技能列表

包含当前页返回的技能列表。

**created_at** `integer`  |  创建时间

`data.created_at`

技能创建时间，为 Unix 时间戳，单位为秒。

**display_title** `string`  |  展示名称

`data.display_title`

技能的展示名称。未配置时，服务端返回 `SKILL.md` 中的 `name`。

**id** `string`  |  技能 ID

`data.id`

用于唯一标识技能。服务端返回的自定义技能和方舟平台预置技能 ID 均以 `skill-` 开头。

**latest_version** `string`  |  最新版本

`data.latest_version`

表示技能的最新版本号。

**object** `string`  |  资源类型

`data.object`

用于标识响应对象的资源类型，固定为 `skill`。

**protection_enabled** `boolean`  |  内容保护开关

`data.protection_enabled`

表示技能是否已启用内容保护。`true` 表示已启用：运行技能时，方舟平台会注入保护指令，降低技能内容被直接输出的风险。`false` 表示未启用。

**source** `string`  |  技能来源

`data.source`

该字段表示技能来源：

* `custom` 表示当前账号上传或导入的自定义技能。

* `ark` 表示方舟平台预置技能。

**updated_at** `integer`  |  技能更新时间

`data.updated_at`

技能最后更新时间，为 Unix 时间戳，单位为秒。

**description** `string`  |  技能描述

`data.description`

表示方舟平台从 `SKILL.md` 中解析出的技能描述。

**name** `string`  |  技能名称

`data.name`

表示 `SKILL.md` 中定义的技能名称。

**has_more** `boolean`  |  是否有下一页

表示是否还有下一页数据：

* `true`：仍有数据，可以继续分页查询。

* `false`：已返回最后一页。

**next_page** `string`  |  下一页标识

服务端生成的下一页标识。`has_more` 为 `true` 时，将该值原样传入下一次请求的 `page`；没有下一页时，不返回该字段。

---

<a id="doc-2555980"></a>

## Skills / 查询技能详情

> 来源：[https://docs.volcengine.com/docs/82379/2555980?lang=zh](https://docs.volcengine.com/docs/82379/2555980?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/skills/{skill_id}`

查询指定技能的详细信息。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**skill_id** `string` `必选`  |  技能 ID

用于指定要查询的技能。

## 响应参数

**created_at** `integer`  |  创建时间

技能创建时间，为 Unix 时间戳，单位为秒。

**display_title** `string`  |  展示名称

技能的展示名称。未配置时，服务端返回 `SKILL.md` 中的 `name`。

**id** `string`  |  技能 ID

用于唯一标识技能。更新、删除技能或管理技能版本时需要使用该 ID。

* 自定义技能和方舟平台预置技能的 ID 以 `skill-` 开头。

* Skill Hub 技能的 ID 以 `s-` 开头。

**latest_version** `string`  |  最新版本

表示技能的最新版本号。

**object** `string`  |  资源类型

用于标识响应对象的资源类型，固定为 `skill`。

**protection_enabled** `boolean`  |  内容保护开关

表示技能是否已启用内容保护。`true` 表示已启用：运行技能时，方舟平台会注入保护指令，降低技能内容被直接输出的风险。`false` 表示未启用。

**source** `string`  |  技能来源

该字段表示技能来源：

* `custom` 表示上传或导入的自定义技能。

* `skill_hub` 表示来自 Skill Hub 的公共技能。

* `ark` 表示方舟平台预置技能。

**updated_at** `integer`  |  技能更新时间

技能最后更新时间，为 Unix 时间戳，单位为秒。

**description** `string`  |  技能描述

表示方舟平台从 `SKILL.md` 中解析出的技能描述。

**name** `string`  |  技能名称

表示 `SKILL.md` 中定义的技能名称。

---

<a id="doc-2702208"></a>

## Skills / 设置技能内容保护

> 来源：[https://docs.volcengine.com/docs/82379/2702208?lang=zh](https://docs.volcengine.com/docs/82379/2702208?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/skills/{skill_id}`

设置是否对自定义技能开启内容保护。启用内容保护后，运行技能时，方舟平台会注入保护指令，降低技能内容被直接输出的风险。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**skill_id** `string` `必选`  |  技能 ID

用于指定要更新的技能。

### Body 参数

**protection_enabled** `boolean`  |  内容保护开关

用于更新技能的内容保护设置。

* **省略或传 ** **`null`**：不改变内容保护开关，`updated_at` 不变。

* **传入当前值**：不改变内容保护开关，`updated_at` 不变。

* **传入不同的 ** **`true`** ** 或 ** **`false`**：更新内容保护设置和 `updated_at`。

## 响应参数

**created_at** `integer`  |  创建时间

技能创建时间，为 Unix 时间戳，单位为秒。

**display_title** `string`  |  展示名称

技能的展示名称。未配置时，服务端返回 `SKILL.md` 中的 `name`。

**id** `string`  |  技能 ID

用于唯一标识已更新的技能，值以 `skill-` 开头。

**latest_version** `string`  |  最新版本

表示技能的最新版本号。

**object** `string`  |  资源类型

用于标识响应对象的资源类型，固定为 `skill`。

**protection_enabled** `boolean`  |  内容保护开关

表示技能是否已启用内容保护。`true` 表示已启用：运行技能时，方舟平台会注入保护指令，降低技能内容被直接输出的风险。`false` 表示未启用。

**source** `string`  |  技能来源

表示技能来源，固定为 `custom`。该值表示上传或导入的自定义技能。

**updated_at** `integer`  |  技能更新时间

技能最后更新时间，为 Unix 时间戳，单位为秒。

**description** `string`  |  技能描述

表示方舟平台从 `SKILL.md` 中解析出的技能描述。

**name** `string`  |  技能名称

表示 `SKILL.md` 中定义的技能名称。

---

<a id="doc-2702209"></a>

## Skills / 删除技能

> 来源：[https://docs.volcengine.com/docs/82379/2702209?lang=zh](https://docs.volcengine.com/docs/82379/2702209?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/skills/{skill_id}`

删除指定的自定义技能。技能与技能版本是独立资源，删除最后一个版本不会删除技能。

删除技能前，按以下顺序处理：

1. 更新引用该技能的 Agent，移除对应技能配置。删除技能不会自动移除引用；未移除时，相关 Agent 后续创建的 Session 可能运行失败。

2. 删除该技能的全部版本。存在多个版本时，先删除非最新版本，再删除最后剩余的最新版本。

3. 调用本接口删除技能。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**skill_id** `string` `必选`  |  技能 ID

用于指定要删除的技能。

## 响应参数

**id** `string`  |  技能 ID

用于标识已删除的技能。

**type** `string`  |  删除结果类型

用于标识删除成功响应的资源类型，固定为 `skill_deleted`。

---

<a id="doc-2702210"></a>

## Skills / 创建新版本的技能

> 来源：[https://docs.volcengine.com/docs/82379/2702210?lang=zh](https://docs.volcengine.com/docs/82379/2702210?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/skills/{skill_id}/versions`

为已有自定义技能上传文件并创建新版本。创建成功后，该技能的 `latest_version`、`name` 和 `description` 更新为新版本内容。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**skill_id** `string` `必选`  |  技能 ID

用于指定需要创建新版本的技能。

### Body 参数

**display_title** `string`  |  展示名称

用于设置新版本的展示名称。省略时，服务端使用 `SKILL.md` 中的 `name`。

**files** `file[]`  |  技能文件

使用 `files` 字段名上传技能文件。`files[]` 是兼容字段名，两者表示同一组技能文件。

`files` 与 `files[]` 至少传入一项。任选一种字段名即可；同时传入时，服务端会合并处理文件。

该字段支持以下上传方式：

* 单个 ZIP 文件。

* 单个 `SKILL.md` 文件。

* 重复传入该字段，上传保留相对路径的多个文件。

上传内容必须满足以下限制：

* 每次请求最多上传 500 个文件，所有上传文件的原始大小合计不超过 30 MiB。

* 上传 ZIP 文件时，解压后单个文件不超过 30 MiB，所有文件总大小不超过 120 MiB。

* ZIP 文件或多文件目录只能包含一个顶层目录，且该目录下必须直接包含且只能包含一个 `SKILL.md`。

* `SKILL.md` 的 YAML frontmatter 必须包含非空的 `name` 和 `description`。

* `name` 去除首尾空白后长度为 1～64 个字符，只能包含小写英文字母、数字和连字符（`-`），不能以连字符开头或结尾，也不能包含连续连字符。

**files[]**  `file[]`  |  技能文件

`files` 的兼容字段名。上传方式和校验规则与 `files` 相同。

重复传入 `files[]` 时，每个文件的 `filename` 需要保留相对于技能目录的路径。同时传入两个字段时，服务端会合并处理文件。

## 响应参数

**created_at** `string`  |  创建时间

该版本的创建时间，采用 RFC 3339 格式。

**display_title** `string`  |  展示名称

表示该版本的展示名称。

**id** `string`  |  版本 ID

用于唯一标识本次创建的版本，值以 `skillver-` 开头。

**skill_id** `string`  |  技能 ID

表示该版本所属技能的 ID。

**type** `string`  |  资源类型

用于标识响应对象的资源类型，固定为 `skill_version`。

**version** `string`  |  版本号

表示新建版本的版本号。服务端在当前最大版本号的基础上加 `1`，并以字符串形式返回新版本号。

**description** `string`  |  技能描述

表示方舟平台从该版本的 `SKILL.md` 中解析出的技能描述。

---

<a id="doc-2702211"></a>

## Skills / 查询技能的版本列表

> 来源：[https://docs.volcengine.com/docs/82379/2702211?lang=zh](https://docs.volcengine.com/docs/82379/2702211?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/skills/{skill_id}/versions`

查询指定技能的版本。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**skill_id** `string` `必选`  |  技能 ID

用于指定要查询版本的技能。

### Query 参数

> 在 URL Query String 中传入。

**limit** `integer` `默认值 20`  |  每页数量

用于设置单页最多返回的记录数。

**取值范围**：`[1, 100]`

**page** `string`  |  下一页标识

首次请求时省略该参数。后续请求将上一次响应返回的 `next_page` 原样传入该参数。

该值由服务端生成，不是页码。不要解析、生成或修改该值。

## 响应参数

**data** `object[]`  |  技能的版本列表

包含当前页返回的不同版本的技能。

**created_at** `string`  |  创建时间

`data.created_at`

该版本的创建时间，采用 RFC 3339 格式。

**display_title** `string`  |  展示名称

`data.display_title`

表示该版本的展示名称。

**id** `string`  |  版本 ID

`data.id`

用于唯一标识该版本，值以 `skillver-` 开头。

**skill_id** `string`  |  技能 ID

`data.skill_id`

表示该版本所属技能的 ID。

**type** `string`  |  资源类型

`data.type`

用于标识响应对象的资源类型，固定为 `skill_version`。

**version** `string`  |  版本号

`data.version`

表示技能的版本号。

**description** `string`  |  技能描述

`data.description`

表示方舟平台从该版本的 `SKILL.md` 中解析出的技能描述。

**has_more** `boolean`  |  是否有下一页

表示是否还有下一页数据：

* `true`：仍有数据，可以继续分页查询。

* `false`：已返回最后一页。

**next_page** `string`  |  下一页标识

服务端生成的下一页标识。`has_more` 为 `true` 时，将该值原样传入下一次请求的 `page`；没有下一页时，不返回该字段。

---

<a id="doc-2702212"></a>

## Skills / 查询指定版本的技能

> 来源：[https://docs.volcengine.com/docs/82379/2702212?lang=zh](https://docs.volcengine.com/docs/82379/2702212?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/skills/{skill_id}/versions/{version}`

查询指定技能在某一版本下的详细信息，不返回技能文件内容。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**skill_id** `string` `必选`  |  技能 ID

用于指定要查询版本的技能。

**version** `string` `必选`  |  版本号

用于指定要查询的版本号。

## 响应参数

**created_at** `string`  |  创建时间

该版本的创建时间，采用 RFC 3339 格式。

**display_title** `string`  |  展示名称

表示该版本的展示名称。

**id** `string`  |  版本 ID

用于唯一标识该版本，值以 `skillver-` 开头。

**skill_id** `string`  |  技能 ID

表示该版本所属技能的 ID。

**type** `string`  |  资源类型

用于标识响应对象的资源类型，固定为 `skill_version`。

**version** `string`  |  版本号

表示技能的版本号。

**description** `string`  |  技能描述

表示方舟平台从该版本的 `SKILL.md` 中解析出的技能描述。

---

<a id="doc-2702213"></a>

## Skills / 删除指定版本的技能

> 来源：[https://docs.volcengine.com/docs/82379/2702213?lang=zh](https://docs.volcengine.com/docs/82379/2702213?lang=zh)

`DELETE https://ark.cn-beijing.volces.com/api/v3/skills/{skill_id}/versions/{version}`

删除当前账号中自定义技能的指定版本，不删除技能本身。

如果技能有多个版本，必须先删除所有非最新版本，之后才能删除最后剩余的最新版本。仍有其他版本时删除最新版本会返回 HTTP 400 `InvalidAction`。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**skill_id** `string` `必选`  |  技能 ID

用于指定要删除版本的技能。

**version** `string` `必选`  |  版本号

用于指定要删除的版本。

## 响应参数

**id** `string`  |  版本 ID

已删除版本的 ID，用于标识该版本。

**type** `string`  |  删除结果类型

用于标识删除成功响应的资源类型，固定为 `skill_version_deleted`。

---

<a id="doc-2702214"></a>

## Skills / 下载指定版本的技能

> 来源：[https://docs.volcengine.com/docs/82379/2702214?lang=zh](https://docs.volcengine.com/docs/82379/2702214?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/skills/{skill_id}/versions/{version}/content`

获取指定版本的技能 ZIP 包下载地址。服务端返回 HTTP 302 响应，并在 `Location` 响应头中提供有效期为 1 小时的下载地址。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**skill_id** `string` `必选`  |  技能 ID

用于指定要下载版本内容的技能。

**version** `string` `必选`  |  版本号

用于指定要下载的版本号。

## 响应参数

**Location** `string`  |  下载地址

表示指定版本的技能 ZIP 包下载地址，有效期为 1 小时。

---

<a id="doc-2702215"></a>

## Skills / 扫描 GitHub 技能

> 来源：[https://docs.volcengine.com/docs/82379/2702215?lang=zh](https://docs.volcengine.com/docs/82379/2702215?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/skills/github/scan`

扫描 GitHub 仓库中的 `SKILL.md`，返回技能候选项及校验结果。响应中 `valid` 为 `true` 的候选技能可通过导入 GitHub 技能接口导入。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Body 参数

**input** `string` `必选`  |  仓库地址

用于指定待扫描的 GitHub 仓库。支持传入完整的仓库 URL 或 `owner/repo` 格式的仓库标识。

## 响应参数

**candidates** `object[]`  |  技能候选项

包含本次扫描发现的技能候选项。

**name** `string`  |  技能名称

`candidates.name`

表示方舟平台从候选目录的 `SKILL.md` 中解析出的技能名称。

**path** `string`  |  技能路径

`candidates.path`

表示 `SKILL.md` 所在目录相对于仓库根目录的路径。仓库根目录本身是技能目录时，该值为空字符串。

**valid** `boolean`  |  校验结果

`candidates.valid`

表示候选技能是否通过 `SKILL.md` 格式校验。`true` 表示校验通过，可以导入。`false` 表示校验失败，具体原因由 `error` 字段返回。

**error** `string`  |  校验错误

`candidates.error`

候选技能未通过校验时，返回具体的错误原因。

**existing_skill_id** `string`  |  已有技能 ID

`candidates.existing_skill_id`

当前账号已从相同仓库路径导入技能时，返回对应技能的 ID。

**has_update** `boolean`  |  是否有更新

`candidates.has_update`

表示已导入技能是否存在更新。最新版本对应的提交与本次扫描的提交不同时，服务端返回 `true`。两次提交相同时，不返回该字段。

**repo** `object`  |  仓库信息

包含本次扫描对应的仓库和提交信息。

**commit_sha** `string`  |  提交 SHA

`repo.commit_sha`

表示本次扫描对应的 Git 提交 SHA。调用导入接口时，必须原样传入该值。

**html_url** `string`  |  仓库地址

`repo.html_url`

提供 GitHub 仓库的网页地址。

**name** `string`  |  仓库名称

`repo.name`

表示 GitHub 仓库名称。

**owner** `string`  |  仓库所有者

`repo.owner`

表示 GitHub 仓库所有者。

---

<a id="doc-2702216"></a>

## Skills / 导入 GitHub 技能

> 来源：[https://docs.volcengine.com/docs/82379/2702216?lang=zh](https://docs.volcengine.com/docs/82379/2702216?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/skills/github/import`

导入 GitHub 技能前，先调用扫描 GitHub 技能接口，获取可导入的技能及本次扫描对应的仓库信息。

服务端将所选技能与当前已有技能对比后，分别处理：

* 所选技能尚未导入时，服务端创建技能。

* 所选技能已导入，但本次扫描的提交与最新版本对应的提交不同时，服务端创建新版本。

* 所选技能已导入，且两次提交相同时，服务端跳过该项。

请求成功不表示每项都导入成功。调用后，检查 `items[].status` 获取每项导入结果。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Body 参数

**repo** `object` `必选`  |  仓库信息

传入扫描接口返回的仓库信息。`commit_sha` 必须使用扫描接口返回的原始值。

**commit_sha** `string` `必选`  |  提交 SHA

`repo.commit_sha`

表示扫描接口返回的 Git 提交 SHA。导入请求必须原样传入该值。

**html_url** `string` `必选`  |  仓库地址

`repo.html_url`

提供 GitHub 仓库的网页地址。

**name** `string` `必选`  |  仓库名称

`repo.name`

表示 GitHub 仓库名称。

**owner** `string` `必选`  |  仓库所有者

`repo.owner`

表示 GitHub 仓库所有者。

**selected** `object[]` `必选`  |  待导入技能

用于指定要导入的技能路径，至少传入一项。

**path** `string` `必选`  |  技能路径

`selected.path`

用于指定要导入的技能。传入扫描接口返回的 `candidates[].path`，即 `SKILL.md` 所在目录相对于仓库根目录的路径。导入仓库根目录中的技能时，传入空字符串。

**protection_enabled** `boolean` `默认值 false`  |  内容保护开关

`selected.protection_enabled`

控制服务端在新建技能时是否启用内容保护。

* `true`：运行技能时，方舟平台会注入保护指令，降低技能内容被直接输出的风险。

* `false`：方舟平台不启用内容保护。

该字段仅在所选路径尚未导入、服务端创建新技能时生效。所选路径已导入时，不修改已有技能的内容保护设置。

## 响应参数

**items** `object[]`  |  导入结果

返回每个所选技能的导入结果。请求成功不表示每项都导入成功。调用后，检查每个 `items[].status`。

**path** `string`  |  技能路径

`items.path`

表示本条导入结果对应的 `selected[].path`。

**status** `string`  |  导入状态

`items.status`

该字段表示导入状态：

* `ok` 表示服务端已创建新技能。

* `updated` 表示服务端已为已有技能创建新版本。

* `skipped_duplicate` 表示已有技能的当前版本与扫描提交相同，服务端未重复导入。

* `failed` 表示该技能导入失败。

**error_code** `string`  |  错误码

`items.error_code`

导入失败时返回的错误码。

**error_message** `string`  |  错误信息

`items.error_message`

导入失败时返回的错误信息。

**skill_id** `string`  |  技能 ID

`items.skill_id`

服务端创建技能、更新技能或跳过重复项时，返回对应技能的 ID。

---

<a id="doc-2781354"></a>

## Deployments / 创建 Deployment

> 来源：[https://docs.volcengine.com/docs/82379/2781354?lang=zh](https://docs.volcengine.com/docs/82379/2781354?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/deployments`

创建一份可重复运行的 Agent 运行配置（Deployment），用于定时任务或手动触发。

创建时只保存配置，不会立即执行。设置定时计划后，平台在每个计划时间点创建独立 Session 执行任务；不设置计划时，只能通过立即运行接口手动触发。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Body 参数

**name** `string` `必选`  |  名称

Deployment 名称，用于识别这份重复运行配置。

**description** `string`  |  描述

Deployment 的用途说明。

**agent** `string / object` `必选`  |  Agent 引用

指定每次运行使用的 Agent。可直接传入 Agent ID；需要固定 Agent 版本时，传入 Agent 引用对象并设置 `id` 和 `version`。

Agent ID `string`

直接传入 Agent ID，Deployment 会固定请求受理时的当前有效版本。

Agent 引用 `object`

Agent 引用对象。通过 `id` 指定 Agent，通过 `version` 固定每次运行使用的 Agent 版本；省略 `version` 时固定当前有效版本。

**id** `string` `必选`  |  Agent ID

`agent.id`

要用于创建或更新 Deployment 的 Agent ID。

**type** `string` `必选`  |  引用类型

`agent.type`

引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`agent.version`

每次运行使用的 Agent 版本号；省略时固定当前有效版本。

**environment_id** `string` `必选`  |  Environment ID

指定每次运行使用的 Environment ID。

**initial_events** `object[]` `必选`  |  初始事件

每次运行创建新 Session 后发送的启动事件模板。支持 `user.message` 事件，字段结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

用户消息 `object`

用户消息事件。每次运行创建 Session 后，平台会把该消息作为启动任务的第一条用户输入发送给 Agent。

**content** `object[]` `必选`  |  消息内容

`initial_events.content`

消息内容块列表。支持文本、图片、文档和视频，字段结构与发送会话事件接口中的 `user.message` 一致；详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

**type** `string` `必选`  |  内容类型

`initial_events.content.type`

内容块类型。完整结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。可选值：`text`、`image`、`document`、`video`。

**type** `string` `必选`  |  事件类型

`initial_events.type`

事件类型，固定为 `user.message`。

**schedule** `object`  |  定时计划

定时触发计划。省略时，Deployment 仅支持手动运行。

**expression** `string` `必选`  |  Cron 表达式

`schedule.expression`

五段式 cron 表达式，格式为 `分钟 小时 日期 月份 星期`。例如 `0 9 * * 1-5` 表示在配置时区的工作日 09:00 触发；不支持秒、年份和 `@daily` 等快捷写法。星期字段支持数字 `0-7`（`0` 和 `7` 均表示周日）及英文简写 `SUN`~`SAT`。

**timezone** `string` `必选`  |  时区

`schedule.timezone`

cron 表达式使用的 IANA 时区，例如 `Asia/Shanghai`、`UTC` 或 `America/New_York`。平台按该时区计算计划触发时间。

**type** `string` `必选`  |  计划类型

`schedule.type`

计划类型，固定为 `cron`。

**resources** `object[]`  |  挂载资源

每次运行创建 Session 时挂载的文件、Memory Store 或 TOS 目录。Memory Store 最多填写 10 个。

> **说明**

> 当 Environment 的 `config.type` 为 `self_hosted` 时，不能配置 `resources`。

> 创建 Deployment 时，平台只校验 `file_id` 和 `mount_path` 的格式；文件是否存在、当前账号是否可访问，会在每次 Run 启动时校验。

> 省略该字段即表示不挂载资源；显式传 `null` 会被拒绝。

**type** `string` `必选`  |  资源类型

`resources.type`

资源类型。`file` 表示通过 Files API 上传并挂载到 Session 的文件；`memory_store` 表示挂载到 Session 的记忆库；`tos` 表示挂载到 Session 的 TOS 对象目录。

**access** `string`  |  访问权限

`resources.access`

每次运行创建的 Session 对该资源的访问权限。`read_only` 表示智能体只能读取资源；`read_write` 表示智能体可以读取和修改支持写入的资源。

**file_id** `string`  |  文件 ID

`resources.file_id`

当 *type* 为 `file` 时，表示要挂载到 Session 的文件 ID，通过 Files API 上传文件后获得。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

当 *type* 为 `memory_store` 时，表示要挂载到 Session 的记忆库 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

该资源在每次运行创建的 Session 运行环境中的挂载路径。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

当 *type* 为 `tos` 时，表示待挂载目录所在的 TOS 存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

当 *type* 为 `tos` 时，表示 TOS 中待挂载目录的对象前缀。前缀必须以 `/` 结尾。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

当 *type* 为 `tos` 时，表示源存储桶所在地域的 Region ID。

**vault_ids** `string[]`  |  保管库 ID

每次运行创建 Session 时绑定的 Vault ID 列表。省略时表示不绑定 Vault；显式传 `null` 会被拒绝。

**tags** `object[]`  |  标签

Deployment 标签列表，最多填写 50 项。同一请求中的标签键不能重复。

**key** `string` `必选`  |  标签键

`tags.key`

标签键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

标签值，用于记录该分类维度的具体内容。

## 响应参数

**agent** `object`  |  Agent 引用

Deployment 固定使用的 Agent 和版本。

**id** `string`  |  Agent ID

`agent.id`

Deployment 使用的 Agent ID。

**type** `string`  |  对象类型

`agent.type`

Agent 引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`agent.version`

Deployment 固定使用的 Agent 版本号。

**created_at** `string`  |  创建时间

Deployment 创建时间，采用 RFC 3339 格式。

**environment_id** `string`  |  Environment ID

每次运行使用的 Environment ID。

**id** `string`  |  Deployment ID

Deployment 的唯一标识符，以 `depl-` 开头，形如 `depl-<14位时间戳>-<10位随机字符>`。

**initial_events** `object[]`  |  初始事件

每次运行创建新 Session 后发送的启动事件模板。

用户消息 `object`

用户消息事件。每次运行创建 Session 后，平台会把该消息作为启动任务的第一条用户输入发送给 Agent。

**content** `object[]`  |  消息内容

`initial_events.content`

消息内容块列表。支持文本、图片、文档和视频，字段结构与发送会话事件接口中的 `user.message` 一致；详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

**type** `string`  |  内容类型

`initial_events.content.type`

内容块类型。完整结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。可选值：`text`、`image`、`document`、`video`。

**type** `string`  |  事件类型

`initial_events.type`

事件类型，固定为 `user.message`。

**name** `string`  |  名称

Deployment 名称。

**resources** `object[]`  |  挂载资源

每次运行创建 Session 时使用的资源配置。

**type** `string`  |  资源类型

`resources.type`

资源类型。`file` 表示通过 Files API 上传并挂载到 Session 的文件；`memory_store` 表示挂载到 Session 的记忆库；`tos` 表示挂载到 Session 的 TOS 对象目录。

**access** `string`  |  访问权限

`resources.access`

每次运行创建的 Session 对该资源的访问权限。`read_only` 表示智能体只能读取资源；`read_write` 表示智能体可以读取和修改支持写入的资源。

**file_id** `string`  |  文件 ID

`resources.file_id`

当 *type* 为 `file` 时，表示要挂载到 Session 的文件 ID，通过 Files API 上传文件后获得。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

当 *type* 为 `memory_store` 时，表示要挂载到 Session 的记忆库 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

该资源在每次运行创建的 Session 运行环境中的挂载路径。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

当 *type* 为 `tos` 时，表示待挂载目录所在的 TOS 存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

当 *type* 为 `tos` 时，表示 TOS 中待挂载目录的对象前缀。前缀必须以 `/` 结尾。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

当 *type* 为 `tos` 时，表示源存储桶所在地域的 Region ID。

**status** `string`  |  运行状态

Deployment 的调度状态。`paused` 不接受定时触发，但仍允许手动运行；`archived_at` 有值时已归档，无论该字段取值如何都不再接受任何触发。取值：`active` / `paused`。

**tags** `object[]`  |  标签

Deployment 标签列表。

**key** `string`  |  标签键

`tags.key`

标签键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

标签值，用于记录该分类维度的具体内容。

**type** `string`  |  对象类型

对象类型，固定为 `deployment`。

**updated_at** `string`  |  更新时间

Deployment 最近更新时间，采用 RFC 3339 格式。

**vault_ids** `string[]`  |  保管库 ID

每次运行创建 Session 时绑定的 Vault ID 列表。

**archived_at** `string`  |  归档时间

Deployment 归档时间，采用 RFC 3339 格式。未归档时不返回该字段。

**description** `string`  |  描述

Deployment 描述。未设置时不返回该字段。

**paused_reason** `object`  |  暂停原因

Deployment 暂停的原因。*status* 为 `active` 时不返回该字段。

**type** `string`  |  暂停类型

`paused_reason.type`

暂停原因类型。`manual` 表示调用暂停接口；`error` 表示 Run 遇到不可恢复错误后自动暂停。

**error** `object`  |  暂停错误

`paused_reason.error`

自动暂停时的错误信息。*type* 为 `manual` 时不返回该字段。

**message** `string`  |  错误信息

`paused_reason.error.message`

用于定位失败原因的可读信息。

**type** `string`  |  错误类型

`paused_reason.error.type`

错误分类。

**schedule** `object`  |  定时计划

定时触发计划。仅支持手动运行时不返回该字段。

**expression** `string`  |  Cron 表达式

`schedule.expression`

五段式 cron 表达式，格式为 `分钟 小时 日期 月份 星期`。例如 `0 9 * * 1-5` 表示在配置时区的工作日 09:00 触发；不支持秒、年份和 `@daily` 等快捷写法。星期字段支持数字 `0-7`（`0` 和 `7` 均表示周日）及英文简写 `SUN`~`SAT`。

**timezone** `string`  |  时区

`schedule.timezone`

cron 表达式使用的 IANA 时区，例如 `Asia/Shanghai`、`UTC` 或 `America/New_York`。平台按该时区计算计划触发时间。

**type** `string`  |  计划类型

`schedule.type`

计划类型，固定为 `cron`。

**upcoming_runs_at** `string[]`  |  后续计划时间

`schedule.upcoming_runs_at`

接下来最多 5 个理论计划时间，采用 RFC 3339 格式，不包含调度抖动。Deployment 暂停时仍返回按当前计划计算的时间；归档后返回空数组。

**last_run_at** `string`  |  最近定时运行时间

`schedule.last_run_at`

最近一次定时 Run 的理论计划时间，采用 RFC 3339 格式。尚未定时触发时不返回该字段；手动 Run 不更新该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"},{\"label\":\"AGENT_ID\",\"value\":\"AGENT_ID\"},{\"label\":\"ENVIRONMENT_ID\",\"value\":\"ENVIRONMENT_ID\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"创建 Deployment\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\",\"AGENT_ID\",\"ENVIRONMENT_ID\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/deployments\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d @- <<EOF\\n{\\n    \\\"name\\\": \\\"工作日业务日报\\\",\\n    \\\"agent\\\": \\\"$AGENT_ID\\\",\\n    \\\"environment_id\\\": \\\"$ENVIRONMENT_ID\\\",\\n    \\\"initial_events\\\": [\\n      {\\n        \\\"type\\\": \\\"user.message\\\",\\n        \\\"content\\\": [\\n          {\\n            \\\"type\\\": \\\"text\\\",\\n            \\\"text\\\": \\\"分析昨日业务数据，生成日报并列出异常指标。\\\"\\n          }\\n        ]\\n      }\\n    ],\\n    \\\"schedule\\\": {\\n      \\\"type\\\": \\\"cron\\\",\\n      \\\"expression\\\": \\\"0 9 * * 1-5\\\",\\n      \\\"timezone\\\": \\\"Asia/Shanghai\\\"\\n    }\\n}\\nEOF\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"type\\\": \\\"deployment\\\",\\n  \\\"id\\\": \\\"depl-20261020090000-a1b2c\\\",\\n  \\\"name\\\": \\\"工作日业务日报\\\",\\n  \\\"description\\\": \\\"汇总昨日业务数据并生成日报\\\",\\n  \\\"agent\\\": {\\n    \\\"type\\\": \\\"agent\\\",\\n    \\\"id\\\": \\\"agent-20261018090000-a1b2c\\\",\\n    \\\"version\\\": 3\\n  },\\n  \\\"environment_id\\\": \\\"env-20261018090500-d3e4f\\\",\\n  \\\"initial_events\\\": [\\n    {\\n      \\\"type\\\": \\\"user.message\\\",\\n      \\\"content\\\": [\\n        {\\n          \\\"type\\\": \\\"text\\\",\\n          \\\"text\\\": \\\"分析昨日业务数据，生成日报并列出异常指标。\\\"\\n        }\\n      ]\\n    }\\n  ],\\n  \\\"schedule\\\": {\\n    \\\"type\\\": \\\"cron\\\",\\n    \\\"expression\\\": \\\"0 9 * * 1-5\\\",\\n    \\\"timezone\\\": \\\"Asia/Shanghai\\\",\\n    \\\"upcoming_runs_at\\\": [\\n      \\\"2026-10-21T01:00:00Z\\\",\\n      \\\"2026-10-22T01:00:00Z\\\"\\n    ]\\n  },\\n  \\\"status\\\": \\\"active\\\",\\n  \\\"resources\\\": [],\\n  \\\"vault_ids\\\": [],\\n  \\\"tags\\\": [\\n    {\\n      \\\"key\\\": \\\"business\\\",\\n      \\\"value\\\": \\\"daily-report\\\"\\n    }\\n  ],\\n  \\\"created_at\\\": \\\"2026-10-20T01:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-20T01:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"XPcUXfyW\"}],\"key\":\"TIQ8TuNA\"}]}"} />);
```

---

<a id="doc-2781357"></a>

## Deployments / 更新 Deployment

> 来源：[https://docs.volcengine.com/docs/82379/2781357?lang=zh](https://docs.volcengine.com/docs/82379/2781357?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/deployments/{deployment_id}`

调整 Deployment 的运行配置，例如更换 Agent、修改定时计划、增减挂载资源或标签。

更新后，接下来创建的 Run 使用新配置；已经受理的 Run 和已创建的 Session 继续使用更新前的配置，不受本次更新影响。请求中省略的字段保持原值；数组字段（如挂载资源、标签、Vault ID）整体替换为请求中的新列表。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**deployment_id** `string` `必选`  |  Deployment ID

要更新的 Deployment ID。

### Body 参数

**name** `string`  |  名称

替换 Deployment 名称，用于识别这份重复运行配置。不能传空字符串。

**description** `string`  |  描述

替换 Deployment 描述。传 `null` 或空字符串时清空描述。

**agent** `string / object`  |  Agent 引用

替换后续 Run 使用的 Agent。可直接传入 Agent ID；需要固定 Agent 版本时，传入 Agent 引用对象并设置 `id` 和 `version`。已受理的 Run 继续使用原快照。

Agent ID `string`

直接传入 Agent ID，Deployment 会固定请求受理时的当前有效版本。

Agent 引用 `object`

Agent 引用对象。通过 `id` 指定 Agent，通过 `version` 固定每次运行使用的 Agent 版本；省略 `version` 时固定当前有效版本。

**id** `string` `必选`  |  Agent ID

`agent.id`

要用于创建或更新 Deployment 的 Agent ID。

**type** `string` `必选`  |  引用类型

`agent.type`

引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`agent.version`

每次运行使用的 Agent 版本号；省略时固定当前有效版本。

**environment_id** `string`  |  Environment ID

替换后续 Run 使用的 Environment ID。不能传 `null` 或空字符串。

**initial_events** `object[]`  |  初始事件

整体替换每次运行创建新 Session 后发送的启动事件模板。支持 `user.message` 事件，字段结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

不能传 `null` 或空数组；已受理的 Run 继续使用原快照。

用户消息 `object`

用户消息事件。每次运行创建 Session 后，平台会把该消息作为启动任务的第一条用户输入发送给 Agent。

**content** `object[]` `必选`  |  消息内容

`initial_events.content`

消息内容块列表。支持文本、图片、文档和视频，字段结构与发送会话事件接口中的 `user.message` 一致；详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

**type** `string` `必选`  |  内容类型

`initial_events.content.type`

内容块类型。完整结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。可选值：`text`、`image`、`document`、`video`。

**type** `string` `必选`  |  事件类型

`initial_events.type`

事件类型，固定为 `user.message`。

**schedule** `object`  |  定时计划

整体替换定时计划。传 `null` 时移除计划，保留手动运行能力。

**expression** `string` `必选`  |  Cron 表达式

`schedule.expression`

五段式 cron 表达式，格式为 `分钟 小时 日期 月份 星期`。例如 `0 9 * * 1-5` 表示在配置时区的工作日 09:00 触发；不支持秒、年份和 `@daily` 等快捷写法。星期字段支持数字 `0-7`（`0` 和 `7` 均表示周日）及英文简写 `SUN`~`SAT`。

**timezone** `string` `必选`  |  时区

`schedule.timezone`

cron 表达式使用的 IANA 时区，例如 `Asia/Shanghai`、`UTC` 或 `America/New_York`。平台按该时区计算计划触发时间。

**type** `string` `必选`  |  计划类型

`schedule.type`

计划类型，固定为 `cron`。

**resources** `object[]`  |  挂载资源

整体替换挂载资源。传 `null` 或空数组时清空资源。

> **说明**

> 当 Environment 的 `config.type` 为 `self_hosted` 时，不能配置 `resources`。

> 更新 Deployment 时，平台只校验 `file_id` 和 `mount_path` 的格式；文件是否存在、当前账号是否可访问，会在每次 Run 启动时校验。

**type** `string` `必选`  |  资源类型

`resources.type`

资源类型。`file` 表示通过 Files API 上传并挂载到 Session 的文件；`memory_store` 表示挂载到 Session 的记忆库；`tos` 表示挂载到 Session 的 TOS 对象目录。

**access** `string`  |  访问权限

`resources.access`

每次运行创建的 Session 对该资源的访问权限。`read_only` 表示智能体只能读取资源；`read_write` 表示智能体可以读取和修改支持写入的资源。

**file_id** `string`  |  文件 ID

`resources.file_id`

当 *type* 为 `file` 时，表示要挂载到 Session 的文件 ID，通过 Files API 上传文件后获得。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

当 *type* 为 `memory_store` 时，表示要挂载到 Session 的记忆库 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

该资源在每次运行创建的 Session 运行环境中的挂载路径。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

当 *type* 为 `tos` 时，表示待挂载目录所在的 TOS 存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

当 *type* 为 `tos` 时，表示 TOS 中待挂载目录的对象前缀。前缀必须以 `/` 结尾。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

当 *type* 为 `tos` 时，表示源存储桶所在地域的 Region ID。

**vault_ids** `string[]`  |  保管库 ID

整体替换 Vault ID 列表。传 `null` 或空数组时清空列表。

**tags** `object[]`  |  标签

整体替换标签。传 `null` 或空数组时清空标签。

**key** `string` `必选`  |  标签键

`tags.key`

标签键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

标签值，用于记录该分类维度的具体内容。

## 响应参数

**agent** `object`  |  Agent 引用

Deployment 固定使用的 Agent 和版本。

**id** `string`  |  Agent ID

`agent.id`

Deployment 使用的 Agent ID。

**type** `string`  |  对象类型

`agent.type`

Agent 引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`agent.version`

Deployment 固定使用的 Agent 版本号。

**created_at** `string`  |  创建时间

Deployment 创建时间，采用 RFC 3339 格式。

**environment_id** `string`  |  Environment ID

每次运行使用的 Environment ID。

**id** `string`  |  Deployment ID

Deployment 的唯一标识符，以 `depl-` 开头，形如 `depl-<14位时间戳>-<10位随机字符>`。

**initial_events** `object[]`  |  初始事件

每次运行创建新 Session 后发送的启动事件模板。

用户消息 `object`

用户消息事件。每次运行创建 Session 后，平台会把该消息作为启动任务的第一条用户输入发送给 Agent。

**content** `object[]`  |  消息内容

`initial_events.content`

消息内容块列表。支持文本、图片、文档和视频，字段结构与发送会话事件接口中的 `user.message` 一致；详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

**type** `string`  |  内容类型

`initial_events.content.type`

内容块类型。完整结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。可选值：`text`、`image`、`document`、`video`。

**type** `string`  |  事件类型

`initial_events.type`

事件类型，固定为 `user.message`。

**name** `string`  |  名称

Deployment 名称。

**resources** `object[]`  |  挂载资源

每次运行创建 Session 时使用的资源配置。

**type** `string`  |  资源类型

`resources.type`

资源类型。`file` 表示通过 Files API 上传并挂载到 Session 的文件；`memory_store` 表示挂载到 Session 的记忆库；`tos` 表示挂载到 Session 的 TOS 对象目录。

**access** `string`  |  访问权限

`resources.access`

每次运行创建的 Session 对该资源的访问权限。`read_only` 表示智能体只能读取资源；`read_write` 表示智能体可以读取和修改支持写入的资源。

**file_id** `string`  |  文件 ID

`resources.file_id`

当 *type* 为 `file` 时，表示要挂载到 Session 的文件 ID，通过 Files API 上传文件后获得。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

当 *type* 为 `memory_store` 时，表示要挂载到 Session 的记忆库 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

该资源在每次运行创建的 Session 运行环境中的挂载路径。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

当 *type* 为 `tos` 时，表示待挂载目录所在的 TOS 存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

当 *type* 为 `tos` 时，表示 TOS 中待挂载目录的对象前缀。前缀必须以 `/` 结尾。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

当 *type* 为 `tos` 时，表示源存储桶所在地域的 Region ID。

**status** `string`  |  运行状态

Deployment 的调度状态。`paused` 不接受定时触发，但仍允许手动运行；`archived_at` 有值时已归档，无论该字段取值如何都不再接受任何触发。取值：`active` / `paused`。

**tags** `object[]`  |  标签

Deployment 标签列表。

**key** `string`  |  标签键

`tags.key`

标签键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

标签值，用于记录该分类维度的具体内容。

**type** `string`  |  对象类型

对象类型，固定为 `deployment`。

**updated_at** `string`  |  更新时间

Deployment 最近更新时间，采用 RFC 3339 格式。

**vault_ids** `string[]`  |  保管库 ID

每次运行创建 Session 时绑定的 Vault ID 列表。

**archived_at** `string`  |  归档时间

Deployment 归档时间，采用 RFC 3339 格式。未归档时不返回该字段。

**description** `string`  |  描述

Deployment 描述。未设置时不返回该字段。

**paused_reason** `object`  |  暂停原因

Deployment 暂停的原因。*status* 为 `active` 时不返回该字段。

**type** `string`  |  暂停类型

`paused_reason.type`

暂停原因类型。`manual` 表示调用暂停接口；`error` 表示 Run 遇到不可恢复错误后自动暂停。

**error** `object`  |  暂停错误

`paused_reason.error`

自动暂停时的错误信息。*type* 为 `manual` 时不返回该字段。

**message** `string`  |  错误信息

`paused_reason.error.message`

用于定位失败原因的可读信息。

**type** `string`  |  错误类型

`paused_reason.error.type`

错误分类。

**schedule** `object`  |  定时计划

定时触发计划。仅支持手动运行时不返回该字段。

**expression** `string`  |  Cron 表达式

`schedule.expression`

五段式 cron 表达式，格式为 `分钟 小时 日期 月份 星期`。例如 `0 9 * * 1-5` 表示在配置时区的工作日 09:00 触发；不支持秒、年份和 `@daily` 等快捷写法。星期字段支持数字 `0-7`（`0` 和 `7` 均表示周日）及英文简写 `SUN`~`SAT`。

**timezone** `string`  |  时区

`schedule.timezone`

cron 表达式使用的 IANA 时区，例如 `Asia/Shanghai`、`UTC` 或 `America/New_York`。平台按该时区计算计划触发时间。

**type** `string`  |  计划类型

`schedule.type`

计划类型，固定为 `cron`。

**upcoming_runs_at** `string[]`  |  后续计划时间

`schedule.upcoming_runs_at`

接下来最多 5 个理论计划时间，采用 RFC 3339 格式，不包含调度抖动。Deployment 暂停时仍返回按当前计划计算的时间；归档后返回空数组。

**last_run_at** `string`  |  最近定时运行时间

`schedule.last_run_at`

最近一次定时 Run 的理论计划时间，采用 RFC 3339 格式。尚未定时触发时不返回该字段；手动 Run 不更新该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"},{\"label\":\"DEPLOYMENT_ID\",\"value\":\"DEPLOYMENT_ID\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"更新 Deployment\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\",\"DEPLOYMENT_ID\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\" \\\\\\n  -H \\\"Content-Type: application/json\\\" \\\\\\n  -d '{\\n    \\\"name\\\": \\\"工作日午间业务日报\\\",\\n    \\\"schedule\\\": {\\n      \\\"type\\\": \\\"cron\\\",\\n      \\\"expression\\\": \\\"0 12 * * 1-5\\\",\\n      \\\"timezone\\\": \\\"Asia/Shanghai\\\"\\n    }\\n  }'\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"type\\\": \\\"deployment\\\",\\n  \\\"id\\\": \\\"depl-20261020090000-a1b2c\\\",\\n  \\\"name\\\": \\\"工作日午间业务日报\\\",\\n  \\\"description\\\": \\\"汇总昨日业务数据并生成日报\\\",\\n  \\\"agent\\\": {\\n    \\\"type\\\": \\\"agent\\\",\\n    \\\"id\\\": \\\"agent-20261018090000-a1b2c\\\",\\n    \\\"version\\\": 3\\n  },\\n  \\\"environment_id\\\": \\\"env-20261018090500-d3e4f\\\",\\n  \\\"initial_events\\\": [\\n    {\\n      \\\"type\\\": \\\"user.message\\\",\\n      \\\"content\\\": [\\n        {\\n          \\\"type\\\": \\\"text\\\",\\n          \\\"text\\\": \\\"分析昨日业务数据，生成日报并列出异常指标。\\\"\\n        }\\n      ]\\n    }\\n  ],\\n  \\\"schedule\\\": {\\n    \\\"type\\\": \\\"cron\\\",\\n    \\\"expression\\\": \\\"0 12 * * 1-5\\\",\\n    \\\"timezone\\\": \\\"Asia/Shanghai\\\",\\n    \\\"upcoming_runs_at\\\": [\\n      \\\"2026-10-21T04:00:00Z\\\",\\n      \\\"2026-10-22T04:00:00Z\\\"\\n    ]\\n  },\\n  \\\"status\\\": \\\"active\\\",\\n  \\\"resources\\\": [],\\n  \\\"vault_ids\\\": [],\\n  \\\"tags\\\": [\\n    {\\n      \\\"key\\\": \\\"business\\\",\\n      \\\"value\\\": \\\"daily-report\\\"\\n    }\\n  ],\\n  \\\"created_at\\\": \\\"2026-10-20T01:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-20T01:10:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"lIdMZzMj\"}],\"key\":\"BJ95KVhr\"}]}"} />);
```

---

<a id="doc-2781356"></a>

## Deployments / 查询 Deployment 详情

> 来源：[https://docs.volcengine.com/docs/82379/2781356?lang=zh](https://docs.volcengine.com/docs/82379/2781356?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/deployments/{deployment_id}`

查询指定 Deployment 的完整配置、当前状态（`active`/`paused`/已归档）和下一次触发时间，用于确认配置是否生效、排查定时任务是否按计划运行。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**deployment_id** `string` `必选`  |  Deployment ID

要查询的 Deployment ID。

## 响应参数

**agent** `object`  |  Agent 引用

Deployment 固定使用的 Agent 和版本。

**id** `string`  |  Agent ID

`agent.id`

Deployment 使用的 Agent ID。

**type** `string`  |  对象类型

`agent.type`

Agent 引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`agent.version`

Deployment 固定使用的 Agent 版本号。

**created_at** `string`  |  创建时间

Deployment 创建时间，采用 RFC 3339 格式。

**environment_id** `string`  |  Environment ID

每次运行使用的 Environment ID。

**id** `string`  |  Deployment ID

Deployment 的唯一标识符，以 `depl-` 开头，形如 `depl-<14位时间戳>-<10位随机字符>`。

**initial_events** `object[]`  |  初始事件

每次运行创建新 Session 后发送的启动事件模板。

用户消息 `object`

用户消息事件。每次运行创建 Session 后，平台会把该消息作为启动任务的第一条用户输入发送给 Agent。

**content** `object[]`  |  消息内容

`initial_events.content`

消息内容块列表。支持文本、图片、文档和视频，字段结构与发送会话事件接口中的 `user.message` 一致；详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

**type** `string`  |  内容类型

`initial_events.content.type`

内容块类型。完整结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。可选值：`text`、`image`、`document`、`video`。

**type** `string`  |  事件类型

`initial_events.type`

事件类型，固定为 `user.message`。

**name** `string`  |  名称

Deployment 名称。

**resources** `object[]`  |  挂载资源

每次运行创建 Session 时使用的资源配置。

**type** `string`  |  资源类型

`resources.type`

资源类型。`file` 表示通过 Files API 上传并挂载到 Session 的文件；`memory_store` 表示挂载到 Session 的记忆库；`tos` 表示挂载到 Session 的 TOS 对象目录。

**access** `string`  |  访问权限

`resources.access`

每次运行创建的 Session 对该资源的访问权限。`read_only` 表示智能体只能读取资源；`read_write` 表示智能体可以读取和修改支持写入的资源。

**file_id** `string`  |  文件 ID

`resources.file_id`

当 *type* 为 `file` 时，表示要挂载到 Session 的文件 ID，通过 Files API 上传文件后获得。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

当 *type* 为 `memory_store` 时，表示要挂载到 Session 的记忆库 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

该资源在每次运行创建的 Session 运行环境中的挂载路径。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

当 *type* 为 `tos` 时，表示待挂载目录所在的 TOS 存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

当 *type* 为 `tos` 时，表示 TOS 中待挂载目录的对象前缀。前缀必须以 `/` 结尾。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

当 *type* 为 `tos` 时，表示源存储桶所在地域的 Region ID。

**status** `string`  |  运行状态

Deployment 的调度状态。`paused` 不接受定时触发，但仍允许手动运行；`archived_at` 有值时已归档，无论该字段取值如何都不再接受任何触发。取值：`active` / `paused`。

**tags** `object[]`  |  标签

Deployment 标签列表。

**key** `string`  |  标签键

`tags.key`

标签键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

标签值，用于记录该分类维度的具体内容。

**type** `string`  |  对象类型

对象类型，固定为 `deployment`。

**updated_at** `string`  |  更新时间

Deployment 最近更新时间，采用 RFC 3339 格式。

**vault_ids** `string[]`  |  保管库 ID

每次运行创建 Session 时绑定的 Vault ID 列表。

**archived_at** `string`  |  归档时间

Deployment 归档时间，采用 RFC 3339 格式。未归档时不返回该字段。

**description** `string`  |  描述

Deployment 描述。未设置时不返回该字段。

**paused_reason** `object`  |  暂停原因

Deployment 暂停的原因。*status* 为 `active` 时不返回该字段。

**type** `string`  |  暂停类型

`paused_reason.type`

暂停原因类型。`manual` 表示调用暂停接口；`error` 表示 Run 遇到不可恢复错误后自动暂停。

**error** `object`  |  暂停错误

`paused_reason.error`

自动暂停时的错误信息。*type* 为 `manual` 时不返回该字段。

**message** `string`  |  错误信息

`paused_reason.error.message`

用于定位失败原因的可读信息。

**type** `string`  |  错误类型

`paused_reason.error.type`

错误分类。

**schedule** `object`  |  定时计划

定时触发计划。仅支持手动运行时不返回该字段。

**expression** `string`  |  Cron 表达式

`schedule.expression`

五段式 cron 表达式，格式为 `分钟 小时 日期 月份 星期`。例如 `0 9 * * 1-5` 表示在配置时区的工作日 09:00 触发；不支持秒、年份和 `@daily` 等快捷写法。

**timezone** `string`  |  时区

`schedule.timezone`

cron 表达式使用的 IANA 时区，例如 `Asia/Shanghai`、`UTC` 或 `America/New_York`。平台按该时区计算计划触发时间。

**type** `string`  |  计划类型

`schedule.type`

计划类型，固定为 `cron`。

**upcoming_runs_at** `string[]`  |  后续计划时间

`schedule.upcoming_runs_at`

接下来最多 5 个理论计划时间，采用 RFC 3339 格式，不包含调度抖动。Deployment 暂停时仍返回按当前计划计算的时间；归档后返回空数组。

**last_run_at** `string`  |  最近定时运行时间

`schedule.last_run_at`

最近一次定时 Run 的理论计划时间，采用 RFC 3339 格式。尚未定时触发时不返回该字段；手动 Run 不更新该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"},{\"label\":\"DEPLOYMENT_ID\",\"value\":\"DEPLOYMENT_ID\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询 Deployment 详情\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\",\"DEPLOYMENT_ID\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"type\\\": \\\"deployment\\\",\\n  \\\"id\\\": \\\"depl-20261020090000-a1b2c\\\",\\n  \\\"name\\\": \\\"工作日业务日报\\\",\\n  \\\"description\\\": \\\"汇总昨日业务数据并生成日报\\\",\\n  \\\"agent\\\": {\\n    \\\"type\\\": \\\"agent\\\",\\n    \\\"id\\\": \\\"agent-20261018090000-a1b2c\\\",\\n    \\\"version\\\": 3\\n  },\\n  \\\"environment_id\\\": \\\"env-20261018090500-d3e4f\\\",\\n  \\\"initial_events\\\": [\\n    {\\n      \\\"type\\\": \\\"user.message\\\",\\n      \\\"content\\\": [\\n        {\\n          \\\"type\\\": \\\"text\\\",\\n          \\\"text\\\": \\\"分析昨日业务数据，生成日报并列出异常指标。\\\"\\n        }\\n      ]\\n    }\\n  ],\\n  \\\"schedule\\\": {\\n    \\\"type\\\": \\\"cron\\\",\\n    \\\"expression\\\": \\\"0 9 * * 1-5\\\",\\n    \\\"timezone\\\": \\\"Asia/Shanghai\\\",\\n    \\\"upcoming_runs_at\\\": [\\n      \\\"2026-10-21T01:00:00Z\\\",\\n      \\\"2026-10-22T01:00:00Z\\\"\\n    ]\\n  },\\n  \\\"status\\\": \\\"active\\\",\\n  \\\"resources\\\": [],\\n  \\\"vault_ids\\\": [],\\n  \\\"tags\\\": [\\n    {\\n      \\\"key\\\": \\\"business\\\",\\n      \\\"value\\\": \\\"daily-report\\\"\\n    }\\n  ],\\n  \\\"created_at\\\": \\\"2026-10-20T01:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-20T01:00:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"HL9zDHlq\"}],\"key\":\"DUhvfqGP\"}]}"} />);
```

---

<a id="doc-2781355"></a>

## Deployments / 查询 Deployment 列表

> 来源：[https://docs.volcengine.com/docs/82379/2781355?lang=zh](https://docs.volcengine.com/docs/82379/2781355?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/deployments`

查询当前账号和项目下的全部 Deployment，用于浏览和维护定时任务。

列表按创建时间倒序排列；列表较长时，将上一次响应中的 `next_page` 原样传入即可翻页。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**agent_id** `string`  |  Agent ID

按 Agent ID 精确筛选。

**created_at_gte** `string`  |  创建时间下界

只返回创建时间大于或等于该值的 Deployment，采用 RFC 3339 格式。

**created_at_lte** `string`  |  创建时间上界

只返回创建时间小于或等于该值的 Deployment，采用 RFC 3339 格式。

**include_archived** `boolean` `默认值 false`  |  包含归档项

是否包含已归档的 Deployment。

**limit** `integer` `默认值 20`  |  每页数量

每页返回的最大记录数。

**取值范围**：`[1, 100]`

**page** `string`  |  下一页标识

首次查询时省略；继续查询时，将上一页响应返回的 `next_page` 原样传入，不要解析、修改或自行生成。最后一页不再返回 `next_page`，此时停止翻页。

**search** `string`  |  搜索内容

传完整 Deployment ID 时按 ID 精确匹配；其他值按名称模糊匹配。

**status** `string`  |  运行状态

按运行状态筛选。仅支持 `active` 和 `paused`，传其他值返回 400 错误。归档项是否进入结果由 `include_archived` 单独控制。

## 响应参数

**data** `object[]`  |  Deployment 列表

当前页的 Deployment 对象列表。

**agent** `object`  |  Agent 引用

`data.agent`

Deployment 固定使用的 Agent 和版本。

**id** `string`  |  Agent ID

`data.agent.id`

Deployment 使用的 Agent ID。

**type** `string`  |  对象类型

`data.agent.type`

Agent 引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`data.agent.version`

Deployment 固定使用的 Agent 版本号。

**created_at** `string`  |  创建时间

`data.created_at`

Deployment 创建时间，采用 RFC 3339 格式。

**environment_id** `string`  |  Environment ID

`data.environment_id`

每次运行使用的 Environment ID。

**id** `string`  |  Deployment ID

`data.id`

Deployment 的唯一标识符，以 `depl-` 开头，形如 `depl-<14位时间戳>-<10位随机字符>`。

**initial_events** `object[]`  |  初始事件

`data.initial_events`

每次运行创建新 Session 后发送的启动事件模板。

用户消息 `object`

用户消息事件。每次运行创建 Session 后，平台会把该消息作为启动任务的第一条用户输入发送给 Agent。

**content** `object[]`  |  消息内容

`data.initial_events.content`

消息内容块列表。支持文本、图片、文档和视频，字段结构与发送会话事件接口中的 `user.message` 一致；详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

**type** `string`  |  内容类型

`data.initial_events.content.type`

内容块类型。完整结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。可选值：`text`、`image`、`document`、`video`。

**type** `string`  |  事件类型

`data.initial_events.type`

事件类型，固定为 `user.message`。

**name** `string`  |  名称

`data.name`

Deployment 名称。

**resources** `object[]`  |  挂载资源

`data.resources`

每次运行创建 Session 时使用的资源配置。

**type** `string`  |  资源类型

`data.resources.type`

资源类型。`file` 表示通过 Files API 上传并挂载到 Session 的文件；`memory_store` 表示挂载到 Session 的记忆库；`tos` 表示挂载到 Session 的 TOS 对象目录。

**access** `string`  |  访问权限

`data.resources.access`

每次运行创建的 Session 对该资源的访问权限。`read_only` 表示智能体只能读取资源；`read_write` 表示智能体可以读取和修改支持写入的资源。

**file_id** `string`  |  文件 ID

`data.resources.file_id`

当 *type* 为 `file` 时，表示要挂载到 Session 的文件 ID，通过 Files API 上传文件后获得。

**memory_store_id** `string`  |  记忆库 ID

`data.resources.memory_store_id`

当 *type* 为 `memory_store` 时，表示要挂载到 Session 的记忆库 ID。

**mount_path** `string`  |  挂载路径

`data.resources.mount_path`

该资源在每次运行创建的 Session 运行环境中的挂载路径。

**tos_bucket** `string`  |  TOS 存储桶

`data.resources.tos_bucket`

当 *type* 为 `tos` 时，表示待挂载目录所在的 TOS 存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`data.resources.tos_key`

当 *type* 为 `tos` 时，表示 TOS 中待挂载目录的对象前缀。前缀必须以 `/` 结尾。

**tos_region** `string`  |  TOS 地域

`data.resources.tos_region`

当 *type* 为 `tos` 时，表示源存储桶所在地域的 Region ID。

**status** `string`  |  运行状态

`data.status`

Deployment 的调度状态。`paused` 不接受定时触发，但仍允许手动运行；`archived_at` 有值时已归档，无论该字段取值如何都不再接受任何触发。取值：`active` / `paused`。

**tags** `object[]`  |  标签

`data.tags`

Deployment 标签列表。

**key** `string`  |  标签键

`data.tags.key`

标签键，用于标识分类维度。

**value** `string`  |  标签值

`data.tags.value`

标签值，用于记录该分类维度的具体内容。

**type** `string`  |  对象类型

`data.type`

对象类型，固定为 `deployment`。

**updated_at** `string`  |  更新时间

`data.updated_at`

Deployment 最近更新时间，采用 RFC 3339 格式。

**vault_ids** `string[]`  |  保管库 ID

`data.vault_ids`

每次运行创建 Session 时绑定的 Vault ID 列表。

**archived_at** `string`  |  归档时间

`data.archived_at`

Deployment 归档时间，采用 RFC 3339 格式。未归档时不返回该字段。

**description** `string`  |  描述

`data.description`

Deployment 描述。未设置时不返回该字段。

**paused_reason** `object`  |  暂停原因

`data.paused_reason`

Deployment 暂停的原因。*status* 为 `active` 时不返回该字段。

**type** `string`  |  暂停类型

`data.paused_reason.type`

暂停原因类型。`manual` 表示调用暂停接口；`error` 表示 Run 遇到不可恢复错误后自动暂停。

**error** `object`  |  暂停错误

`data.paused_reason.error`

自动暂停时的错误信息。*type* 为 `manual` 时不返回该字段。

**message** `string`  |  错误信息

`data.paused_reason.error.message`

用于定位失败原因的可读信息。

**type** `string`  |  错误类型

`data.paused_reason.error.type`

错误分类。

**schedule** `object`  |  定时计划

`data.schedule`

定时触发计划。仅支持手动运行时不返回该字段。

**expression** `string`  |  Cron 表达式

`data.schedule.expression`

五段式 cron 表达式，格式为 `分钟 小时 日期 月份 星期`。例如 `0 9 * * 1-5` 表示在配置时区的工作日 09:00 触发；不支持秒、年份和 `@daily` 等快捷写法。

**timezone** `string`  |  时区

`data.schedule.timezone`

cron 表达式使用的 IANA 时区，例如 `Asia/Shanghai`、`UTC` 或 `America/New_York`。平台按该时区计算计划触发时间。

**type** `string`  |  计划类型

`data.schedule.type`

计划类型，固定为 `cron`。

**upcoming_runs_at** `string[]`  |  后续计划时间

`data.schedule.upcoming_runs_at`

接下来最多 5 个理论计划时间，采用 RFC 3339 格式，不包含调度抖动。Deployment 暂停时仍返回按当前计划计算的时间；归档后返回空数组。

**last_run_at** `string`  |  最近定时运行时间

`data.schedule.last_run_at`

最近一次定时 Run 的理论计划时间，采用 RFC 3339 格式。尚未定时触发时不返回该字段；手动 Run 不更新该字段。

**next_page** `string`  |  下一页标识

还有更多结果时返回。继续查询时，将该值原样传入 `page`，不要解析、修改或自行生成；最后一页不返回该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询 Deployment 列表\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/deployments?status=active&limit=1\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"type\\\": \\\"deployment\\\",\\n      \\\"id\\\": \\\"depl-20261020090000-a1b2c\\\",\\n      \\\"name\\\": \\\"工作日业务日报\\\",\\n      \\\"description\\\": \\\"汇总昨日业务数据并生成日报\\\",\\n      \\\"agent\\\": {\\n        \\\"type\\\": \\\"agent\\\",\\n        \\\"id\\\": \\\"agent-20261018090000-a1b2c\\\",\\n        \\\"version\\\": 3\\n      },\\n      \\\"environment_id\\\": \\\"env-20261018090500-d3e4f\\\",\\n      \\\"initial_events\\\": [\\n        {\\n          \\\"type\\\": \\\"user.message\\\",\\n          \\\"content\\\": [\\n            {\\n              \\\"type\\\": \\\"text\\\",\\n              \\\"text\\\": \\\"分析昨日业务数据，生成日报并列出异常指标。\\\"\\n            }\\n          ]\\n        }\\n      ],\\n      \\\"schedule\\\": {\\n        \\\"type\\\": \\\"cron\\\",\\n        \\\"expression\\\": \\\"0 9 * * 1-5\\\",\\n        \\\"timezone\\\": \\\"Asia/Shanghai\\\",\\n        \\\"upcoming_runs_at\\\": [\\n          \\\"2026-10-21T01:00:00Z\\\",\\n          \\\"2026-10-22T01:00:00Z\\\"\\n        ]\\n      },\\n      \\\"status\\\": \\\"active\\\",\\n      \\\"resources\\\": [],\\n      \\\"vault_ids\\\": [],\\n      \\\"tags\\\": [\\n        {\\n          \\\"key\\\": \\\"business\\\",\\n          \\\"value\\\": \\\"daily-report\\\"\\n        }\\n      ],\\n      \\\"created_at\\\": \\\"2026-10-20T01:00:00Z\\\",\\n      \\\"updated_at\\\": \\\"2026-10-20T01:00:00Z\\\"\\n    }\\n  ],\\n  \\\"next_page\\\": \\\"MTc2MDkyMjAwMDAwMDAwMDpkZXBsLTEwMDE\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"pskz9bdZ\"}],\"key\":\"iRdoLYYr\"}]}"} />);
```

---

<a id="doc-2781359"></a>

## Deployments / 恢复 Deployment

> 来源：[https://docs.volcengine.com/docs/82379/2781359?lang=zh](https://docs.volcengine.com/docs/82379/2781359?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/deployments/{deployment_id}/unpause`

恢复已暂停的 Deployment，继续按定时计划运行任务。恢复时，服务端重新校验 Agent、Environment、Vault 和 Memory Store；`type=file` 资源是否可访问，在下一次 Run 启动时校验。

平台从恢复后的下一个计划时间继续运行，不补跑暂停期间错过的计划。对已恢复（`active`）的 Deployment 重复调用恢复接口会返回 `InvalidAction` 错误。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**deployment_id** `string` `必选`  |  Deployment ID

要恢复的 Deployment ID。

## 响应参数

**agent** `object`  |  Agent 引用

Deployment 固定使用的 Agent 和版本。

**id** `string`  |  Agent ID

`agent.id`

Deployment 使用的 Agent ID。

**type** `string`  |  对象类型

`agent.type`

Agent 引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`agent.version`

Deployment 固定使用的 Agent 版本号。

**created_at** `string`  |  创建时间

Deployment 创建时间，采用 RFC 3339 格式。

**environment_id** `string`  |  Environment ID

每次运行使用的 Environment ID。

**id** `string`  |  Deployment ID

Deployment 的唯一标识符，以 `depl-` 开头，形如 `depl-<14位时间戳>-<10位随机字符>`。

**initial_events** `object[]`  |  初始事件

每次运行创建新 Session 后发送的启动事件模板。

用户消息 `object`

用户消息事件。每次运行创建 Session 后，平台会把该消息作为启动任务的第一条用户输入发送给 Agent。

**content** `object[]`  |  消息内容

`initial_events.content`

消息内容块列表。支持文本、图片、文档和视频，字段结构与发送会话事件接口中的 `user.message` 一致；详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

**type** `string`  |  内容类型

`initial_events.content.type`

内容块类型。完整结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。可选值：`text`、`image`、`document`、`video`。

**type** `string`  |  事件类型

`initial_events.type`

事件类型，固定为 `user.message`。

**name** `string`  |  名称

Deployment 名称。

**resources** `object[]`  |  挂载资源

每次运行创建 Session 时使用的资源配置。

**type** `string`  |  资源类型

`resources.type`

资源类型。`file` 表示通过 Files API 上传并挂载到 Session 的文件；`memory_store` 表示挂载到 Session 的记忆库；`tos` 表示挂载到 Session 的 TOS 对象目录。

**access** `string`  |  访问权限

`resources.access`

每次运行创建的 Session 对该资源的访问权限。`read_only` 表示智能体只能读取资源；`read_write` 表示智能体可以读取和修改支持写入的资源。

**file_id** `string`  |  文件 ID

`resources.file_id`

当 *type* 为 `file` 时，表示要挂载到 Session 的文件 ID，通过 Files API 上传文件后获得。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

当 *type* 为 `memory_store` 时，表示要挂载到 Session 的记忆库 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

该资源在每次运行创建的 Session 运行环境中的挂载路径。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

当 *type* 为 `tos` 时，表示待挂载目录所在的 TOS 存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

当 *type* 为 `tos` 时，表示 TOS 中待挂载目录的对象前缀。前缀必须以 `/` 结尾。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

当 *type* 为 `tos` 时，表示源存储桶所在地域的 Region ID。

**status** `string`  |  运行状态

Deployment 的调度状态。`paused` 不接受定时触发，但仍允许手动运行；`archived_at` 有值时已归档，无论该字段取值如何都不再接受任何触发。取值：`active` / `paused`。

**tags** `object[]`  |  标签

Deployment 标签列表。

**key** `string`  |  标签键

`tags.key`

标签键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

标签值，用于记录该分类维度的具体内容。仅标签键不能为空。

**type** `string`  |  对象类型

对象类型，固定为 `deployment`。

**updated_at** `string`  |  更新时间

Deployment 最近更新时间，采用 RFC 3339 格式。

**vault_ids** `string[]`  |  保管库 ID

每次运行创建 Session 时绑定的 Vault ID 列表。

**archived_at** `string`  |  归档时间

Deployment 归档时间，采用 RFC 3339 格式。未归档时不返回该字段。

**description** `string`  |  描述

Deployment 描述。未设置时不返回该字段。

**paused_reason** `object`  |  暂停原因

Deployment 暂停的原因。*status* 为 `active` 时不返回该字段。

**type** `string`  |  暂停类型

`paused_reason.type`

暂停原因类型。`manual` 表示调用暂停接口；`error` 表示 Run 遇到不可恢复错误后自动暂停。

**error** `object`  |  暂停错误

`paused_reason.error`

自动暂停时的错误信息。*type* 为 `manual` 时不返回该字段。

**message** `string`  |  错误信息

`paused_reason.error.message`

用于定位失败原因的可读信息。

**type** `string`  |  错误类型

`paused_reason.error.type`

错误分类。

**schedule** `object`  |  定时计划

定时触发计划。仅支持手动运行时不返回该字段。

**expression** `string`  |  Cron 表达式

`schedule.expression`

五段式 cron 表达式，格式为 `分钟 小时 日期 月份 星期`。例如 `0 9 * * 1-5` 表示在配置时区的工作日 09:00 触发；不支持秒、年份和 `@daily` 等快捷写法。

**timezone** `string`  |  时区

`schedule.timezone`

cron 表达式使用的 IANA 时区，例如 `Asia/Shanghai`、`UTC` 或 `America/New_York`。平台按该时区计算计划触发时间。

**type** `string`  |  计划类型

`schedule.type`

计划类型，固定为 `cron`。

**upcoming_runs_at** `string[]`  |  后续计划时间

`schedule.upcoming_runs_at`

接下来最多 5 个理论计划时间，采用 RFC 3339 格式，不包含调度抖动。Deployment 暂停时仍返回按当前计划计算的时间；归档后返回空数组。

**last_run_at** `string`  |  最近定时运行时间

`schedule.last_run_at`

最近一次定时 Run 的理论计划时间，采用 RFC 3339 格式。尚未定时触发时不返回该字段；手动 Run 不更新该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"},{\"label\":\"DEPLOYMENT_ID\",\"value\":\"DEPLOYMENT_ID\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"恢复 Deployment\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\",\"DEPLOYMENT_ID\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X POST \\\"https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID/unpause\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"type\\\": \\\"deployment\\\",\\n  \\\"id\\\": \\\"depl-20261020090000-a1b2c\\\",\\n  \\\"name\\\": \\\"工作日业务日报\\\",\\n  \\\"description\\\": \\\"汇总昨日业务数据并生成日报\\\",\\n  \\\"agent\\\": {\\n    \\\"type\\\": \\\"agent\\\",\\n    \\\"id\\\": \\\"agent-20261018090000-a1b2c\\\",\\n    \\\"version\\\": 3\\n  },\\n  \\\"environment_id\\\": \\\"env-20261018090500-d3e4f\\\",\\n  \\\"initial_events\\\": [\\n    {\\n      \\\"type\\\": \\\"user.message\\\",\\n      \\\"content\\\": [\\n        {\\n          \\\"type\\\": \\\"text\\\",\\n          \\\"text\\\": \\\"分析昨日业务数据，生成日报并列出异常指标。\\\"\\n        }\\n      ]\\n    }\\n  ],\\n  \\\"schedule\\\": {\\n    \\\"type\\\": \\\"cron\\\",\\n    \\\"expression\\\": \\\"0 9 * * 1-5\\\",\\n    \\\"timezone\\\": \\\"Asia/Shanghai\\\",\\n    \\\"upcoming_runs_at\\\": [\\n      \\\"2026-10-21T01:00:00Z\\\",\\n      \\\"2026-10-22T01:00:00Z\\\"\\n    ]\\n  },\\n  \\\"status\\\": \\\"active\\\",\\n  \\\"resources\\\": [],\\n  \\\"vault_ids\\\": [],\\n  \\\"tags\\\": [\\n    {\\n      \\\"key\\\": \\\"business\\\",\\n      \\\"value\\\": \\\"daily-report\\\"\\n    }\\n  ],\\n  \\\"created_at\\\": \\\"2026-10-20T01:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-20T01:20:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"PCGLIwQH\"}],\"key\":\"BFUjC39o\"}]}"} />);
```

---

<a id="doc-2781358"></a>

## Deployments / 暂停 Deployment

> 来源：[https://docs.volcengine.com/docs/82379/2781358?lang=zh](https://docs.volcengine.com/docs/82379/2781358?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/deployments/{deployment_id}/pause`

临时停止 Deployment 的定时触发（例如维护期间），无需删除配置。暂停不会中断已受理或正在运行的 Session，暂停期间仍可调用立即运行接口手动触发。

对已暂停的 Deployment 重复调用暂停接口会返回 `InvalidAction` 错误。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**deployment_id** `string` `必选`  |  Deployment ID

要暂停的 Deployment ID。

## 响应参数

**agent** `object`  |  Agent 引用

Deployment 固定使用的 Agent 和版本。

**id** `string`  |  Agent ID

`agent.id`

Deployment 使用的 Agent ID。

**type** `string`  |  对象类型

`agent.type`

Agent 引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`agent.version`

Deployment 固定使用的 Agent 版本号。

**created_at** `string`  |  创建时间

Deployment 创建时间，采用 RFC 3339 格式。

**environment_id** `string`  |  Environment ID

每次运行使用的 Environment ID。

**id** `string`  |  Deployment ID

Deployment 的唯一标识符，以 `depl-` 开头，形如 `depl-<14位时间戳>-<10位随机字符>`。

**initial_events** `object[]`  |  初始事件

每次运行创建新 Session 后发送的启动事件模板。

用户消息 `object`

用户消息事件。每次运行创建 Session 后，平台会把该消息作为启动任务的第一条用户输入发送给 Agent。

**content** `object[]`  |  消息内容

`initial_events.content`

消息内容块列表。支持文本、图片、文档和视频，字段结构与发送会话事件接口中的 `user.message` 一致；详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

**type** `string`  |  内容类型

`initial_events.content.type`

内容块类型。完整结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。可选值：`text`、`image`、`document`、`video`。

**type** `string`  |  事件类型

`initial_events.type`

事件类型，固定为 `user.message`。

**name** `string`  |  名称

Deployment 名称。

**resources** `object[]`  |  挂载资源

每次运行创建 Session 时使用的资源配置。

**type** `string`  |  资源类型

`resources.type`

资源类型。`file` 表示通过 Files API 上传并挂载到 Session 的文件；`memory_store` 表示挂载到 Session 的记忆库；`tos` 表示挂载到 Session 的 TOS 对象目录。

**access** `string`  |  访问权限

`resources.access`

每次运行创建的 Session 对该资源的访问权限。`read_only` 表示智能体只能读取资源；`read_write` 表示智能体可以读取和修改支持写入的资源。

**file_id** `string`  |  文件 ID

`resources.file_id`

当 *type* 为 `file` 时，表示要挂载到 Session 的文件 ID，通过 Files API 上传文件后获得。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

当 *type* 为 `memory_store` 时，表示要挂载到 Session 的记忆库 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

该资源在每次运行创建的 Session 运行环境中的挂载路径。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

当 *type* 为 `tos` 时，表示待挂载目录所在的 TOS 存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

当 *type* 为 `tos` 时，表示 TOS 中待挂载目录的对象前缀。前缀必须以 `/` 结尾。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

当 *type* 为 `tos` 时，表示源存储桶所在地域的 Region ID。

**status** `string`  |  运行状态

Deployment 的调度状态。`paused` 不接受定时触发，但仍允许手动运行；`archived_at` 有值时已归档，无论该字段取值如何都不再接受任何触发。取值：`active` / `paused`。

**tags** `object[]`  |  标签

Deployment 标签列表。

**key** `string`  |  标签键

`tags.key`

标签键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

标签值，用于记录该分类维度的具体内容。仅标签键不能为空。

**type** `string`  |  对象类型

对象类型，固定为 `deployment`。

**updated_at** `string`  |  更新时间

Deployment 最近更新时间，采用 RFC 3339 格式。

**vault_ids** `string[]`  |  保管库 ID

每次运行创建 Session 时绑定的 Vault ID 列表。

**archived_at** `string`  |  归档时间

Deployment 归档时间，采用 RFC 3339 格式。未归档时不返回该字段。

**description** `string`  |  描述

Deployment 描述。未设置时不返回该字段。

**paused_reason** `object`  |  暂停原因

Deployment 暂停的原因。*status* 为 `active` 时不返回该字段。

**type** `string`  |  暂停类型

`paused_reason.type`

暂停原因类型。`manual` 表示调用暂停接口；`error` 表示 Run 遇到不可恢复错误后自动暂停。

**error** `object`  |  暂停错误

`paused_reason.error`

自动暂停时的错误信息。*type* 为 `manual` 时不返回该字段。

**message** `string`  |  错误信息

`paused_reason.error.message`

用于定位失败原因的可读信息。

**type** `string`  |  错误类型

`paused_reason.error.type`

错误分类。

**schedule** `object`  |  定时计划

定时触发计划。仅支持手动运行时不返回该字段。

**expression** `string`  |  Cron 表达式

`schedule.expression`

五段式 cron 表达式，格式为 `分钟 小时 日期 月份 星期`。例如 `0 9 * * 1-5` 表示在配置时区的工作日 09:00 触发；不支持秒、年份和 `@daily` 等快捷写法。

**timezone** `string`  |  时区

`schedule.timezone`

cron 表达式使用的 IANA 时区，例如 `Asia/Shanghai`、`UTC` 或 `America/New_York`。平台按该时区计算计划触发时间。

**type** `string`  |  计划类型

`schedule.type`

计划类型，固定为 `cron`。

**upcoming_runs_at** `string[]`  |  后续计划时间

`schedule.upcoming_runs_at`

接下来最多 5 个理论计划时间，采用 RFC 3339 格式，不包含调度抖动。Deployment 暂停时仍返回按当前计划计算的时间；归档后返回空数组。

**last_run_at** `string`  |  最近定时运行时间

`schedule.last_run_at`

最近一次定时 Run 的理论计划时间，采用 RFC 3339 格式。尚未定时触发时不返回该字段；手动 Run 不更新该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"},{\"label\":\"DEPLOYMENT_ID\",\"value\":\"DEPLOYMENT_ID\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"暂停 Deployment\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\",\"DEPLOYMENT_ID\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X POST \\\"https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID/pause\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"type\\\": \\\"deployment\\\",\\n  \\\"id\\\": \\\"depl-20261020090000-a1b2c\\\",\\n  \\\"name\\\": \\\"工作日业务日报\\\",\\n  \\\"description\\\": \\\"汇总昨日业务数据并生成日报\\\",\\n  \\\"agent\\\": {\\n    \\\"type\\\": \\\"agent\\\",\\n    \\\"id\\\": \\\"agent-20261018090000-a1b2c\\\",\\n    \\\"version\\\": 3\\n  },\\n  \\\"environment_id\\\": \\\"env-20261018090500-d3e4f\\\",\\n  \\\"initial_events\\\": [\\n    {\\n      \\\"type\\\": \\\"user.message\\\",\\n      \\\"content\\\": [\\n        {\\n          \\\"type\\\": \\\"text\\\",\\n          \\\"text\\\": \\\"分析昨日业务数据，生成日报并列出异常指标。\\\"\\n        }\\n      ]\\n    }\\n  ],\\n  \\\"schedule\\\": {\\n    \\\"type\\\": \\\"cron\\\",\\n    \\\"expression\\\": \\\"0 9 * * 1-5\\\",\\n    \\\"timezone\\\": \\\"Asia/Shanghai\\\",\\n    \\\"upcoming_runs_at\\\": [\\n      \\\"2026-10-21T01:00:00Z\\\",\\n      \\\"2026-10-22T01:00:00Z\\\"\\n    ]\\n  },\\n  \\\"status\\\": \\\"paused\\\",\\n  \\\"resources\\\": [],\\n  \\\"vault_ids\\\": [],\\n  \\\"tags\\\": [\\n    {\\n      \\\"key\\\": \\\"business\\\",\\n      \\\"value\\\": \\\"daily-report\\\"\\n    }\\n  ],\\n  \\\"created_at\\\": \\\"2026-10-20T01:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-20T01:15:00Z\\\",\\n  \\\"paused_reason\\\": {\\n    \\\"type\\\": \\\"manual\\\"\\n  }\\n}\",\"outputLanguage\":\"\",\"key\":\"ACAtUd9S\"}],\"key\":\"JXpofr5u\"}]}"} />);
```

---

<a id="doc-2781360"></a>

## Deployments / 归档 Deployment

> 来源：[https://docs.volcengine.com/docs/82379/2781360?lang=zh](https://docs.volcengine.com/docs/82379/2781360?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/deployments/{deployment_id}/archive`

归档不再使用的 Deployment，彻底停止其定时触发并保留运行历史。归档是终止操作，归档后不能更新、恢复或手动运行，但仍可以查询 Deployment 及其历史 Run。

对已归档的 Deployment 重复调用归档接口会返回 `InvalidAction` 错误。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**deployment_id** `string` `必选`  |  Deployment ID

要归档的 Deployment ID。

## 响应参数

**agent** `object`  |  Agent 引用

Deployment 固定使用的 Agent 和版本。

**id** `string`  |  Agent ID

`agent.id`

Deployment 使用的 Agent ID。

**type** `string`  |  对象类型

`agent.type`

Agent 引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`agent.version`

Deployment 固定使用的 Agent 版本号。

**created_at** `string`  |  创建时间

Deployment 创建时间，采用 RFC 3339 格式。

**environment_id** `string`  |  Environment ID

每次运行使用的 Environment ID。

**id** `string`  |  Deployment ID

Deployment 的唯一标识符，以 `depl-` 开头，形如 `depl-<14位时间戳>-<10位随机字符>`。

**initial_events** `object[]`  |  初始事件

每次运行创建新 Session 后发送的启动事件模板。

用户消息 `object`

用户消息事件。每次运行创建 Session 后，平台会把该消息作为启动任务的第一条用户输入发送给 Agent。

**content** `object[]`  |  消息内容

`initial_events.content`

消息内容块列表。支持文本、图片、文档和视频，字段结构与发送会话事件接口中的 `user.message` 一致；详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

**type** `string`  |  内容类型

`initial_events.content.type`

内容块类型。完整结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。可选值：`text`、`image`、`document`、`video`。

**type** `string`  |  事件类型

`initial_events.type`

事件类型，固定为 `user.message`。

**name** `string`  |  名称

Deployment 名称。

**resources** `object[]`  |  挂载资源

每次运行创建 Session 时使用的资源配置。

**type** `string`  |  资源类型

`resources.type`

资源类型。`file` 表示通过 Files API 上传并挂载到 Session 的文件；`memory_store` 表示挂载到 Session 的记忆库；`tos` 表示挂载到 Session 的 TOS 对象目录。

**access** `string`  |  访问权限

`resources.access`

每次运行创建的 Session 对该资源的访问权限。`read_only` 表示智能体只能读取资源；`read_write` 表示智能体可以读取和修改支持写入的资源。

**file_id** `string`  |  文件 ID

`resources.file_id`

当 *type* 为 `file` 时，表示要挂载到 Session 的文件 ID，通过 Files API 上传文件后获得。

**memory_store_id** `string`  |  记忆库 ID

`resources.memory_store_id`

当 *type* 为 `memory_store` 时，表示要挂载到 Session 的记忆库 ID。

**mount_path** `string`  |  挂载路径

`resources.mount_path`

该资源在每次运行创建的 Session 运行环境中的挂载路径。

**tos_bucket** `string`  |  TOS 存储桶

`resources.tos_bucket`

当 *type* 为 `tos` 时，表示待挂载目录所在的 TOS 存储桶名称。

**tos_key** `string`  |  TOS 目录前缀

`resources.tos_key`

当 *type* 为 `tos` 时，表示 TOS 中待挂载目录的对象前缀。前缀必须以 `/` 结尾。

**tos_region** `string`  |  TOS 地域

`resources.tos_region`

当 *type* 为 `tos` 时，表示源存储桶所在地域的 Region ID。

**status** `string`  |  运行状态

Deployment 的调度状态。`paused` 不接受定时触发，但仍允许手动运行；`archived_at` 有值时已归档，无论该字段取值如何都不再接受任何触发。取值：`active` / `paused`。

**tags** `object[]`  |  标签

Deployment 标签列表。

**key** `string`  |  标签键

`tags.key`

标签键，用于标识分类维度。

**value** `string`  |  标签值

`tags.value`

标签值，用于记录该分类维度的具体内容。仅标签键不能为空。

**type** `string`  |  对象类型

对象类型，固定为 `deployment`。

**updated_at** `string`  |  更新时间

Deployment 最近更新时间，采用 RFC 3339 格式。

**vault_ids** `string[]`  |  保管库 ID

每次运行创建 Session 时绑定的 Vault ID 列表。

**archived_at** `string`  |  归档时间

Deployment 归档时间，采用 RFC 3339 格式。未归档时不返回该字段。

**description** `string`  |  描述

Deployment 描述。未设置时不返回该字段。

**paused_reason** `object`  |  暂停原因

Deployment 暂停的原因。*status* 为 `active` 时不返回该字段。

**type** `string`  |  暂停类型

`paused_reason.type`

暂停原因类型。`manual` 表示调用暂停接口；`error` 表示 Run 遇到不可恢复错误后自动暂停。

**error** `object`  |  暂停错误

`paused_reason.error`

自动暂停时的错误信息。*type* 为 `manual` 时不返回该字段。

**message** `string`  |  错误信息

`paused_reason.error.message`

用于定位失败原因的可读信息。

**type** `string`  |  错误类型

`paused_reason.error.type`

错误分类。

**schedule** `object`  |  定时计划

定时触发计划。仅支持手动运行时不返回该字段。

**expression** `string`  |  Cron 表达式

`schedule.expression`

五段式 cron 表达式，格式为 `分钟 小时 日期 月份 星期`。例如 `0 9 * * 1-5` 表示在配置时区的工作日 09:00 触发；不支持秒、年份和 `@daily` 等快捷写法。

**timezone** `string`  |  时区

`schedule.timezone`

cron 表达式使用的 IANA 时区，例如 `Asia/Shanghai`、`UTC` 或 `America/New_York`。平台按该时区计算计划触发时间。

**type** `string`  |  计划类型

`schedule.type`

计划类型，固定为 `cron`。

**upcoming_runs_at** `string[]`  |  后续计划时间

`schedule.upcoming_runs_at`

接下来最多 5 个理论计划时间，采用 RFC 3339 格式，不包含调度抖动。Deployment 暂停时仍返回按当前计划计算的时间；归档后返回空数组。

**last_run_at** `string`  |  最近定时运行时间

`schedule.last_run_at`

最近一次定时 Run 的理论计划时间，采用 RFC 3339 格式。尚未定时触发时不返回该字段；手动 Run 不更新该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"},{\"label\":\"DEPLOYMENT_ID\",\"value\":\"DEPLOYMENT_ID\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"归档 Deployment\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\",\"DEPLOYMENT_ID\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X POST \\\"https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID/archive\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"type\\\": \\\"deployment\\\",\\n  \\\"id\\\": \\\"depl-20261020090000-a1b2c\\\",\\n  \\\"name\\\": \\\"工作日业务日报\\\",\\n  \\\"description\\\": \\\"汇总昨日业务数据并生成日报\\\",\\n  \\\"agent\\\": {\\n    \\\"type\\\": \\\"agent\\\",\\n    \\\"id\\\": \\\"agent-20261018090000-a1b2c\\\",\\n    \\\"version\\\": 3\\n  },\\n  \\\"environment_id\\\": \\\"env-20261018090500-d3e4f\\\",\\n  \\\"initial_events\\\": [\\n    {\\n      \\\"type\\\": \\\"user.message\\\",\\n      \\\"content\\\": [\\n        {\\n          \\\"type\\\": \\\"text\\\",\\n          \\\"text\\\": \\\"分析昨日业务数据，生成日报并列出异常指标。\\\"\\n        }\\n      ]\\n    }\\n  ],\\n  \\\"schedule\\\": {\\n    \\\"type\\\": \\\"cron\\\",\\n    \\\"expression\\\": \\\"0 9 * * 1-5\\\",\\n    \\\"timezone\\\": \\\"Asia/Shanghai\\\",\\n    \\\"upcoming_runs_at\\\": []\\n  },\\n  \\\"status\\\": \\\"active\\\",\\n  \\\"resources\\\": [],\\n  \\\"vault_ids\\\": [],\\n  \\\"tags\\\": [\\n    {\\n      \\\"key\\\": \\\"business\\\",\\n      \\\"value\\\": \\\"daily-report\\\"\\n    }\\n  ],\\n  \\\"created_at\\\": \\\"2026-10-20T01:00:00Z\\\",\\n  \\\"updated_at\\\": \\\"2026-10-20T01:25:00Z\\\",\\n  \\\"archived_at\\\": \\\"2026-10-20T01:25:00Z\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"phl8eN4T\"}],\"key\":\"gJqhEP59\"}]}"} />);
```

---

<a id="doc-2781361"></a>

## Deployments / 立即运行 Deployment

> 来源：[https://docs.volcengine.com/docs/82379/2781361?lang=zh](https://docs.volcengine.com/docs/82379/2781361?lang=zh)

`POST https://ark.cn-beijing.volces.com/api/v3/deployments/{deployment_id}/run`

立即执行一次任务，无需等待定时计划。接口会等待 Session 创建完成、初始事件受理完成，并写入本次 Run 的最终启动结果。

成功响应只表示 Session 和初始事件已经受理，不表示模型、工具或 Agent 任务执行成功。Deployment 暂停时仍可手动运行；归档后不能运行。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**deployment_id** `string` `必选`  |  Deployment ID

要立即运行的 Deployment ID。

## 响应参数

**agent** `object`  |  Agent 引用

本次 Run 受理时固定的 Agent 和版本。

**id** `string`  |  Agent ID

`agent.id`

Deployment 使用的 Agent ID。

**type** `string`  |  对象类型

`agent.type`

Agent 引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`agent.version`

Deployment 固定使用的 Agent 版本号。

**created_at** `string`  |  创建时间

Run 记录创建时间，采用 RFC 3339 格式。

**deployment_id** `string`  |  Deployment ID

触发本次 Run 的 Deployment ID。

**id** `string`  |  Run ID

Deployment Run 的唯一标识符，以 `drun-` 开头，形如 `drun-<14位时间戳>-<10位随机字符>`。

**trigger_context** `object`  |  触发信息

本次 Run 的触发方式和计划执行时间。

**type** `string`  |  触发方式

`trigger_context.type`

Run 的触发方式：`manual` 表示通过立即运行接口手动触发；`schedule` 表示由定时计划自动触发。

**scheduled_at** `string`  |  计划执行时间

`trigger_context.scheduled_at`

定时 Run 按计划应开始执行的时间，采用 RFC 3339 格式，不包含实际调度产生的延迟。手动触发的 Run 不返回该字段。

**type** `string`  |  对象类型

对象类型，固定为 `deployment_run`。

**error** `object`  |  失败信息

Run 启动失败时返回的错误信息。Run 成功或尚未结束时不返回该字段。

**message** `string`  |  错误信息

`error.message`

用于定位失败原因的可读信息。

**type** `string`  |  错误类型

`error.type`

错误分类。

**session_id** `string`  |  Session ID

Session 和初始事件均受理成功时返回的 Session ID。Run 失败或尚未结束时不返回该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"},{\"label\":\"DEPLOYMENT_ID\",\"value\":\"DEPLOYMENT_ID\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"立即运行 Deployment\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\",\"DEPLOYMENT_ID\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body -X POST \\\"https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID/run\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"type\\\": \\\"deployment_run\\\",\\n  \\\"id\\\": \\\"drun-20261020093000-f6g7h\\\",\\n  \\\"deployment_id\\\": \\\"depl-20261020090000-a1b2c\\\",\\n  \\\"agent\\\": {\\n    \\\"type\\\": \\\"agent\\\",\\n    \\\"id\\\": \\\"agent-20261018090000-a1b2c\\\",\\n    \\\"version\\\": 3\\n  },\\n  \\\"created_at\\\": \\\"2026-10-20T01:30:00Z\\\",\\n  \\\"trigger_context\\\": {\\n    \\\"type\\\": \\\"manual\\\"\\n  },\\n  \\\"session_id\\\": \\\"sesn-20261020093000-j8k9l\\\"\\n}\",\"outputLanguage\":\"\",\"key\":\"9k0IBx6X\"}],\"key\":\"zSemNp0Z\"}]}"} />);
```

---

<a id="doc-2781362"></a>

## Deployments / 查询 Deployment Run 列表

> 来源：[https://docs.volcengine.com/docs/82379/2781362?lang=zh](https://docs.volcengine.com/docs/82379/2781362?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/deployment_runs`

查询全部 Deployment 的运行记录，用于跟踪定时任务每次触发的启动情况。

Run 记录只表示 Session 启动结果，不表示 Agent 任务的最终执行结果。列表按创建时间倒序排列。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Query 参数

> 在 URL Query String 中传入。

**created_at_gt** `string`  |  创建时间下界

只返回创建时间严格大于该值的 Run，采用 RFC 3339 格式。不能与 `created_at_gte` 同时使用。

**created_at_gte** `string`  |  创建时间下界

只返回创建时间大于或等于该值的 Run，采用 RFC 3339 格式。不能与 `created_at_gt` 同时使用。

**created_at_lt** `string`  |  创建时间上界

只返回创建时间严格小于该值的 Run，采用 RFC 3339 格式。不能与 `created_at_lte` 同时使用。

**created_at_lte** `string`  |  创建时间上界

只返回创建时间小于或等于该值的 Run，采用 RFC 3339 格式。不能与 `created_at_lt` 同时使用。

**deployment_id** `string`  |  Deployment ID

按 Deployment ID 精确筛选。

**has_error** `boolean`  |  是否失败

`true` 只返回启动失败的记录，`false` 只返回启动成功的记录；省略时返回全部记录。

**limit** `integer` `默认值 20`  |  每页数量

每页返回的最大记录数。

**取值范围**：`[1, 1000]`

**page** `string`  |  下一页标识

首次查询时省略；继续查询时，将上一页响应返回的 `next_page` 原样传入，不要解析、修改或自行生成。最后一页不再返回 `next_page`，此时停止翻页。

**trigger_type** `string`  |  触发方式

按触发方式筛选返回的 Run。可选值：`manual`、`schedule`。

## 响应参数

**data** `object[]`  |  Run 列表

当前页的 Deployment Run 对象列表。

**agent** `object`  |  Agent 引用

`data.agent`

本次 Run 受理时固定的 Agent 和版本。

**id** `string`  |  Agent ID

`data.agent.id`

Deployment 使用的 Agent ID。

**type** `string`  |  对象类型

`data.agent.type`

Agent 引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`data.agent.version`

Deployment 固定使用的 Agent 版本号。

**created_at** `string`  |  创建时间

`data.created_at`

Run 记录创建时间，采用 RFC 3339 格式。

**deployment_id** `string`  |  Deployment ID

`data.deployment_id`

触发本次 Run 的 Deployment ID。

**id** `string`  |  Run ID

`data.id`

Deployment Run 的唯一标识符，以 `drun-` 开头，形如 `drun-<14位时间戳>-<10位随机字符>`。

**trigger_context** `object`  |  触发信息

`data.trigger_context`

本次 Run 的触发方式和计划执行时间。

**type** `string`  |  触发方式

`data.trigger_context.type`

Run 的触发方式：`manual` 表示通过立即运行接口手动触发；`schedule` 表示由定时计划自动触发。

**scheduled_at** `string`  |  计划执行时间

`data.trigger_context.scheduled_at`

定时 Run 按计划应开始执行的时间，采用 RFC 3339 格式，不包含实际调度产生的延迟。手动触发的 Run 不返回该字段。

**type** `string`  |  对象类型

`data.type`

对象类型，固定为 `deployment_run`。

**error** `object`  |  失败信息

`data.error`

Run 启动失败时返回的错误信息。Run 成功或尚未结束时不返回该字段。

**message** `string`  |  错误信息

`data.error.message`

用于定位失败原因的可读信息。

**type** `string`  |  错误类型

`data.error.type`

错误分类。

**session_id** `string`  |  Session ID

`data.session_id`

Session 和初始事件均受理成功时返回的 Session ID。Run 失败或尚未结束时不返回该字段。

**next_page** `string`  |  下一页标识

还有更多结果时返回。继续查询时，将该值原样传入 `page`，不要解析、修改或自行生成；最后一页不返回该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"},{\"label\":\"DEPLOYMENT_ID\",\"value\":\"DEPLOYMENT_ID\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询 Deployment Run 列表\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\",\"DEPLOYMENT_ID\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/deployment_runs?deployment_id=$DEPLOYMENT_ID&limit=2\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"data\\\": [\\n    {\\n      \\\"type\\\": \\\"deployment_run\\\",\\n      \\\"id\\\": \\\"drun-20261021090000-m1n2o\\\",\\n      \\\"deployment_id\\\": \\\"depl-20261020090000-a1b2c\\\",\\n      \\\"agent\\\": {\\n        \\\"type\\\": \\\"agent\\\",\\n        \\\"id\\\": \\\"agent-20261018090000-a1b2c\\\",\\n        \\\"version\\\": 3\\n      },\\n      \\\"created_at\\\": \\\"2026-10-21T01:00:05Z\\\",\\n      \\\"trigger_context\\\": {\\n        \\\"type\\\": \\\"schedule\\\",\\n        \\\"scheduled_at\\\": \\\"2026-10-21T01:00:00Z\\\"\\n      },\\n      \\\"error\\\": {\\n        \\\"type\\\": \\\"session_create_error\\\",\\n        \\\"message\\\": \\\"deployment run drun-20261021090000-m1n2o failed during session_create_error\\\"\\n      }\\n    },\\n    {\\n      \\\"type\\\": \\\"deployment_run\\\",\\n      \\\"id\\\": \\\"drun-20261020093000-f6g7h\\\",\\n      \\\"deployment_id\\\": \\\"depl-20261020090000-a1b2c\\\",\\n      \\\"agent\\\": {\\n        \\\"type\\\": \\\"agent\\\",\\n        \\\"id\\\": \\\"agent-20261018090000-a1b2c\\\",\\n        \\\"version\\\": 3\\n      },\\n      \\\"created_at\\\": \\\"2026-10-20T01:30:00Z\\\",\\n      \\\"trigger_context\\\": {\\n        \\\"type\\\": \\\"manual\\\"\\n      },\\n      \\\"session_id\\\": \\\"sesn-20261020093000-j8k9l\\\"\\n    }\\n  ]\\n}\",\"outputLanguage\":\"\",\"key\":\"vo4TDM37\"}],\"key\":\"UZcahIxI\"}]}"} />);
```

---

<a id="doc-2781363"></a>

## Deployments / 查询 Deployment Run 详情

> 来源：[https://docs.volcengine.com/docs/82379/2781363?lang=zh](https://docs.volcengine.com/docs/82379/2781363?lang=zh)

`GET https://ark.cn-beijing.volces.com/api/v3/deployment_runs/{deployment_run_id}`

查询某次 Deployment Run 的触发来源（手动/定时）和 Session 启动结果，用于确认定时任务是否按计划启动。

接口不返回 Session 中模型、工具或 Agent 任务的最终执行状态。Run 成功后，通过 `session_id` 查询 Session 和事件。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

* API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。

---

## 请求参数

### Path 参数

**deployment_run_id** `string` `必选`  |  Run ID

要查询的 Deployment Run ID。

## 响应参数

**agent** `object`  |  Agent 引用

本次 Run 受理时固定的 Agent 和版本。

**id** `string`  |  Agent ID

`agent.id`

Deployment 使用的 Agent ID。

**type** `string`  |  对象类型

`agent.type`

Agent 引用类型，固定为 `agent`。

**version** `integer`  |  Agent 版本

`agent.version`

Deployment 固定使用的 Agent 版本号。

**created_at** `string`  |  创建时间

Run 记录创建时间，采用 RFC 3339 格式。

**deployment_id** `string`  |  Deployment ID

触发本次 Run 的 Deployment ID。

**id** `string`  |  Run ID

Deployment Run 的唯一标识符，以 `drun-` 开头，形如 `drun-<14位时间戳>-<10位随机字符>`。

**trigger_context** `object`  |  触发信息

本次 Run 的触发方式和计划执行时间。

**type** `string`  |  触发方式

`trigger_context.type`

Run 的触发方式：`manual` 表示通过立即运行接口手动触发；`schedule` 表示由定时计划自动触发。

**scheduled_at** `string`  |  计划执行时间

`trigger_context.scheduled_at`

定时 Run 按计划应开始执行的时间，采用 RFC 3339 格式，不包含实际调度产生的延迟。手动触发的 Run 不返回该字段。

**type** `string`  |  对象类型

对象类型，固定为 `deployment_run`。

**error** `object`  |  失败信息

Run 启动失败时返回的错误信息。Run 成功或尚未结束时不返回该字段。

**message** `string`  |  错误信息

`error.message`

用于定位失败原因的可读信息。

**type** `string`  |  错误类型

`error.type`

错误分类。

**session_id** `string`  |  Session ID

Session 和初始事件均受理成功时返回的 Session ID。Run 失败或尚未结束时不返回该字段。

```mixin-react
return (<ApiSample data={"{\"config\":{\"inputName\":\"Request\",\"outputName\":\"Response\",\"envItems\":[{\"label\":\"ARK_API_KEY\",\"value\":\"ARK_API_KEY\"},{\"label\":\"DEPLOYMENT_RUN_ID\",\"value\":\"DEPLOYMENT_RUN_ID\"}]},\"type\":\"multiple\",\"data\":[{\"title\":\"查询 Deployment Run 详情\",\"children\":[{\"title\":\"cURL\",\"debug\":{\"openDebug\":false,\"debugParams\":{\"envs\":[\"ARK_API_KEY\",\"DEPLOYMENT_RUN_ID\"],\"value\":[1]}},\"inputCode\":\"curl -sS --fail-with-body \\\"https://ark.cn-beijing.volces.com/api/v3/deployment_runs/$DEPLOYMENT_RUN_ID\\\" \\\\\\n  -H \\\"Authorization: Bearer $ARK_API_KEY\\\"\",\"inputLanguage\":\"bash\",\"outputCode\":\"{\\n  \\\"type\\\": \\\"deployment_run\\\",\\n  \\\"id\\\": \\\"drun-20261021090000-m1n2o\\\",\\n  \\\"deployment_id\\\": \\\"depl-20261020090000-a1b2c\\\",\\n  \\\"agent\\\": {\\n    \\\"type\\\": \\\"agent\\\",\\n    \\\"id\\\": \\\"agent-20261018090000-a1b2c\\\",\\n    \\\"version\\\": 3\\n  },\\n  \\\"created_at\\\": \\\"2026-10-21T01:00:05Z\\\",\\n  \\\"trigger_context\\\": {\\n    \\\"type\\\": \\\"schedule\\\",\\n    \\\"scheduled_at\\\": \\\"2026-10-21T01:00:00Z\\\"\\n  },\\n  \\\"error\\\": {\\n    \\\"type\\\": \\\"session_create_error\\\",\\n    \\\"message\\\": \\\"deployment run drun-20261021090000-m1n2o failed during session_create_error\\\"\\n  }\\n}\",\"outputLanguage\":\"\",\"key\":\"perPGBII\"}],\"key\":\"KRtxOGLg\"}]}"} />);
```
