# 豆包语音合成 3.0

> **用指定音色朗读讲稿，输出音频和可选的字幕时间戳。** [Agent 操作入口](skill.md)

最近核对：2026-12-28。产品音色列表、单向 HTTP 和双向 WebSocket 接口说明有更新；其余 10 份语音合成快照无变化。

| 要做什么 | 文档 |
| --- | --- |
| 确认接入方式、鉴权与计费 | [3.0 概述](seed-tts-3-0-intro.md) |
| 选择音色、确认语种和字幕支持范围 | [公开预置音色与 voice_id](seed-tts-3-0-voice-list.md) · [产品音色列表](voice-list-3-0-1.md) · [语种与字幕支持](seed-tts-3-0-language-support.md) |
| 给完整讲稿配音、生成字幕 | [单向流式合成（HTTP）](seed-tts-3-0-http-streaming.md) |
| 增量发送文本、实时播放 | [双向流式合成（WebSocket）](seed-tts-3-0-websocket.md) |
| 控制情绪、笑声、叹息 | [情感标签与接口支持范围](audio-emotion-tag-inline-best-practices.md) |
| 排查合成失败 | [语音合成错误码](seed-tts-3-0-errors.md) |
| 用录音复刻声音并查询训练状态 | [音色注册](seed-tts-3-0-voice-cloning-register.md) · [音色查询](seed-tts-3-0-voice-query.md) · [复刻错误码](seed-tts-3-0-voice-cloning-errors.md) |
| 用文字描述或角色图片设计音色 | [音色设计接口](seed-tts-3-0-voice-design-api.md) · [设计错误码](seed-tts-3-0-voice-design-errors.md) |

## 语音合成 3.0 接入

HTTP 的 `voice_settings.fidelity_boost` 默认 `true`，优先保障合成效果，可用 36 个情感标签；设为 `false` 优先缩短首包等待，可用 82 个。WebSocket 支持 36 个。两种接口的 `enable_inline_tag` 均默认 `true`；朗读含 Markdown 链接的文本时，可设为 `false`，避免把链接文字识别成情感标签。

- **地址和鉴权**：3.0 使用 `voice.cn-beijing.volces.com`。完整文本发到 `POST /api/v3/text-to-speech/{voice_id}/streaming`；增量文本使用 `WSS /api/v3/text-to-speech/{voice_id}/streaming-input`。两者都在请求头传 `X-Api-Key`，密钥取自[豆包语音控制台](https://console.volcengine.com/speech/new/setting/apikeys?projectName=default)。本地可用环境变量 `DOUBAO_VOICE_API_KEY` 保存。
- **模型和音色**：`model_id` 默认是 `doubao-seed-tts-3.0`。把账号有权使用的 **3.0 音色 ID** 放进 URL 的 `{voice_id}`。
- **字幕和音频**：HTTP 请求体顶层设置 `"enable_subtitle": true`；WebSocket 在 `init` 事件中设置。HTTP 响应按行解析 JSONL，WebSocket 按消息解析 JSON；从 `audio` 事件解码音频，从 `alignment` 事件读取字词时间戳。生成视频字幕前先确认目标语种支持时间戳。

## 同步

在仓库根目录执行以下命令即可刷新本页列出的全部官方原文，无需 API Key：

```bash
python3 scripts/sync_seed_docs.py --category doubao-tts
```

[同步来源清单](../sources.json) · [返回仓库索引](../README.md)
