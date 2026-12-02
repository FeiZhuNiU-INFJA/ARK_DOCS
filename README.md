# ARK_DOCS · 方舟文档

按产品分类存放，官方页面按“一页一文件”保留本地 Markdown 快照。
文档与维护脚本由 [ARK_DOCS](https://github.com/FeiZhuNiU-INFJA/ARK_DOCS) 独立管理，
从 [ARK-MA-Best-Practise](https://github.com/FeiZhuNiU-INFJA/ARK-MA-Best-Practise) 的
`common/docs/` 拆出；其他项目可通过 Git submodule 引用。

最近核对：**2026-12-02**。共核对 41 页官方原文：MA 19 页、Channel SDK 11 页、
Seed 系列与豆包语音 11 页；并同步审阅 BYOK 指南、飞书权限说明和交互式架构图。
上游未变的快照保留原文件内容。

| 分类 | 内容 | 入口 |
| --- | --- | --- |
| MA | Managed Agents、BYOK 接入、飞书 Channel SDK 与 Bot 权限、交互式架构全景 | [MA/](MA/README.md) |
| Seedance | Seedance 2.5 系列教程与提示词指南 | [seedance/](seedance/README.md) |
| Seedream | Seedream 5.5 教程 | [seedream/](seedream/README.md) |
| Seed3D | 创建任务、查询任务、查询列表、取消或删除任务 | [seed3D/](seed3D/README.md) |
| 豆包语音 | 音频生成、HTTP / WebSocket 语音合成与鉴权说明 | [doubao-voice/](doubao-voice/README.md) |

本次更新要点：

- MA：7 页有变化。Skills 新增创建新版本的接口；Agent 示例补充先上传 Skill 的前置步骤；查询单个预置环境模板时改为读取顶层 `config`，快速入门统一 `/api/v3` 地址与 API 链接。架构图同步更新。
- BYOK：飞书原文版本仍为 388，接入规则保持一致；Agent / Session 通用流程已重新对照公开 API。
- Seedance：同步 6 处 cURL 示例写法与排版。Seed3D 的查询任务、查询列表页更新官方示例块。
- Channel SDK、Seedance 提示词、Seedream、其余 Seed3D 和四份豆包语音原文无变化；飞书权限说明已按 7 份官方原文复核。

另核对了 10 份 MA API / 架构补充文档与 7 份飞书权限、事件原文。内联 Agent 的
默认工具说明与普通 Agent 的 Tools 页口径不同；涉及工具范围时显式配置工具，
并核对创建响应，详见 [MA 核对说明](MA/README.md)。

## 同步官方文档

Seedance、Seedream、Seed3D、豆包语音的来源配置见 [sources.json](sources.json)。脚本使用页面提供的官方 Markdown 入口，补上来源链接，并修正文中的网页相对链接。代码示例保留原样。

在 ARK_DOCS 仓库根目录执行（Python 3.9+，无额外依赖）：

```bash
# 同步全部 11 页
python3 scripts/sync_seed_docs.py

# 只同步一个分类；也可选择 seedream、seed3D、doubao-voice
python3 scripts/sync_seed_docs.py --category seedance

# 只同步豆包音频生成与语音合成的 4 页
python3 scripts/sync_seed_docs.py --category doubao-voice

# 只抓取检查，不写文件
python3 scripts/sync_seed_docs.py --dry-run
```

MA 与 Channel SDK 的同步脚本也在本仓库内；Python 仅依赖标准库，格式化可选使用
Node.js / npx 获取 Prettier 3，没有 npx 时保留未格式化结果：

```bash
python3 scripts/sync_ma_docs.py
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
最近一次原文核对为 2026-12-02。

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
