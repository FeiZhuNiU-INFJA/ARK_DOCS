# 音色注册

> 来源：[https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-voice-cloning-register?lang=zh](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-voice-cloning-register?lang=zh)
> 原文：[https://docs.volcengine.com/docs/zh/doubao-voice/seed-tts-3-0-voice-cloning-register.md](https://docs.volcengine.com/docs/zh/doubao-voice/seed-tts-3-0-voice-cloning-register.md)
> 本地快照由 `scripts/sync_seed_docs.py` 生成；正文保留官方原文，仅修正网页相对链接。

上传语音样本，训练用于语音合成的复刻音色。训练完成后，可以用该音色合成与录音不同的受支持语种。

POST`https://voice.cn-beijing.volces.com/api/v3/tts/voice_clone`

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

* **使用已有音色 ID**时，填写账号下的唯一音色 ID。

* **使用自定义名称**时，填写固定值 `custom_speaker_id`，并在同名字段中填写实际名称。

---

**custom_speaker_id** `string`

可选，仅后付费音色支持。`speaker_id` 传 `custom_speaker_id` 时，本字段填写实际 ID，例如 `StudioVoice_01`。

新 ID 须在同一账号内唯一，且不能与官方音色重名。在[正则表达式验证网站](https://regex101.com/?flavor=python)中匹配以下正则，即符合命名格式。

```text
(?x)\A
(?![a-z]{2}_)
(?!(?i:BV|(?:s|icl|mix|dit|wvae|moon|mercury|venus|earth|mars|
             jupiter|saturn|uranus|neptune|pluto|umm)_))
(?!.*_(?i:bigtts|bigtts_cc|tob|cs_tob|streaming)\Z)
[A-Za-z][A-Za-z0-9_-]{6,254}[A-Za-z0-9]\Z
```

**首次调用合成接口会激活自定义音色并收取音色槽位费**，请先确认试听效果。计费与开通方式见[声音复刻下单及使用指南](https://docs.volcengine.com/docs/doubao-voice/sound-replication-ord-erin-gand-usage-guide)。

---

**audio** `object` 必选

录音时长为 10–60 秒，文件大小不超过 10 MB。`pcm` 仅支持 24 kHz 单声道。

**data** `string` 必选

对原始音频字节进行 Base64 编码后的字符串。

**format** `string`

可选值为 `wav`、`mp3`、`ogg`、`m4a`、`aac`、`pcm`。上传 `pcm` 或 `m4a` 时必须填写，其他格式建议填写音频的实际格式。

---

**language** `integer`

默认 `0`（中文）。可选编号见[语种列表](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-language-support)的复刻 `language` 列。

* **录音和试听文本**使用所选语种。

* **启用韵律美化**时，须按录音实际语种填写编号，否则可能改变口音。

---

**extra_params** `object`

可选。复刻、试听及音频处理配置。

**prompt_text** `string`

音源音频对应的转写文本，应与音频内容一致。是否必传见[语种列表](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-language-support)的 `prompt_text` 列：标为“必传”的语种必须提供，其余语种可选。

**prosody_boost** `boolean`

默认 `false`，可选 `true`（开启韵律美化）或 `false`（关闭）。`prompt_text` 必传的语种不支持韵律美化。支持范围见[语种列表](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-language-support)的“`prosody_boost`”列。开启时必须按语种列表准确填写音源语种对应的 `language`，否则可能导致口音变化。

**demo_text** `string`

可选。试听文本，长度 4–300 个字符，与 `language` 指定的语种一致。文本越长，注册耗时越长。

**enable_audio_denoise** `boolean`

默认 `false`，可选 `true` 或 `false`。开启降噪可能影响声音细节；样本噪声较大时可开启，音质较好时建议关闭。

**disable_volume_normalization** `boolean`

默认 `false`，可选 `false`（启用音量归一化）或 `true`（关闭）。启用时合成音量较为一致，关闭时音量更接近样本。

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

音色语种，枚举值与请求中的 `language` 一致。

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
