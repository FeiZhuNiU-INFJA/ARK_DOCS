# Seed3D Studio CLI 快速入门

> 来源：[https://docs.volcengine.com/docs/ark/seed3d-studio-cli-quickstart?lang=zh](https://docs.volcengine.com/docs/ark/seed3d-studio-cli-quickstart?lang=zh)
> 原文：[https://docs.volcengine.com/docs/zh/ark/seed3d-studio-cli-quickstart.md](https://docs.volcengine.com/docs/zh/ark/seed3d-studio-cli-quickstart.md)
> 本地快照由 `scripts/sync_seed_docs.py` 生成；正文保留官方原文，仅修正网页相对链接。

Seed3D Studio 支持生成图片、构建 3D 模型和管理生成资产。可以在 [Seed3D Studio 控制台](https://ark.volcengine.com/seed3dstudio) 中使用这些能力，也可以通过命令行工具 `s3dcli` 提交任务、查询进度和下载结果。

本文介绍 Seed3D Studio CLI 安装、登录和首次使用，并提供命令参考入口。首次使用请从「安装」和「开始使用」读起。

所有示例均使用 `s3dcli` 命令；已安装版本的参数以 `s3dcli COMMAND --help` 为准。

> **说明**

> **Seed3D Studio 当前仅向白名单账号开放**。使用本文中的 Studio 命令前，请确认当前账号已获得 Seed3D Studio 访问权限。

## 安装

需要 Node.js 20 或更新版本。安装包支持 macOS、Linux、Windows 的 x64 / arm64，自带原生二进制，无需安装 Go，安装期间不下载额外二进制或执行登录。

1. 安装 CLI：

   ```Bash
   npm install -g @volcengine/s3d-cli@latest --registry=https://registry.npmjs.org/
   ```

2. 查看版本和帮助，验证安装：

   ```Bash
   s3dcli --version
   s3dcli --help
   ```

## 开始使用

1. 登录当前账号：

   ```Bash
   s3dcli auth login
   ```

2. 验证当前账号可以访问 Studio：

   ```Bash
   s3dcli auth verify
   ```

3. 查看模型状态：

   ```Bash
   s3dcli models list
   ```

   需要开通 Studio 配置的模型时，执行 `s3dcli models activate`，再用 `models list` 检查各模型状态。开通请求成功不等于所有模型已经可用。

随后按 [生成与资产指南](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets) 准备输入 JSON，提交生成任务、查询结果并下载资产。已有模型资产可继续按 [SimReady 指南](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-simready) 构建仿真产物。

## 命令导航

|使用目标 |命令 |详细说明 |
|---|---|---|
|登录、检查状态、验证访问、退出 |`auth login`、`auth status`、`auth verify`、`auth logout` |[身份与配置](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-auth-and-configuration) |
|查看帮助和版本 |`help`、`version` |[身份与配置](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-auth-and-configuration) |
|查看模型、开通整组模型或为单个模型绑定已有接入点 |`models list`、`models activate`、`models bind` |[生成与资产](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets) |
|搜索、重命名或删除自己的项目 |`project list`、`project rename`、`project delete` |[项目管理](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#project-management) |
|从文字或参考图生成图片 |`image submit` |[图片生成示例](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#image-submit) |
|从一张参考图生成六张视角图 |`image multiview submit` |[六视图示例](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#image-multiview-submit) |
|从单张图片生成 3D 模型，或用同一物体的多个视角生成 Seed3D\-3.0 模型 |`3d submit` |[单图和多视角输入示例](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#3d-submit) |
|批量提交图片、3D 或 SimReady |`batch submit` |[批量提交](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-batch) |
|查询生成任务 |`task list`、`task show` |[生成与资产](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets) |
|浏览、查看和下载生成资产 |`asset list`、`asset show`、`asset download` |[生成与资产](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets) |
|查看我的分享、获取已有链接或关闭分享 |`share list`、`share show`、`share revoke` |[模型分享管理](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#model-shares) |
|从文字连续生成图片和 3D |`+text-to-3d` |[生成与资产](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets) |
|查看 SimReady 参数、提交构建 |`simready schema`、`simready submit` |[SimReady](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-simready) |
|查找、查看和取消 SimReady 任务 |`simready task list`、`simready task show`、`simready task cancel` |[SimReady](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-simready) |
|查看下载链接、下载 SimReady 产物 |`simready artifact show`、`simready artifact download` |[SimReady](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-simready) |
|查看用量、余额和月度账单 |`usage show`、`billing balance`、`billing list` |[用量与账单](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-usage-and-billing) |
|查询对象存储桶、上传本地文件 |`tos bucket list`、`tos upload` |[TOS 文件上传](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-tos) |

## 通用约定

* 平台命令直接使用上述名称，例如 `s3dcli image submit`；无需添加 `studio`、`console` 或 `generation` 前缀。

* `--input @FILE` 读取本地 JSON 文件；命令模板中的 `<TASK_ID>`、`<ASSET_ID>` 等须在执行前替换为实际返回的标识。

* 图片、3D 和 SimReady 提交成功表示请求已受理，仍需查询任务状态。生成可能计费；超时或结果不明时先查询已有任务，再决定后续操作。

* Studio 命令不支持 `--direct` 或 `--dry-run`。TOS 上传的 `--dry-run` 用于查看本地上传计划。

* 生成结果通过 `asset download` 下载。公网 CLI `0.1.16`（待发布）中，模型可加 `--format glb|fbx|obj|usdz|stl` 选择格式，OBJ 返回 ZIP 包；参数和示例见 [生成与资产指南](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets) 中的 `asset download`。SimReady 结果通过 `simready artifact download` 下载。下载路径的父目录必须已存在，目标文件不能已存在。
