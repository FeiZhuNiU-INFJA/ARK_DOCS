# 豆包音频生成 1.5

> **按提示词或参考素材创作对白、音效和配乐，也可拆分音轨或给视频翻配。** [Agent 操作入口](skill.md)

最近核对：2026-12-15，四份快照均无变化。先看[能力概述](audio-generation-1-5.md)选任务；构造请求时查 [API 参数表](generate-audio-api.md)，按需参考[调用示例](seed-audio-1-5.md)和[提示词指南](seed-audio-1-5-prompt-guide.md)。

国内方舟接口为 `POST https://ark.cn-beijing.volces.com/api/v3/contents/generations`，模型 ID 为 `doubao-seed-audio-1-5-261128`。使用 `Authorization: Bearer $ARK_API_KEY` 鉴权，用 `content` 数组提交提示词或参考素材，从 `content.audios[].url` 读取音频地址。

在仓库根目录执行 `python3 scripts/sync_seed_docs.py --category doubao-audio` 可刷新上述四份快照。

[同步来源清单](../sources.json) · [返回仓库索引](../README.md)
