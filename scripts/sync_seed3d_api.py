"""刷新 Seed3D 3.0 提前接入文档；需要已登录且有原文阅读权限的 lark-cli。"""
import html
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

SOURCE = "https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue"
TARGET = Path(__file__).resolve().parents[1] / "seed3D/seed3d-3-0-api.md"


def render(node):
    """转换飞书表格单元格中的富文本；代码块内不做 Markdown 文本替换。"""
    tag = node.tag
    if tag == "br":
        return "\n"
    if tag == "img":
        return f"{node.get('alt') or node.get('name') or '插图'}（[查看原图]({SOURCE})）"
    if tag == "pre":
        code = node.find("code")
        raw = (code.text or "") + "".join(render(c) + (c.tail or "") for c in code)
        lang = "json" if raw.lstrip().startswith("{") else node.get("lang", "").lower()
        return f"\n\n```{lang}\n{raw.strip()}\n```\n\n"
    text = (node.text or "") + "".join(render(c) + (c.tail or "") for c in node)
    if tag == "a":
        return f"[{text}]({node.get('href')})"
    if tag == "code":
        return f"`{text.strip()}`" + (" " if text.endswith(" ") else "")
    if tag in ("p", "li", "callout", "column", "blockquote"):
        return "\n" + ("- " if tag == "li" else "") + text.strip() + "\n"
    return text


def table_markdown(match):
    table = ET.fromstring(match[0])
    rows = table.findall(".//tr")
    width = len(table.findall("colgroup/col"))
    header = []
    if rows[0][0].tag == "th":
        for cell in rows.pop(0):
            header.extend([render(cell).strip()] * int(cell.get("colspan", 1)))
    if header[:2] == ["模型", "模型"]:
        header[:2] = ["类别", "项目"]
    parameters = header[:2] == ["参数", "子参数"]
    blocks, pending, grid = [], [], {}

    def flush():
        if not pending:
            return
        labels = header or ["类别", "项目", "说明"]
        def line(values):
            return "| " + " | ".join(re.sub(r"\s*\n+\s*", " ", v).replace("|", r"\|") for v in values) + " |"
        blocks.append("\n".join([line(labels), line(["---"] * width), *map(line, pending)]))
        pending.clear()

    for i, tr in enumerate(rows):
        if len(tr) == 1 and int(tr[0].get("colspan", 1)) == width:
            flush()
            title, _, detail = render(tr[0]).strip().partition("\n")
            blocks.append("#### " + title + ("\n\n" + detail.strip() if detail.strip() else ""))
            continue
        j = 0
        for cell in tr:
            while (i, j) in grid:
                j += 1
            n = int(cell.get("colspan", 1))
            value = render(cell).strip()
            for di in range(int(cell.get("rowspan", 1))):
                for dj in range(n):
                    # 飞书将多个子参数的完整请求示例合并为一格，只展示一次。
                    shared_example = di and header and header[j] == "示例"
                    grid[i + di, j + dj] = value if dj == 0 and not shared_example else ""
            j += n
        values = [grid[i, k] for k in range(width)]
        if parameters:
            key = next(v for v in values[:2][::-1] if v.strip("` ") not in ("—", "-", ""))
            parts, metadata = [], []
            for label, v in zip(header[2:], values[2:]):
                if label.startswith("描述"):
                    parts.append(v)
                elif label == "示例":
                    if v not in ("", "—"):
                        parts.append("示例：\n\n" + v)
                else:
                    metadata.append(f"{label}：{v}")
            blocks.append("\n\n".join(["##### " + key, "；".join(metadata), *parts]))
        elif header and header[0] == "任务类型" and "判定规则" in header:
            blocks.append("##### " + values[0] + "\n\n" + "\n\n".join(
                f"**{label}**：{v}" for label, v in zip(header[1:], values[1:])))
        elif any("```" in v for v in values) or any(c.find(".//img") is not None for c in tr):
            flush()
            blocks.extend((f"**{header[k]}**\n\n" if header else "") + v for k, v in enumerate(values) if v)
        else:
            pending.append(values)
    flush()
    return "\n\n".join(blocks)


def markdown_body(body):
    # 原文包含原生 Markdown；仅转换导出器插入的富文本片段。
    body = re.sub(r"<table\b[^>]*>.*?</table>", table_markdown, body, flags=re.S)
    body = re.sub(r"<callout\b[^>]*>(.*?)</callout>",
                  lambda m: "\n".join("> " + line for line in m[1].strip().splitlines()),
                  body, flags=re.S)
    body = re.sub(r"<br\s*/?>", " ", body)
    body = re.sub(r"^`(POST|GET|DELETE) ``", r"`\1 ", body, flags=re.M)
    body = re.sub(r"^(#{1,2}) ", r"#\1 ", body, flags=re.M)
    body = re.sub(r"^(#+) \*\*(.+?)\*\*$", r"\1 \2", body, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", body).strip()


def main():
    reply = subprocess.check_output(
        ["lark-cli", "docs", "+fetch", "--doc", SOURCE, "--as", "user",
         "--doc-format", "markdown"], text=True,
    )
    doc = json.loads(reply)["data"]["document"]
    body = doc["content"]
    title = re.match(r"<title>(.*?)</title>", body)
    if not title or "Seed3D 3.0 API" not in title[1] or not doc.get("revision_id"):
        raise ValueError("未收到预期的 Seed3D 3.0 API 文档，未写入")
    body = markdown_body(body[title.end():])
    header = (
        f"# {html.unescape(title[1])}\n\n"
        "> **提前接入说明：开通模型权限后，可用方舟 API Key 通过 HTTP 创建和查询任务。**\n>\n"
        f"> [飞书原文]({SOURCE}) · 原文版本：{doc['revision_id']}。"
        "保留正文、参数表和调用示例；插图保留说明，原图见飞书。\n\n"
    )
    text = header + body.rstrip() + "\n"
    if TARGET.exists() and TARGET.read_text(encoding="utf-8") == text:
        print(f"无变化：{TARGET.name}")
    else:
        TARGET.write_text(text, encoding="utf-8")
        print(f"已更新：{TARGET.name}")


if __name__ == "__main__":
    main()
