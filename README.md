# ARK_DOCS · 方舟文档

![ARK_DOCS 项目横幅：纸页折成方舟，代表可接入 Agent 的文档与五类生成工具](assets/ark-docs-cover.svg)

[![GitHub Stars](https://img.shields.io/github/stars/FeiZhuNiU-INFJA/ARK_DOCS?style=flat&label=Stars)](https://github.com/FeiZhuNiU-INFJA/ARK_DOCS/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/FeiZhuNiU-INFJA/ARK_DOCS?style=flat&label=Forks)](https://github.com/FeiZhuNiU-INFJA/ARK_DOCS/forks)

ARK_DOCS 把火山方舟和豆包的官方文档按产品整理成 Markdown，方便开发者和 Agent 在本地查阅。仓库收录了 Managed Agents 的接入指南和 API 参考，也涵盖 Seedance 视频生成、Seedream 图像生成、Seed3D 建模，以及豆包音频生成和语音合成。

## 怎么用

在 Agent 中打开本仓库，要更新文档，直接说：**“更新所有文档”**。

也可以按需提问：

- “只更新 Seedance 的文档。”
- “查一下方舟 Managed Agents 怎么接入飞书机器人。”

## 把工具接入自己的 Agent

每个生成工具都有一份 `skill.md`，告诉 Agent 何时使用这个工具、需要哪些输入、怎样调用接口。只要 Agent 能读取工具目录并调用 API，就可以直接使用这份说明，不限 Agent 平台。

选一个工具：[视频生成](seedance/skill.md) · [图像生成与编辑](seedream/skill.md) · [3D 建模](seed3D/skill.md) · [音频生成](doubao-audio/skill.md) · [语音合成](doubao-tts/skill.md)。

例如，把 `seedance/` 目录提供给 Agent，然后说：**“请按 `seedance/skill.md` 接入 Seedance，帮我把这张照片做成一段 5 秒的视频。”**

最近更新：2026-12-14
