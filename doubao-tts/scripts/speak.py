"""Synthesize one UTF-8 script with the domestic Doubao Voice HTTP API."""
import argparse
import base64
import json
import os
import tempfile
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen


def decode(lines, audio, alignment):
    count = 0
    for line in lines:
        if not line.strip():
            continue
        item = json.loads(line)
        event = item["event"]
        if event == "audio":
            count += audio.write(base64.b64decode(item["audio"], validate=True))
        elif event == "alignment" and alignment:
            alignment.write(json.dumps(item, ensure_ascii=False) + "\n")
        elif event == "error":
            raise ValueError(item.get("error"))
        elif event == "final":
            if item.get("reason") == "TTS_STREAM_FINAL_REASON_CLOSED" and count:
                return
            raise ValueError("TTS ended without complete audio")
    raise ValueError("TTS response ended before final event")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--voice", required=True)
    p.add_argument("--text-file", required=True, type=Path)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--alignment", type=Path)
    p.add_argument("--no-inline-tag", action="store_true")
    a = p.parse_args()
    text = a.text_file.read_text(encoding="utf-8")
    if not text.strip() or len(text) > 10000:
        p.error("text must contain 1–10000 characters")
    if not os.environ.get("DOUBAO_VOICE_API_KEY"):
        p.error("set DOUBAO_VOICE_API_KEY")
    if a.alignment and a.alignment.resolve() == a.out.resolve():
        p.error("choose different paths for audio and alignment")
    for path in filter(None, [a.out, a.alignment]):
        if path.exists() or not path.parent.is_dir():
            p.error("choose a new output path in an existing directory")
    body = dict(text=text, model_id="doubao-seed-tts-3.0",
                enable_subtitle=bool(a.alignment), enable_inline_tag=not a.no_inline_tag)
    req = Request("https://voice.cn-beijing.volces.com/api/v3/text-to-speech/"
                  + quote(a.voice, safe="") + "/streaming", json.dumps(body).encode(),
                  {"Content-Type": "application/json", "X-Api-Key": os.environ["DOUBAO_VOICE_API_KEY"]})
    with tempfile.TemporaryDirectory(dir=a.out.parent) as tmp:
        with open(Path(tmp)/"audio", "wb") as audio, tempfile.TemporaryFile(mode="w+", encoding="utf-8") as words:
            with urlopen(req, timeout=180) as lines:
                decode(lines, audio, words if a.alignment else None)
            if a.alignment and words.tell():
                words.seek(0)
                with a.alignment.open("x", encoding="utf-8") as f:
                    f.write(words.read())
        os.link(Path(tmp)/"audio", a.out)
    print(a.out)


if __name__ == "__main__":
    try:
        main()
    except HTTPError as exc:
        raise SystemExit(f"HTTP {exc.code}: {exc.read(4096).decode(errors='replace')}") from None
    except (OSError, ValueError, KeyError) as exc:
        raise SystemExit(str(exc)) from None
