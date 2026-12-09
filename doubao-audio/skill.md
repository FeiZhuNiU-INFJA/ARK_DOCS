---
name: audio
description: Create sound with Seed Audio. Use for 配乐、音效、创作对白、音频分轨 or 视频翻配. Use tts instead for verbatim narration of a script.
---

# Seed Audio 创作与分轨

确认平台。下例为国内火山方舟，需 `ARK_API_KEY`；海外先核对服务可用性，不要把凭证发到未确认的地址。国内推荐 `doubao-seed-audio-1-5-261128`，默认交付 WAV。

先选一种任务：纯文本创作、参考素材创作、音频分轨或视频翻配。纯文本用下面的 `request.json`；参考创作可以描述对白、环境声和音乐的时间关系。分轨传一段音频和分轨指令；翻配只传一个 `role=dubbing_video` 的视频，不附提示词。按 [API 参数表](generate-audio-api.md)选择相应角色、格式和字幕选项。

```json
{"model":"doubao-seed-audio-1-5-261128","content":[{"type":"text","text":"雨滴敲打屋檐，由疏到密，远处传来轻轻的雷声。无人声，无音乐。"}],"output_format":"wav"}
```

在本次任务的临时目录执行一次，响应直接包含产物：

```bash
curl -fsS https://ark.cn-beijing.volces.com/api/v3/contents/generations \
  -H "Authorization: Bearer ${ARK_API_KEY:?}" -H 'Content-Type: application/json' \
  --data-binary @request.json -o result.json
```

遍历 `content.audios[]`，从每项 `url` 下载文件（不传鉴权头），分轨时用序号和 `type` 区分。用户需要翻配视频或字幕时按响应中的相应产物 URL 一起保存。检查所需文件存在且非空再交付；不给用户一个空目录或只返回临时链接。音频下载链接有效期为 24 小时。请求失败时报告服务错误，不自动重复生成。
