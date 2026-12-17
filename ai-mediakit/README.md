# AI MediaKit · 媒体后处理

> AI MediaKit 使用火山引擎发布的官方 Skills。仓库内的 `skills/` 是上游原样快照，可直接查阅每个工具的说明和参数。

按官方 Skill 指南，在需要使用 MediaKit 的 Agent 环境中安装：

```bash
npm install -g @volcengine/mediakit-cli
npx skills add volcengine/mediakit-cli -g -y
```

第一条安装执行媒体任务的 CLI；第二条从官方仓库全局安装 Skills。云端调用使用 `MEDIAKIT_API_KEY`；若凭据已按本项目约定载入为 `MK_API_KEY`，可在当前 shell 执行 `export MEDIAKIT_API_KEY="$MK_API_KEY"`。

本地官方 Skill：[共享规则与任务查询](skills/byted-mediakit-shared/SKILL.md) · [剪辑](skills/byted-mediakit-editing/SKILL.md) · [视频](skills/byted-mediakit-video/SKILL.md) · [图像](skills/byted-mediakit-image/SKILL.md) · [音频](skills/byted-mediakit-audio/SKILL.md)。官网指南的安装示例仍写“三个”，当前上游实际包含这五个。

| 想做什么 | 看哪份文档 |
| --- | --- |
| 安装官方 Skill，在 Trae 等环境里用自然语言处理视频 | [AI MediaKit Skill 用户指南](ai-mediakit-skill-guide.md) |
| 安装 CLI、配置云端密钥、检查本地依赖或查询任务 | [AI MediaKit CLI 用户指南](ai-mediakit-cli-guide.md) |
| 了解如何给 AI 生成的视频做画质增强 | [视频生成后处理快速入门](video-generation-post-processing-quick-start.md) |

在仓库根目录运行 `python3 scripts/sync_mediakit_skills.py`，从上游刷新完整 `skills/` 和[来源版本](skills-revision.txt)。此命令不会全局安装。运行 `python3 scripts/sync_seed_docs.py --category ai-mediakit` 更新三份官网指南。

[返回仓库首页](../README.md)
