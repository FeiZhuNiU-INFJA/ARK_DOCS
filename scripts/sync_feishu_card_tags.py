"""刷新速查文档的官方组件目录，保留手写的示例和版本说明。"""
import re
from pathlib import Path
from urllib.request import urlopen

DOC = Path(__file__).resolve().parents[1] / "MA/feishu_card_tags.md"
URL = "https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/component-json-v2-overview.md"
ROW = re.compile(r"^\[([^]]+)\]\((https://open\.feishu\.cn/[^)]+)\)\s*\|\s*([✓×])\s*\|\s*(.*)")


def main():
    with urlopen(URL, timeout=30) as response:
        source = response.read().decode()
    lines, seen = [], set()
    for line in source.splitlines():
        if line in ("## 容器类组件", "## 展示类组件", "## 交互类组件"):
            lines += ["", "#" + line, "", "| 组件（官方说明） | JSON 写法 | 搭建工具 | 用途 |",
                      "| --- | --- | --- | --- |"]
        elif match := ROW.match(line):
            label, url, builder, description = match.groups()
            name, _, tag = label.partition("（")
            tag = tag.rstrip("）")
            if name == "循环容器":
                code = "仅限搭建工具，无 JSON 标签"
            elif tag == "header":
                code = "顶层 `header` 字段"
            elif re.fullmatch(r"\w+", tag, re.ASCII):
                code = f"`{tag}`"
            else:
                raise ValueError(f"请核对新组件：{label}")
            if label in seen:
                raise ValueError(f"重复组件：{label}")
            seen.add(label)
            description = description.replace("人员选择-多选组件支持添加指定人员作为单选选项。", "从指定人员中选择一人。")
            lines.append(f"| [{name}]({url}) | {code} | {'支持' if builder == '✓' else '不支持'} | {description} |")
        elif line.startswith("[") and " | " in line:
            raise ValueError(f"无法识别的目录行：{line}")
    if len(seen) < 27 or sum(line.startswith("### ") for line in lines) != 3:
        raise ValueError("官方目录不完整或已改版，请人工核对")
    old = DOC.read_text()
    start, stop = "<!-- official-index:start -->", "<!-- official-index:end -->"
    if old.count(start) != 1 or old.count(stop) != 1:
        raise ValueError("缺少唯一的目录边界")
    new = old[:old.index(start)] + "\n".join([start, *lines, "", ""]) + old[old.index(stop):]
    if new != old:
        DOC.write_text(new)
    print(f"官方组件 {len(seen)} 项；{'已更新' if new != old else '无变化'}")


if __name__ == "__main__":
    main()
