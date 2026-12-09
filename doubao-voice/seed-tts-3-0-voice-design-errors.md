# 音色设计错误码

> 来源：[https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-voice-design-errors?lang=zh](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-voice-design-errors?lang=zh)
> 原文：[https://docs.volcengine.com/docs/zh/doubao-voice/seed-tts-3-0-voice-design-errors.md](https://docs.volcengine.com/docs/zh/doubao-voice/seed-tts-3-0-voice-design-errors.md)
> 本地快照由 `scripts/sync_seed_docs.py` 生成；正文保留官方原文，仅修正网页相对链接。

* **定位错误**时，查看 HTTP 状态码和响应中的 `code`、`message`。错误码为 8 位数字，首位 `4` 表示客户端操作相关错误，首位 `5` 表示服务端错误。

* **反馈问题**时，提供响应头中的 `X-Tt-Logid`。

## 错误字段

---

**code** `integer`

可选。请求失败时 HTTP 状态码不为 `200`，本字段返回详细错误码。

---

**message** `string`

可选。请求失败时返回详细错误信息。

## 错误码

|**错误码 ** **`code`** |**错误信息 ** **`message`** |**原因** |**处理建议** |
|---|---|---|---|
|45001001 |请求参数有误 |参数缺失/格式不对/不符合约束 |按接口校验规则修正参数；补齐必填字段；检查枚举值 |
|45001123 |达到设计次数上限 |超过音色设计次数限制 |更换为还有设计次数的 speaker_id |
|55001308 |音色设计失败 |下游失败/超时/返回异常 |服务异常、可能需要重试 |
