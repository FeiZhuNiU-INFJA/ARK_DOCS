# Seed3D 3.0

> **Seed3D 3.0 可以用同一物体的 1–6 张参考图生成一个 3D 模型。**

最近核对：2026-12-15。HTTP API 提前接入原文仍为版本 936。普通用户用 Studio CLI 查询图片历史时，每页最多 20 次提交；若 `result.has_more` 为 `true`，将 `result.next_cursor` 传给下一次 `s3dcli task list --type image --cursor <NEXT_CURSOR>`。模型历史只返回首页，Studio Agent 会话也不支持该游标。

[官方模型卡快照](seed3d-3-0.md)列出的模型 ID 为 `doubao-seed3d-3-0`，主版本为 `261128`。3.0 支持五档几何精细度、4K / 8K 纹理；白模与 PBR 材质可以分别生成，再组合使用。

## 通过 HTTP API 调用（含 MA 沙箱）

[Seed3D 3.0 API 参数说明](seed3d-3-0-api.md)收录了创建、查询、分页列举、取消或删除任务的参数，以及图生白模、图生带纹理模型、白模贴纹理的请求示例和计费表。该文档面向提前接入客户，正式发布前参数可能调整。

账号开通 3.0 API 权限后，使用 `Authorization: Bearer $ARK_API_KEY` 向 `https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks` 发送 `POST` 请求，`model` 填 `doubao-seed3d-3-0-261128`。取响应的 `id`，用同一凭证 `GET /api/v3/contents/generations/tasks/{id}` 查询结果。MA 沙箱需要能访问方舟 API，无需安装 CLI 或执行 Studio SSO。

## 用 Studio CLI 从正面和背面两张图生成模型

先按[Studio CLI 快速入门](seed3d-studio-cli-quickstart.md)安装 `s3dcli` 并登录支持 3.0 的 Studio 环境。将两张图与以下 `model.json` 放在同一目录，每次新建任务时将 `idempotency_key` 换为新的 UUID v4。

```json
{
  "idempotency_key": "55555555-5555-4555-8555-555555555555",
  "images": [
    {"kind": "file", "path": "./front.png", "role": "front_view"},
    {"kind": "file", "path": "./back.png", "role": "back_view"}
  ],
  "seed3d_v3": {"geometry_quality": "medium"}
}
```

```bash
s3dcli 3d submit --input @model.json
```

用返回的 `result.task_id` 执行 `s3dcli task show <TASK_ID>`。输入必须包含正面，同一视角不能重复。`geometry_quality` 可选 `low`、`medium`、`high`、`xhigh`、`ultra`。完整字段与下载命令见 [Studio CLI「生成与资产」](seed3d-studio-cli-generation-and-assets.md)。

在仓库根目录更新：模型卡和 CLI 文档运行 `python3 scripts/sync_seed_docs.py --category seed3D`；提前接入 API 文档运行 `python3 scripts/sync_seed3d_api.py`（需要已登录且有原文阅读权限的 `lark-cli`）。

[返回文档索引](../README.md)
