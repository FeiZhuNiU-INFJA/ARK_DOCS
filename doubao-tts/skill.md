---
name: tts
description: Read a script aloud with Doubao TTS 3.0. Use for 逐字朗读、讲稿配音 or narration with word timestamps. Use audio for sound effects, music or video dubbing.
---

# 豆包语音合成

使用国内豆包语音服务前确认平台、账号有权使用的 **3.0 音色 ID** 和讲稿。用户只给了音色名称时，从[公开预置音色清单](seed-tts-3-0-voice-list.md)核对 `voice_id`；列入清单不代表当前账号已获授权。密钥从语音控制台取得，由环境变量 `DOUBAO_VOICE_API_KEY` 注入，不用方舟的 `ARK_API_KEY`。不要默选旧版音色或把密钥写入文件。

将完整讲稿存到 UTF-8 文件，用[合成脚本](scripts/speak.py)生成音频。`SKILL_DIR` 指向本 `skill.md` 所在目录，`VOICE_ID` 填用户选择的音色。输出选用尚不存在的路径：

```bash
python3 "$SKILL_DIR/scripts/speak.py" --voice "$VOICE_ID" --text-file script.txt --out narration.mp3
```

说明默认模型为 `doubao-seed-tts-3.0`，输出 MP3。需要时间戳时加 `--alignment words.jsonl`，先核对[语种支持](seed-tts-3-0-language-support.md)；没有返回 `alignment` 时只交付音频并说明原因待核实。朗读 Markdown 链接可加 `--no-inline-tag`。脚本只处理完整讲稿；增量文本实时播放按[双向 WebSocket](seed-tts-3-0-websocket.md)接入。
