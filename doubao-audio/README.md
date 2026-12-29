# 豆包音频生成 1.5

> **按提示词或参考素材创作对白、音效和配乐，也可拆分音轨或给视频翻配。** [Agent 操作入口](skill.md)

最近核对：2026-12-29。[调用示例](seed-audio-1-5.md)补充：体验中心可选择预置音色；使用自有音色须通过 Files API 注册。其余三份快照无变化。

国内方舟接口为 `POST https://ark.cn-beijing.volces.com/api/v3/contents/generations`，模型 ID 为 `doubao-seed-audio-1-5-261128`。使用 `Authorization: Bearer $ARK_API_KEY` 鉴权，用 `content` 数组提交提示词或参考素材，从 `content.audios[].url` 读取音频地址。

在仓库根目录执行 `python3 scripts/sync_seed_docs.py --category doubao-audio` 可刷新上述四份快照。

[同步来源清单](../sources.json) · [返回仓库索引](../README.md)
