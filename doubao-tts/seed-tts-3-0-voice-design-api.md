# 音色设计

> 来源：[https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-voice-design-api?lang=zh](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-voice-design-api?lang=zh)
> 原文：[https://docs.volcengine.com/docs/zh/doubao-voice/seed-tts-3-0-voice-design-api.md](https://docs.volcengine.com/docs/zh/doubao-voice/seed-tts-3-0-voice-design-api.md)
> 本地快照由 `scripts/sync_seed_docs.py` 生成；正文保留官方原文，仅修正网页相对链接。

通过文字描述或角色图片设计音色，并生成试听音频。请求使用账号下的音色 ID，返回设计状态和剩余可设计次数。

POST `https://voice.cn-beijing.volces.com/api/v3/tts/voice_design`

## 请求头

---

**Content\-Type** `string` 必选

固定为 `application/json`。

---

**X\-Api\-Key** `string` 必选

填写在控制台获取的[API Key](https://console.volcengine.com/speech/new/setting/apikeys?projectName=default)。

---

**X\-Api\-Request\-Id** `string` 必选

客户端生成的随机 UUID，用于标识本次请求。

## 请求体

---

**speaker_id** `string` 必选

以 `S_` 开头的预付费音色 ID，须为账号下已购买、且仍有可设计次数的唯一音色 ID。

---

**text** `string` 必选

用于生成试听音频的文本，最多 300 字。

---

**prompt** `object` 必选

至少提供一种音色提示。

* **文本提示**填入 `text_prompt`，用于描述想要的音色。

* **图片提示**填入 `image_prompt`。同时提供文本和图片时，图片提示优先。

**text_prompt** `string`

可选。描述音色的文本提示，最多 200 字。例如“女性，语速中等偏快，语调低沉有力”。

**image_prompt** `object`

可选。角色图片大小不超过 10 MB，选一种方式提供。

* **图片链接**填入 `image_url`。

* **Base64 数据**填入 `image_bytes`。若同时填写两个字段，优先使用此字段。

**image_url** `string`

可选。服务端可下载的图片 URL。

**image_bytes** `string`

可选。对原始图片字节进行 Base64 编码后的字符串。

---

**language** `integer`

默认 `0`，可选 `0`（中文）或 `1`（英语）。

## 响应头

---

**X\-Tt\-Logid** `string`

服务端日志 ID，排查问题时请保留。

## 响应体

---

**code** `integer`

可选。请求失败时 HTTP 状态码不为 `200`，本字段返回详细错误码，详见[音色设计错误码](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-voice-design-errors)。

---

**message** `string`

可选。请求失败时返回详细错误信息。

---

**available_training_times** `integer`

可选。该音色剩余的可设计次数。

---

**create_time** `integer`

可选。音色创建时间。

---

**language** `integer`

可选。音色语种，`0` 为中文，`1` 为英语。

---

**speaker_id** `string`

可选。唯一音色 ID。

---

**status** `integer`

可选。音色状态。`2` 或 `4` 时可调用语音合成接口；所用音色仍需与目标模型兼容。

* `0`：未找到（`NotFound`）。

* `2`：成功（`Success`）。

* `4`：已激活（`Active`）。

---

**demo_audio** `string`

可选。成功（`Success`）时返回试听音频 URL，有效期为 1 小时；需要保留时请及时下载。
