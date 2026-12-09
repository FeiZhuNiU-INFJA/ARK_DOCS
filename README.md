# ARK_DOCS · 方舟文档

按产品分类存放，官方页面按“一页一文件”保留本地 Markdown 快照。
文档与维护脚本由 [ARK_DOCS](https://github.com/FeiZhuNiU-INFJA/ARK_DOCS) 独立管理，
从 [ARK-MA-Best-Practise](https://github.com/FeiZhuNiU-INFJA/ARK-MA-Best-Practise) 的
`common/docs/` 拆出；其他项目可通过 Git submodule 引用。

> **2026-12-09 核对：** 补齐 [Seedance 视频任务 API](seedance/README.md) 4 页、[Seedream 图片 API](seedream/README.md) 2 页。调用方需留意[豆包语音的首包延迟与标签开关](doubao-tts/README.md)，以及 [MA 独立沙箱的资源挂载规则](MA/README.md)。

本次比对仓库收录的 178 页官方快照：MA API 119 页、MA 使用指南 19 页、Channel SDK 11 页、Seed 与豆包语音公开文档 28 页，以及 Seed3D 提前接入 API 1 页。Channel SDK 和 Seed3D 提前接入原文（版本 936）无变化。另对照飞书原文版本 680 更新 BYOK 用量统计说明。

| 分类 | 内容 | 入口 |
| --- | --- | --- |
| MA | Managed Agents 使用指南与 [API 参考](MA/ManagedAgents_API参考.md)、BYOK 接入、飞书 Channel SDK 与 Bot 权限、交互式架构全景 | [MA/](MA/README.md) |
| Seedance | 视频任务 API、2.5 系列教程与提示词指南 | [seedance/](seedance/README.md) |
| Seedream | 图片生成 API、流式响应事件、5.5 教程 | [seedream/](seedream/README.md) |
| Seed3D | [3.0 HTTP API 参数、示例与计费](seed3D/seed3d-3-0-api.md)、模型卡与 Studio CLI 多视角生成示例 | [seed3D/](seed3D/README.md) |
| 豆包音频生成 | 音频生成 1.5、音效配乐、音频分轨、视频翻配 | [doubao-audio/](doubao-audio/README.md) |
| 豆包语音合成 | 语音合成 3.0（HTTP / 双向 WebSocket）、声音复刻、音色设计 | [doubao-tts/](doubao-tts/README.md) |

每个工具目录下的 `skill.md` 是 Agent 的操作入口：[Seedance 生成视频](seedance/skill.md)、[Seedream 生成或编辑图片](seedream/skill.md)、[TTS 按讲稿朗读](doubao-tts/skill.md)、[Audio 创作音效、配乐或分轨](doubao-audio/skill.md)、[Seed3D 从参考图建模](seed3D/skill.md)。国内接入时，TTS 单独使用 `DOUBAO_VOICE_API_KEY` 和已授权音色，其余四项使用 `ARK_API_KEY` 和相应模型权限。

2026-12-02 全库核对记录：

- MA：7 页有变化。Skills 新增创建新版本的接口；Agent 示例补充先上传 Skill 的前置步骤；查询单个预置环境模板时改为读取顶层 `config`，快速入门统一 `/api/v3` 地址与 API 链接。架构图同步更新。
- BYOK：飞书原文版本仍为 388，接入规则保持一致；Agent / Session 通用流程已重新对照公开 API。
- Seedance：同步 6 处 cURL 示例写法与排版。
- Channel SDK、Seedance 提示词、Seedream 和四份豆包语音原文无变化；飞书权限说明已按 7 份官方原文复核。

另核对了 10 份 MA API / 架构补充文档与 7 份飞书权限、事件原文。内联 Agent 的
默认工具说明与普通 Agent 的 Tools 页口径不同；涉及工具范围时显式配置工具，
并核对创建响应，详见 [MA 核对说明](MA/README.md)。

## 同步官方文档

Seedance、Seedream、Seed3D、豆包语音的来源配置见 [sources.json](sources.json)。脚本使用页面提供的官方 Markdown 入口，补上来源链接，并修正文中的网页相对链接。代码示例保留原样。

在 ARK_DOCS 仓库根目录执行（Python 3.9+，无额外依赖）：

```bash
# 同步 sources.json 登记的全部页面
python3 scripts/sync_seed_docs.py

# 只同步一个分类；也可选择 seedream、seed3D
python3 scripts/sync_seed_docs.py --category seedance

# 分别同步音频生成 1.5、语音合成 3.0
python3 scripts/sync_seed_docs.py --category doubao-audio
python3 scripts/sync_seed_docs.py --category doubao-tts

# 只抓取检查，不写文件
python3 scripts/sync_seed_docs.py --dry-run
```

Seed3D 3.0 提前接入 API 说明来自受限飞书文档，单独用 `python3 scripts/sync_seed3d_api.py` 刷新，需要 `lark-cli` 登录的用户有原文阅读权限。

MA 与 Channel SDK 的同步脚本也在本仓库内；Python 仅依赖标准库，格式化可选使用
Node.js / npx 获取 Prettier 3，没有 npx 时保留未格式化结果：

```bash
python3 scripts/sync_ma_docs.py
# 独立同步 MA API 参考：从官方目录发现所有子页；加 --dry-run 只核对
python3 scripts/sync_ma_docs.py --api-reference
python3 scripts/sync_lark_channel_docs.py
python3 scripts/check_feishu_bot_permissions.py
```

以上 MA 脚本的默认路径均基于脚本位置解析到本仓库的 `MA/`，不依赖调用时的工作目录。
Channel SDK 脚本在 GitHub 目录 API 限流时自动改用官方源码包。
Bot 权限脚本默认只校验文档中的错误码与来源；传入 `--register /path/to/register_app.mjs`
可同时检查业务项目声明的 scope。权限原文通过官方页面的 `.md` 入口核对。
MA 合集更新后，还需对照原文审阅 BYOK 指南和交互式架构图。
BYOK 的主要更新依据是
[飞书对客版指南](https://bytedance.larkoffice.com/docx/D1z0dMXr8o77DSxr4tKc6wWln4g)，
最近一次原文核对为 2026-12-09。

## 独立维护与项目引用

独立克隆后即可阅读和同步文档：

```bash
git clone https://github.com/FeiZhuNiU-INFJA/ARK_DOCS.git
cd ARK_DOCS
python3 scripts/sync_seed_docs.py --dry-run
```

在需要引用文档的项目根目录添加 submodule：

```bash
git submodule add https://github.com/FeiZhuNiU-INFJA/ARK_DOCS.git common/docs
```

主项目记录文档仓库的具体提交。已有克隆初始化文档，或拉取主项目后切换到其记录的版本：

```bash
git submodule update --init --recursive
```

需要主动升级到文档仓库的最新 `main` 时：

```bash
git submodule update --remote common/docs
git add common/docs
git commit -m "docs: update ARK_DOCS reference"
```

修改文档后，先在 ARK_DOCS 内提交并推送，再在引用项目中提交 `common/docs` 的版本指针。
ARK-MA-Best-Practise 保留原来的 `common/scripts/` 与 `common/skills/` 命令入口，
它们调用本仓库的脚本；Bot 权限入口还会默认传入该项目的注册脚本。
