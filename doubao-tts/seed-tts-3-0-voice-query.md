# 音色查询

> 来源：[https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-voice-query?lang=zh](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-voice-query?lang=zh)
> 原文：[https://docs.volcengine.com/docs/zh/doubao-voice/seed-tts-3-0-voice-query.md](https://docs.volcengine.com/docs/zh/doubao-voice/seed-tts-3-0-voice-query.md)
> 本地快照由 `scripts/sync_seed_docs.py` 生成；正文保留官方原文，仅修正网页相对链接。

根据音色 ID 查询训练状态、剩余复刻次数和试听音频。

POST `https://voice.cn-beijing.volces.com/api/v3/tts/get_voice`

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

* **按音色 ID 查询**时，填写账号下的唯一音色 ID。

* **按自定义名称查询**时，填写固定值 `custom_speaker_id`，并在同名字段中填写注册时使用的自定义名称。

---

**custom_speaker_id** `string`

可选。仅后付费音色支持，填写创建时使用的自定义名称；同时将 `speaker_id` 设为固定值 `custom_speaker_id`。

## 响应头

---

**X\-Tt\-Logid** `string`

服务端日志 ID，排查问题时请保留。

## 响应体

---

**code** `integer`

请求状态码。失败时 HTTP 状态码不为 `200`，详见[声音复刻错误码](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-voice-cloning-errors)。

---

**message** `string`

请求状态说明，失败时包含失败原因。

---

**available_training_times** `integer`

该音色剩余的复刻次数。

---

**create_time** `integer`

音色创建时间戳，单位为毫秒。

---

**language** `integer`

音色语种，整数值映射见[语种列表](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-language-support)。

---

**speaker_id** `string`

唯一音色 ID。

---

**status** `integer`

音色训练状态。`2` 或 `4` 时可调用语音合成接口。

* `0`：未找到（`NotFound`）。

* `2`：训练成功（`Success`）。

* `4`：已激活（`Active`）。

---

**speaker_status** `object[]`

各模型的音色结果。

**model_type** `integer`

模型类型。语音合成大模型3.0 对应 `5`。

**demo_audio** `string`

训练成功（`Success`）时返回试听音频 URL，有效期为 1 小时；需要保留时请及时下载。
