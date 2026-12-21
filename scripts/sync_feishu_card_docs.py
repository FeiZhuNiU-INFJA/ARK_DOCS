"""按官网导航树下载「飞书卡片」的 Markdown 原文；只在全部抓取成功后写入。"""
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

BASE = "https://open.larkoffice.com"
TREE = BASE + "/api/tools/docment/directory_list"
OUT = Path(__file__).resolve().parents[1] / "MA/feishu_cards"


def fetch(url):
    for attempt in range(3):
        try:
            with urlopen(url, timeout=45) as r:
                return r.read().decode("utf-8")
        except OSError:
            if attempt == 2:
                raise
            time.sleep(attempt + 1)


def walk(nodes, parents=()):
    for node in nodes:
        trail = (*parents, node["name"])
        yield node, trail
        yield from walk(node["items"], trail)


def download(entry):
    node, trail = entry
    url = BASE + "/document" + quote(node["fullPath"], safe="/-()")
    text = fetch(url + ".md")
    if not re.match(r"^#\s+\S", text.lstrip()) or len(text.splitlines()) < 3:
        raise ValueError(f"未返回 Markdown 正文：{url}")
    return (f"pages/{int(node['id'])}.md", text, trail, url)


def main():
    tree = json.loads(fetch(TREE))
    if tree["code"] != 0:
        raise ValueError("导航读取失败")
    root, = (n for n, _ in walk(tree["data"]["items"])
             if n["fullPath"].endswith("/feishu-cards") and n["name"] == "飞书卡片")
    entries = [(n, t) for n, t in walk(root["items"]) if n["type"] == "DocumentType"]
    if not entries or len({n["id"] for n, _ in entries}) != len(entries):
        raise ValueError("导航为空或页面 ID 重复")
    with ThreadPoolExecutor(max_workers=6) as pool:
        pages = list(pool.map(download, entries))
    index = ["# 飞书卡片 · 官方文档目录", "",
             f"> 收录官网「飞书卡片」导航下全部 {len(pages)} 个正文页。按左侧栏目顺序排列；本地文件保留官方 Markdown，图片和栏目外引用仍使用在线地址。", "",
             "按标签选组件可先查[卡片标签速查](../feishu_card_tags.md)。", "",
             "| 官网栏目 / 页面 | 本地正文 | 来源 |", "| --- | --- | --- |"]
    files = {}
    for name, text, trail, url in pages:
        files[name] = text
        index.append(f"| {' / '.join(trail)} | [{text.lstrip().splitlines()[0][2:].strip()}]({name}) | [官网]({url}) |")
    files["README.md"] = "\n".join(index) + "\n"
    (OUT / "pages").mkdir(parents=True, exist_ok=True)
    changed = 0
    for name, content in files.items():
        path = OUT / name
        data = content.encode()
        if not path.exists() or path.read_bytes() != data:
            path.write_bytes(data)
            changed += 1
    for path in (OUT / "pages").glob("*.md"):
        if path.stem.isdecimal() and path.relative_to(OUT).as_posix() not in files:
            path.unlink()
            changed += 1
    print(f"导航正文 {len(entries)} 页；下载并校验 {len(pages)} 页；变更文件 {changed} 个")


if __name__ == "__main__":
    main()
