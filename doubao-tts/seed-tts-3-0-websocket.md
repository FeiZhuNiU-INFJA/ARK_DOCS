# 双向流式语音合成（WebSocket）

> 来源：[https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-websocket?lang=zh](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-websocket?lang=zh)
> 原文：[https://docs.volcengine.com/docs/zh/doubao-voice/seed-tts-3-0-websocket.md](https://docs.volcengine.com/docs/zh/doubao-voice/seed-tts-3-0-websocket.md)
> 本地快照由 `scripts/sync_seed_docs.py` 生成；正文保留官方原文，仅修正网页相对链接。

通过同一条 WebSocket 持续发送增量文本并接收音频，支持批次提交和打断。

WSS `wss://voice.cn-beijing.volces.com/api/v3/text-to-speech/{voice_id}/streaming-input`

## 握手请求头

---

**X\-Api\-Key** `string` 必选

填写在控制台获取的[API Key](https://console.volcengine.com/speech/new/setting/apikeys?projectName=default)。

---

**X\-Request\-Id** `string`

可选。客户端请求标识，使用随机 UUID，便于排查。

## 路径参数

---

**voice_id** `string` 必选

账号有权使用的音色 ID。构造 URL 时将其编码为单个路径段。

> **注意**

> 仅支持语音合成大模型 3.0 音色，不支持 2.0 和 1.0 音色。可用音色详见[音色列表](https://docs.volcengine.com/docs/doubao-voice/voice-list-3-0-1)。

## 客户端事件

---

**init** `event`

连接建立后首先发送 `init` 事件配置合成参数，随后通过 `text` 事件的 `content` 字段发送待合成文本。

**event** `string` 必选

固定为 `init`。

**session_id** `string`

可选，默认不设置。段落或多轮对话标识，用于关联同一上下文中的多次串行语音合成请求。建议为一段对话生成唯一 UUID，并在该对话的各次请求中传入相同值。独立对话使用不同值。服务端保留的历史上下文受轮数和超时时间限制。

**model_id** `string`

默认 `doubao-seed-tts-3.0`。模型须与音色及账号开通能力匹配。

**language_code** `string`

指定语音合成使用的语种或方言，默认值为 `auto`。建议显式指定对应代码；传入方言代码可指定合成方言，例如 `zh-CN-x-sichuan `表示四川话。支持的语种和方言代码详见[语种列表](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-language-support)。

**output_format** `object`

音频输出格式、采样率和码率。

**format** `string`

默认 `mp3`，可选 `mp3`、`pcm`、`ogg_opus`。

**sample_rate** `integer`

* **`mp3`** ** 和 ** **`pcm`** 默认 `24000` Hz，可选 `8000`、`16000`、`22050`、`24000`、`32000`、`44100`、`48000` Hz。

* **`ogg_opus`** 固定为 `48000` Hz。

传入 `output_format` 时，建议显式填写采样率。

**bit_rate** `integer`

* **`mp3`** ** 和 ** **`ogg_opus`** 默认 `64000` bps，可选 `64000` 或 `160000` bps。`mp3` 采样率为 `8000` Hz 时，码率只能为 `64000` bps。

* **`pcm`** 省略此字段。

**voice_settings** `object`

默认 `null`。可通过此对象配置语音的表达效果。

**speed** `number`

默认 `1.0`，取值范围 `0.5–2.0`。控制语速倍率。

**volume** `number`

默认 `1.0`，取值范围 `0.5–2.0`。控制音量倍率。

**pitch** `integer`

默认 `0`，取值范围 `-12–12`。控制音高偏移。

**instructions** `string[]`

默认 `[]`。可传入表达指令数组，例如 `["温柔自然"]`。

**similarity_boost** `boolean`

声音相似度增强，默认值为`false`，开启后可增强合成音频与复刻时上传的参考音频之间的相似度，使合成语音更贴近原说话人的声音特征。

> **说明**

* > 仅复刻音色支持使用该参数。

* > 对声音还原度有较高要求时，建议开启。

**dialect_boost** `boolean`

默认 `false`，可选 `true` 或 `false`。依据 `instructions[0]` 中的指令增强方言表现。

**enable_subtitle** `boolean`

默认 `false`。在 `init` 中设置为 `true`，服务端通过同一条连接上的 `alignment` 事件返回字词级字幕时间戳。支持范围见[语种列表](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-language-support)。

**pronunciation_dictionary** `object`

默认 `null`。通过 `tone` 配置发音规则，可指定词语的发音或在合成前替换文本。

**tone** `string[]`

每条规则用 `/` 分隔原词和修正内容。

* **发音修正**使用 `原词/(拼音音节)`。每个音节分别放在括号中，例如 `北京/(bei3)(jing1)`。

* **文本转写**使用 `原词/目标文本`。例如 `omg/oh my god` 会先将 `omg` 替换为 `oh my god`，再合成语音。

**watermark** `object`

默认不添加水印。可通过此对象配置水印。

**aigc_watermark** `boolean`

默认 `false`，可选 `true` 或 `false`。开启后在合成结尾增加音频节奏标识。

**aigc_metadata** `object`

可选。隐式水印配置。

**enable** `boolean`

默认 `false`，可选 `true`（启用隐式水印）或 `false`（关闭）。

**content_producer** `string`

合成服务提供者的名称或编码。

**produce_id** `string`

内容制作编号。

**content_propagator** `string`

内容传播服务提供者的名称或编码。

**propagate_id** `string`

内容传播编号。

**text_normalization** `boolean`

默认 `true`，可选 `true`（开启）或 `false`（关闭）。文本归一化用于处理数字、日期等内容。

**enable_markdown_filter** `boolean`

默认 `false`，可选 `true` 或 `false`。开启后解析输入文本中的 Markdown 格式。

> **说明**

> 如需朗读 LaTeX 文本，需将 `enable_markdown_filter` 设置为 `true`。

**enable_inline_tag** `boolean`

默认` true`，可选` true` 或 `false`，控制是否解析文本中的语音标签。

* `true`：识别 [happy]、[laughs] 等标签，用于控制语音情绪或插入笑声、叹息等效果。详细请参考：[音频情感标签（Inline Tag）最佳实践](https://docs.volcengine.com/docs/doubao-voice/audio-emotion-tag-inline-best-practices?lang=zh)

* `false`：关闭语音标签解析。如果输入文本包含 [链接文字](链接地址) 形式的 Markdown 超链接，可关闭此参数，避免链接文字被当作语音标签处理。

**max_length_to_filter_parenthesis** `integer`

指定过滤括号内文本的长度，单位为字符，默认为0（即不过滤），推荐取值范围0~100。

> **说明**

* > 该参数用于过滤文本中括号内的注释、补充说明等无需朗读的内容。

* > 当括号内文本字符数超过设定值时，该括号的过滤功能将失效，括号内内容会被正常朗读。若存在较长的括号文本需要过滤，建议客户端在送入合成前自行完成前置过滤，以避免过滤失效及不必要的时延。

---

**text** `event`

发送一段增量文本。

**event** `string` 必选

固定为 `text`。

**content** `string` 必选

非空文本，字段名为 `content`。支持在文本中直接嵌入[音频情感标签（Inline Tag）](https://docs.volcengine.com/docs/doubao-voice/audio-emotion-tag-inline-best-practices)。

---

**flush** `event`

可选。需要分批合成并继续在同一会话发送文本时，用此事件提交当前批次。

**event** `string` 必选

固定为 `flush`。

---

**interrupt** `event`

打断正在合成的音频。业务侧负责丢弃尚未播放的缓存；打断后的同会话可用事件仍待确认。

**event** `string` 必选

固定为 `interrupt`。

---

**close** `event`

全部文本发送完毕后，发送一次 `close` 提交剩余文本并结束输入。继续接收服务端事件，直到收到结束原因为 `TTS_STREAM_FINAL_REASON_CLOSED` 的 `final`。

**event** `string` 必选

固定为 `close`。

## 响应

握手成功时返回 `101 Switching Protocols`。此后服务端在 WebSocket 文本消息中返回 JSON，用顶层字段 `event` 区分事件类型。

### 服务端事件

---

**ready** `event`

会话已就绪。此时可以发送增量文本。

**event** `string`

固定为 `ready`。

**session_id** `string`

本次合成的会话标识。

---

**audio** `event`

返回一个音频片段。

**event** `string`

固定为 `audio`。

**audio** `string`

Base64 编码的音频片段。逐个解码后，按接收顺序拼接音频字节。

---

**alignment** `event`

当 `enable_subtitle` 为 `true` 且当前语种支持字幕时间戳时，服务端通过此事件返回一段文本及其字词级字幕时间戳。

**event** `string`

固定为 `alignment`。

**text** `string`

本段完整文本。

**words** `object[]`

字词对齐列表。每个元素描述一个字词及其在音频中的起止时间。

**word** `string`

该时间段对应的文本。

**startTime** `number`

起始时间，单位为秒。

**endTime** `number`

结束时间，单位为秒。

**phonemes** `array`

音素对齐列表，可为空数组。

---

**final** `event`

标记当前批次或会话结束。

**event** `string`

固定为 `final`。

**is_final** `boolean`

结束事件中为 `true`。

**reason** `string`

`TTS_STREAM_FINAL_REASON_FLUSHED` 表示服务端已返回通过 `flush` 提交的这批文本的全部音频片段。`TTS_STREAM_FINAL_REASON_CLOSED` 表示会话已结束。

---

**error** `event`

返回错误信息。详见[同步语音合成错误码](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-errors)。

**event** `string`

固定为 `error`。

**error** `object`

本次错误的类型、原因和排查标识。

**type** `string`

错误类别，例如 `validation_error`。

**code** `string`

错误码，供客户端判断如何处理。

**message** `string`

可读的错误信息。

**param** `string | null`

引发错误的字段路径，可能为空。

**request_id** `string`

请求标识，用于关联本次请求。

## 交互顺序

1. **初始化会话**。建立连接并发送 `init`，等待服务端返回 `ready`。

2. **提交第一批文本**。发送一条或多条 `text` 消息，再发送 `flush`。继续接收 `audio`，收到 `reason` 为 `TTS_STREAM_FINAL_REASON_FLUSHED` 的 `final` 时，本批音频已收齐。

3. **结束输入**。在同一条连接上发送第二段 `text`，随后直接发送 `close`。

4. **接收剩余结果**。继续接收音频和已启用的字幕时间戳，直到收到 `reason` 为 `TTS_STREAM_FINAL_REASON_CLOSED` 的 `final`。输出为 MP3 时，每批音频都有独立的文件头，应分别保存。

## 接收字幕时间戳

* **开启字幕时间戳**时，在 `init` 中设置 `"enable_subtitle": true`，并选择支持该功能的[语种](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-language-support)。

* **接收字幕时间戳**时，同一批次的 `alignment` 事件可能晚于 `reason` 为 `TTS_STREAM_FINAL_REASON_FLUSHED` 的 `final`。发送 `close` 后，继续接收音频和字幕时间戳，直到收到 `reason` 为 `TTS_STREAM_FINAL_REASON_CLOSED` 的 `final`。**接收字幕时间戳**时，同一批次的 `alignment` 事件可能晚于 `reason` 为 `TTS_STREAM_FINAL_REASON_FLUSHED` 的 `final`。发送 `close` 后，继续接收音频和字幕时间戳，直到收到 `reason` 为 `TTS_STREAM_FINAL_REASON_CLOSED` 的 `final`。
