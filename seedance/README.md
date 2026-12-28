# Seedance

> **选型（2026-12-28 核对）：** 新任务可直接接入 2.6 标准版或 Flash；如果需要先出 Draft 样片、再用样片任务 ID 生成正式视频，请选 2.5 标准版。2.6 两款均不支持这条流程。

| 2.6 接入 | 请求中的 `model` | 参考素材上限（图片 / 视频 / 音频） |
| --- | --- | --- |
| [标准版](seedance-2-6-model.md) | `doubao-seedance-2-6-261215` | 30 张 / 10 个 / 10 段 |
| [Flash](seedance-2-6-flash-model.md)（480p、720p、1080p） | `doubao-seedance-2-6-flash-261215` | 10 张 / 5 个 / 5 段 |

接入先看 [2.6 与 2.5 联合教程](seedance-2-5.md)，按文生视频、首尾帧、编辑或延长选择示例，再查[创建任务 API](create-video-generation-task-api.md) 的参数限制。标准版 2.6 和 2.5 的参考视频每段 2–30 秒、合计不超过 30 秒；编辑任务中作为待编辑对象的视频须为 4–30 秒。提示词模板仍见联合教程引用的 [2.5 提示词指南](seedance-2-5-prompt-guide.md)。

| 本地文档 | 官方来源 |
| --- | --- |
| [创建视频生成任务](create-video-generation-task-api.md) | [官方页面](https://docs.volcengine.com/docs/ark/create-video-generation-task-api) |
| [查询单个任务](get-video-generation-task-api.md) | [官方页面](https://docs.volcengine.com/docs/ark/get-video-generation-task-api) |
| [查询任务列表](list-video-generation-tasks-api.md) | [官方页面](https://docs.volcengine.com/docs/ark/list-video-generation-tasks-api) |
| [取消或删除任务](cancel-or-delete-video-generation-tasks-api.md) | [官方页面](https://docs.volcengine.com/docs/ark/cancel-or-delete-video-generation-tasks-api) |
| [Seedance 2.6 与 2.5 系列教程](seedance-2-5.md) | [官方页面](https://ark.volcengine.com/region:cn-beijing/docs/seedance-2-5-and-2-6) |
| [Seedance 2.6 模型卡](seedance-2-6-model.md) | [官方页面](https://ark.volcengine.com/region:cn-beijing/model/detail?Id=doubao-seedance-2-6) |
| [Seedance 2.6 Flash 模型卡](seedance-2-6-flash-model.md) | [官方页面](https://ark.volcengine.com/region:cn-beijing/model/detail?Id=doubao-seedance-2-6-flash) |
| [Seedance 2.5 系列提示词指南](seedance-2-5-prompt-guide.md) | [官方页面](https://console.volcengine.com/ark/region:cn-beijing/docs/seedance-2-5-prompt-guide) |

涵盖视频生成、参考素材、编辑与延长，以及提示词写法。

在 ARK_DOCS 仓库根目录更新：`python3 scripts/sync_seed_docs.py --category seedance`

[返回文档索引](../README.md)
