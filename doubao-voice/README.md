# 豆包语音合成 3.0 与音频生成 1.5

> **按讲稿朗读用语音合成 3.0；按提示词创作对白、音效、配乐，或给视频翻配，用方舟 Seed Audio 1.5。**

最近核对：2026-12-09。下表链接均指向本地官方原文快照。

| 要做什么 | 文档 |
| --- | --- |
| 确认接入方式、鉴权与计费 | [3.0 概述](seed-tts-3-0-intro.md) |
| 选择音色、确认语种和字幕支持范围 | [3.0 音色列表](voice-list-3-0-1.md) · [语种列表](seed-tts-3-0-language-support.md) |
| 给完整讲稿配音、生成字幕 | [单向流式合成（HTTP）](seed-tts-3-0-http-streaming.md) |
| 增量发送文本、实时播放 | [双向流式合成（WebSocket）](seed-tts-3-0-websocket.md) |
| 控制情绪、笑声、叹息 | [情感标签与接口支持范围](audio-emotion-tag-inline-best-practices.md) |
| 排查合成失败 | [语音合成错误码](seed-tts-3-0-errors.md) |
| 用录音复刻声音并查询训练状态 | [音色注册](seed-tts-3-0-voice-cloning-register.md) · [音色查询](seed-tts-3-0-voice-query.md) · [复刻错误码](seed-tts-3-0-voice-cloning-errors.md) |
| 用文字描述或角色图片设计音色 | [音色设计接口](seed-tts-3-0-voice-design-api.md) · [设计错误码](seed-tts-3-0-voice-design-errors.md) |
| 按提示词或参考素材生成音频、分轨、给视频翻配 | [音频生成 1.5 概述](audio-generation-1-5.md) · [API 参考](generate-audio-api.md) · [教程](seed-audio-1-5.md) · [提示词指南](seed-audio-1-5-prompt-guide.md) |

## 语音合成 3.0 接入

HTTP 的 `voice_settings.fidelity_boost` 默认 `true`，优先保障合成效果；设为 `false` 优先缩短首包等待。情感标签指南列出的 HTTP 可用标签分别为 37 个和 82 个。HTTP 与 WebSocket 的 `enable_inline_tag` 均默认 `true`；朗读含 Markdown 链接的文本时，可设为 `false`，避免把链接文字识别成情感标签。

- **地址和鉴权**：3.0 使用 `voice.cn-beijing.volces.com`。完整文本发到 `POST /api/v3/text-to-speech/{voice_id}/streaming`；增量文本使用 `WSS /api/v3/text-to-speech/{voice_id}/streaming-input`。两者都在请求头传 `X-Api-Key`，密钥取自[豆包语音控制台](https://console.volcengine.com/speech/new/setting/apikeys?projectName=default)。本地可用环境变量 `DOUBAO_VOICE_API_KEY` 保存。
- **模型和音色**：`model_id` 默认是 `doubao-seed-tts-3.0`。把账号有权使用的 **3.0 音色 ID** 放进 URL 的 `{voice_id}`。
- **字幕和音频**：HTTP 请求体顶层设置 `"enable_subtitle": true`；WebSocket 在 `init` 事件中设置。HTTP 响应按行解析 JSONL，WebSocket 按消息解析 JSON；从 `audio` 事件解码音频，从 `alignment` 事件读取字词时间戳。生成视频字幕前先确认目标语种支持时间戳。

## 音频生成 1.5 接入

Seed Audio 1.5 使用方舟接口 `POST https://ark.cn-beijing.volces.com/api/v3/contents/generations`，模型 ID 为 `doubao-seed-audio-1-5-261128`，鉴权使用 `Authorization: Bearer $ARK_API_KEY`。用 `content` 数组提交提示词或参考素材，从 `content.audios[].url` 读取生成的音频地址。

## 同步

在仓库根目录执行以下命令即可刷新本页列出的全部官方原文，无需 API Key：

```bash
python3 scripts/sync_seed_docs.py --category doubao-voice
```

[同步来源清单](../sources.json) · [返回仓库索引](../README.md)
