---
name: seedream
description: Generate and edit images with Seedream. Use for 文生图、参考图改图、透明背景图 or batches of still images. Do not use for video or 3D mesh output.
---

# Seedream 图片生成

先确认平台；下例是国内火山方舟。海外需核对平台地址和模型。使用环境变量 `ARK_API_KEY`，不打印密钥。向用户说明本次模型和尺寸；国内推荐 5.5、2K、PNG。

在独立临时目录准备 `request.json`，用用户的描述替换 `prompt`：

```json
{"model":"doubao-seedream-5-5-261028","prompt":"白色背景上的一盏红色台灯，产品摄影","size":"2K","output_format":"png","response_format":"url","stream":false}
```

编辑图片时加 `image`，传可访问的图片 URL，或按[图片 API](image-generation-api.md)把本地图片编码为 data URI。编辑提示写清要改什么、要保留什么。透明背景、组图、分层和 OCR 按 [5.5 教程](seedream-5-5.md)设置；不要假设每个任务只有一张图。

```bash
curl -fsS https://ark.cn-beijing.volces.com/api/v3/images/generations \
  -H "Authorization: Bearer ${ARK_API_KEY:?}" -H 'Content-Type: application/json' \
  --data-binary @request.json -o result.json
```

普通生图遍历 `data[]`：逐项检查 `error`，把成功项的 `url` 下载到目标目录，按序编号；下载时不带密钥。若指定 `b64_json`，逐项 Base64 解码。按实际图片格式命名，检查文件非空；部分成功时同时列出失败项。用户明确要求流式事件时按[流式协议](image-generation-streaming-responses.md)解析 SSE，不用普通 JSON 解析整个响应。
