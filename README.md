# ARK_DOCS · 方舟文档

![ARK_DOCS 项目横幅：纸页折成方舟，代表可接入 Agent 的文档与五类生成工具](assets/ark-docs-cover.svg)

[![GitHub Stars](https://img.shields.io/github/stars/FeiZhuNiU-INFJA/ARK_DOCS?style=flat&label=Stars)](https://github.com/FeiZhuNiU-INFJA/ARK_DOCS/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/FeiZhuNiU-INFJA/ARK_DOCS?style=flat&label=Forks)](https://github.com/FeiZhuNiU-INFJA/ARK_DOCS/forks)

本仓库的文档统一面向 Agent，按主题命名，供 Agent 在本地检索和引用。仓库收录了 Managed Agents 的接入指南和 API 参考，也涵盖 Seedance 视频生成、Seedream 图像生成、Seed3D 建模、豆包音频生成和语音合成，以及 [AI MediaKit 媒体后处理](ai-mediakit/README.md)。

## 怎么用

在 Agent 中打开本仓库，要更新文档，直接说：**“更新所有文档”**。

也可以按需提问：

- “只更新 Seedance 的文档。”
- “查一下方舟 Managed Agents 怎么接入飞书机器人。”

开发飞书机器人卡片时，可查阅[标签速查](MA/feishu_card_tags.md)或[飞书卡片官方文档全集](MA/feishu_cards/README.md)。

## 把工具接入自己的 Agent

每个生成工具都有一份 `skill.md`，告诉 Agent 何时使用这个工具、需要哪些输入、怎样调用接口。只要 Agent 能读取工具目录并调用 API，就可以直接使用这份说明，不限 Agent 平台。

选一个工具：[视频生成](seedance/skill.md) · [图像生成与编辑](seedream/skill.md) · [3D 建模](seed3D/skill.md) · [音频生成](doubao-audio/skill.md) · [语音合成](doubao-tts/skill.md)。

要处理已有素材，按 [AI MediaKit 安装说明](ai-mediakit/README.md)配置 CLI，再用 `npx skills add volcengine/mediakit-cli -g -y` 安装官方 Skills。本仓库同步保留[官方 Skill 原文](ai-mediakit/skills/)。

例如，把 `seedance/` 目录提供给 Agent，然后说：**“请按 `seedance/skill.md` 接入 Seedance，帮我把这张照片做成一段 5 秒的视频。”**

## 同步官方文档

在仓库根目录运行：

```bash
python3 scripts/sync_ma_docs.py
python3 scripts/sync_ma_docs.py --api-reference
python3 scripts/sync_lark_channel_docs.py
python3 scripts/sync_feishu_card_tags.py
python3 scripts/sync_feishu_card_docs.py
python3 scripts/sync_seed_docs.py
python3 scripts/sync_mediakit_skills.py
python3 scripts/sync_seed3d_api.py
```

最后一条需要已登录且有原文阅读权限的 `lark-cli`。生成工具按[来源清单](sources.json)同步；增补官方新页时，同时更新清单和产品索引。[MA 索引](MA/README.md)中的 BYOK 指南需另行核对飞书原文版本；飞书 Bot 权限说明需对照文末官方来源，再运行 `python3 scripts/check_feishu_bot_permissions.py`。

最近全量核对：2026-12-28。生成工具 34 页、MA 使用指南 56 页、MA API 参考 142 页；各分类的更新见本地索引。
