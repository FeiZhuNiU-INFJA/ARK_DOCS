# MA

> 看接入流程，读[使用指南](火山方舟_ManagedAgents_docs.md)；查接口参数、响应和示例，读 [API 参考](ManagedAgents_API参考.md)。

2026-12-29 核对：使用指南 56 页，API 参考 9 组 142 页。API 文档明确了沙箱暂停只保留磁盘、恢复不续跑原进程，并补充豆包 AI 额度直连计费的邀测条件。[飞书 Channel SDK](lark_channel_sdk_docs.md) 11 页，飞书卡片正文 92 页，BYOK 飞书原文仍为版本 680。

2026-12-21 记录：使用指南共 56 页。新增[渠道选型](火山方舟_ManagedAgents_docs.md#doc-2886118)、[托管发布到飞书](火山方舟_ManagedAgents_docs.md#doc-2886119)、[飞书 Channel SDK 集成](火山方舟_ManagedAgents_docs.md#doc-2886121)、[豆包工作伙伴接入](火山方舟_ManagedAgents_docs.md#doc-2886120)及[计费与用量](火山方舟_ManagedAgents_docs.md#doc-2886109)。API 参考共 9 组 141 页，创建 Agent 接口增加 `codex` 和 `deepseek-harness` 运行时说明。Channel SDK 仍为 11 页，BYOK 原文仍为版本 680。

**沙箱调用有两处要区分。** 创建独立快照时，传 `environment_id` 从环境构建，或传 `sandbox_instance_id` 保存现有实例，两者选一。创建 Session 并绑定独立实例时，`resources` 可传 `file`、`memory_store`；TOS 目录要在创建实例时通过 `config_overrides.mounts` 挂载。升级已绑定的 Session 时，传 `sandbox` 仍不能同时传 `resources`。

| 文档 | 内容 |
| --- | --- |
| [Managed Agents 官方文档合集](火山方舟_ManagedAgents_docs.md) | 官方参数、配置与运行流程 |
| [Managed Agents API 参考](ManagedAgents_API参考.md) | 按资源组查接口；包含沙箱实例、会话事件、凭证管理等子目录 |
| [Managed Agents 交互式架构全景](managed-agents-architecture-atlas.html) | 组件关系、权限门禁、运行与生命周期 |
| [BYOK 模型接入指南（对客版）](火山%20Managed%20Agent%20BYOK%20模型接入指南（对客版）.md) | 自有模型接入 MA |
| [飞书 Channel SDK 官方文档合集](lark_channel_sdk_docs.md) | MA 与飞书 Channel 的连接 |
| [飞书 Bot 权限说明](feishu_bot_permissions.md) | OpenAPI scope 与权限错误码 |
| [飞书卡片标签速查](feishu_card_tags.md) | 卡片组件、嵌套标签、富文本标签及 1.0 迁移 |
| [飞书卡片官方文档全集](feishu_cards/README.md) | 按官网栏目查阅各页 Markdown 正文 |

2026-12-04 单独核对 API 参考：Agents 7 页、Environments 31 页、Sessions 22 页、Webhooks 12 页、Vaults 10 页、Memory Stores 11 页、Dreams 4 页、Skills 12 页、Deployments 10 页，共 119 页。运行 `python3 scripts/sync_ma_docs.py --api-reference` 会重新读取官方目录，包括后来新增的分组和页面。

12 月 2 日指南更新重点：自定义 Skill 新版本接口、Agent 挂载 Skill 的前置步骤、单个预置环境模板响应中的顶层
`config`，以及快速入门的 API 地址与链接。BYOK 飞书原文仍为版本 388，接入规则保持一致；
飞书权限与事件说明已按现行原文复核。

更新已有自定义 Skill 时，调用
[创建新版本的技能](https://ark.volcengine.com/region:cn-beijing/docs/create-skill-version-api)
（`POST /api/v3/skills/{skill_id}/versions`），保存返回的 `version`，
再在 Agent 的 `skills` 中指定需要使用的版本。

预置模板 ID（如 `env_preset_code-runner`）可用于 Session 的 `environment_id`；
`config.template_id` 仍只表示 `base` / `browser` 镜像类别。构建静态快照有效期为最后使用时间
加 120 小时，动态快照为创建后 24 小时。独立沙箱由业务方管理，Session 归档或删除不会删除它。

工具默认值需按创建入口核对：[创建会话 API](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api)
与「启动 Session」页将内联 Agent 的默认工具集列为 `agent_toolset_20260701`，并说明
`tools: []` 不启用工具；「Tools」页则说明主 Agent 缺少基础工具集时会回退启用全部基础工具。
这两处官方说明目前存在口径差异。需要限制工具时，显式配置
`agent_toolset_20260916` 的 `default_config.enabled: false`，逐项启用必要工具并核对创建响应。

更新命令与维护方式见 [通用文档同步说明](../README.md#同步官方文档)。

[返回文档索引](../README.md)
