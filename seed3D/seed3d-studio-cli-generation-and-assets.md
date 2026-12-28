# 生成与资产

> 来源：[https://docs.volcengine.com/docs/ark/seed3d-studio-cli-generation-and-assets?lang=zh](https://docs.volcengine.com/docs/ark/seed3d-studio-cli-generation-and-assets?lang=zh)
> 原文：[https://docs.volcengine.com/docs/zh/ark/seed3d-studio-cli-generation-and-assets.md](https://docs.volcengine.com/docs/zh/ark/seed3d-studio-cli-generation-and-assets.md)
> 本地快照由 `scripts/sync_seed_docs.py` 生成；正文保留官方原文，仅修正网页相对链接。

使用这些命令可以查看和开通 Studio 模型、生成图片和 3D 模型、查询任务，以及查看和下载平台资产。先完成 [身份与配置](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-auth-and-configuration)。以下命令均使用当前登录用户的 Studio 身份。

命令直接以 `s3dcli` 开头，无需添加 `studio`、`console` 或 `generation` 前缀。已安装版本的参数可通过 `s3dcli COMMAND --help` 核对。

## 项目管理

Console 用户可以按名称搜索自己的项目，再按 ID 改名或删除。先运行 `s3dcli project --help` 确认已安装的版本包含这些命令。Agent 的 `project show` 仍只查看当前会话绑定的项目。

```Bash
s3dcli project list
s3dcli project list --keyword <KEYWORD> --limit 20
s3dcli project list --keyword <KEYWORD> --limit 20 --cursor <NEXT_CURSOR>
```

将整个占位符替换为实际值。`--keyword` 按项目标题的部分文字搜索，最多 128 个字符。`--limit` 默认 50，范围 1–100。结果在 `result.items` 中；如果有 `result.next_cursor`，用同一账号和关键词继续翻页。

从目标条目的 `project.project_id` 复制 ID，替换 `<PROJECT_ID>`，不要用项目名称代替。同名项目请先核对 ID。

```Bash
s3dcli project rename <PROJECT_ID> --title "<NEW_TITLE>"
```

新名称去除首尾空白后须为 1–256 个字符，不含控制字符。成功时，`result.project` 返回该项目的新名称和 ID。

```Bash
s3dcli project delete <PROJECT_ID> --yes
```

请确认目标 ID 后再传 `--yes`；不传不会删除。成功时 `result.project_id` 是被删除的项目 ID。若写入超时，应先重新查询项目状态，再决定是否重试。

## 模型分享管理

对应网页「我的分享」，仅限 Console 用户管理自己的已有模型分享。先用 `s3dcli share --help` 确认安装版本支持。

```Bash
s3dcli share list
s3dcli share list --limit 20 --cursor <NEXT_CURSOR>
s3dcli share show <ASSET_ID>
```

将整个占位符替换为实际值。`share list` 的 `--limit` 默认 20，范围 1–50；结果在 `result.items`，每项包含 `asset_id`、`title`、`create_time`、`share_token`、`availability`。仅有效分享（`availability=Active`）还会包含 `url`。若有 `result.next_cursor`，使用同一站点和账号继续翻页。

有效分享的 `availability` 为 `Active`，复制列表条目的 `url` 或详情的 `result.share.url` 即可得到已有分享链接。命令输出链接，不写入系统剪贴板。被平台下架时为 `Blocked`，不返回 `url`；未分享时详情的 `result.share` 为 `null`。`result.shareable` 表示资产是否允许分享，不代表已经分享。查询不会创建或重新开启分享。

从列表复制要关闭的模型 `asset_id`，执行：

```Bash
s3dcli share revoke <ASSET_ID> --yes
s3dcli share show <ASSET_ID>
```

关闭分享必须传 `--yes`，成功时返回 `result.asset_id` 和 `result.revoked=true`。关闭后原链接失效，模型资产仍保留。若结果未知，先用 `share show` 核实状态再决定是否重试。以上命令不支持托管 Agent 会话。

## 模型与推理接入点

### `models list`

查看当前 Studio 平台配置的模型，以及当前用户绑定的推理接入点（EP）状态，包括尚未开通的模型。

```Bash
s3dcli models list
```

结果位于 `result.items`，每项包含 `provider_model`、`display_name`、`task_type` 和 `status`，可能还包含 `endpoint_id`、`endpoint_status`、`model_service_state` 及错误诊断信息。

本命令不会开通模型或创建 EP。它查询的是 Studio 配置的模型，不是账号下所有方舟模型或任意 EP，也不提供价格、配额或分页查询。`provider_model` 是状态记录中的模型标识，不能直接假定它就是生成请求需要的 `model_id`。

### `models activate`

一次开通当前 Studio 平台配置的整组模型，由平台创建或复用 EP 并建立绑定。

```Bash
s3dcli models activate
s3dcli models list
```

此命令不接受模型名或 EP ID，不能只开通某一个模型。登录、查询和生成命令都不会自动执行开通。

输出同样位于 `result.items`。退出码 `0` 或 `ok=true` 表示这次请求成功，不表示每个模型已经可用：逐项检查 `status`、`endpoint_status`、`model_service_state` 及错误信息。仅有 `endpoint_id` 或绑定状态 `Success` 不足以判断就绪；模型服务可用、EP 为 `Running`、绑定为 `Success` 且没有错误时，才可据此判断该项就绪。遇到 `Creating`、`ModelPending` 等中间状态继续用 `models list` 查询。开通请求超时或结果未知时，也应先查询状态，再决定是否重新开通。

### `models bind`

仅限 Console 用户。先运行 `s3dcli models bind --help` 确认已安装版本支持该命令。它只为一个模型绑定已有接入点，不创建接入点，也不开通整组模型。

从 `s3dcli models list` 复制目标模型的 `provider_model`，替换整个 `<PROVIDER_MODEL>`；将 `<ENDPOINT_ID>` 替换为同一账号下部署了该模型的目标接入点 ID。先只做校验：

```Bash
s3dcli models bind --provider-model <PROVIDER_MODEL> --endpoint-id <ENDPOINT_ID> --check-only
```

退出码 0 表示已取得校验结果。若 `result.passed` 为 `false`，查看 `result.checks` 了解原因。只校验时不会写入，`--replace` 不生效。

若 `result.passed` 为 `true`，查看 `result.current_endpoint_id`，选择以下一条命令。若该字段没有值，模型尚未绑定（`models list` 中该模型也没有 `endpoint_id`），可执行首次绑定：

```Bash
s3dcli models bind --provider-model <PROVIDER_MODEL> --endpoint-id <ENDPOINT_ID>
```

模型已有绑定时，将 `<CURRENT_ENDPOINT_ID>` 替换为校验返回的 `result.current_endpoint_id`：

```Bash
s3dcli models bind --provider-model <PROVIDER_MODEL> --endpoint-id <ENDPOINT_ID> --replace <CURRENT_ENDPOINT_ID>
```

执行绑定命令时，校验未通过会返回 `ENDPOINT_VERIFICATION_FAILED`；当前绑定与预期不符会返回 `MODEL_ENDPOINT_STATE_CONFLICT`。这两种情况均以非零退出码结束，不写入绑定。

运行 `s3dcli models list`，核对该模型的 `endpoint_id` 是否已变为目标 ID。若写入超时或遇到冲突，也应先查询当前绑定，不要直接重试。

更换后，已提交的生成任务仍使用原接入点。更换绑定不会删除原接入点，也不会停止其计费。

## 图片与 3D 生成

### 输入文件与图片来源

`image submit`、`image multiview submit` 和 `3d submit` 都通过 `--input @FILE` 读取 JSON 文件；`@` 不能省略，不接受把整段 JSON 直接写在参数中。文件须为普通文件，最大 64 KiB，不允许未知字段或重复字段。

每个新生成请求使用一个新的 UUID v4 `idempotency_key`。以下示例的 UUID 仅展示格式，实际使用时替换；不要将同一个 key 用于不同输入。提交可能产生费用，成功回执只代表受理，需查询任务确认最终结果。超时或响应异常时先查询已有任务，避免直接重新提交。

普通账号的 `images` 元素支持以下形式：

|图片来源 |JSON 元素 |说明 |
|---|---|---|
|本地图片 |`{"kind":"file","path":"./chair.png"}` |路径相对于输入 JSON 所在目录解析；支持 JPEG、PNG、WebP，文件须非空且不超过 10 MiB |
|已生成的图片资产 |`{"kind":"asset","id":"<IMAGE_ASSET_ID>"}` |使用当前用户可访问的图片资产 ID |
|已上传的图片资源 |`{"kind":"resource","id":"<RESOURCE_ID>"}` |使用当前用户可访问的资源 ID |

`file` 形式由 CLI 上传图片并注册为平台资源，再提交生成，不需要先执行 TOS 上传。重新执行包含本地文件的提交可能创建新的上传资源，不能将其视为安全重放；排查结果未知的请求时保留原始 key 和已有资源、任务记录。六视图提交的本地图片复用规则见 [六视图示例](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#image-multiview-submit)。

### `image submit`

提交图片生成任务，可从文字生成图片，也可传入参考图片。

将下面内容保存为 `image.json`，把 `<IMAGE_MODEL_ID>` 替换为 Studio 支持的生图模型 ID：

```json
{
  "idempotency_key": "33333333-3333-4333-8333-333333333333",
  "settings": {
    "model_id": "<IMAGE_MODEL_ID>",
    "prompt": "一把木质餐椅，完整主体，白色背景",
    "resolution": "1K",
    "ratio": "1:1",
    "count": 1,
    "output_format": "png"
  },
  "images": []
}
```

```Bash
s3dcli image submit --input @image.json
```

|参数 |类型 |说明 |
|---|---|---|
|`--input` |string |必填，`@<JSON_FILE_PATH>` |

|JSON 字段 |类型 |说明 |
|---|---|---|
|`idempotency_key` |string |必填，UUID v4 |
|`settings.model_id` |string |必填，Studio 生图模型 ID，不填 EP ID |
|`settings.prompt` |string |必填，非空，最多 12 KiB |
|`settings.resolution` |string |必填，`1K`、`1.5K` 或 `2K` |
|`settings.ratio` |string |必填，`1:1`、`3:4`、`4:3`、`2:3`、`3:2`、`16:9`、`9:16` 或 `21:9` |
|`settings.count` |integer |必填，生成数量，范围 `1..8` |
|`settings.output_format` |string |必填，`png` 或 `jpeg` |
|`images` |array |必填；纯文生图使用 `[]`，参考图片最多 10 张，格式见 [输入文件与图片来源](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#input-files-and-image-sources) |

生图输入不使用 `target_face_level`、`topic_id`。上述枚举由 CLI 校验，具体模型能否接受所选组合仍以平台返回为准。

受理结果包含 `result.submission_id`、`result.task_ids` 和 `result.status`。`submission_id` 标识一批图片提交，取 `result.task_ids` 中的每个任务 ID 执行 `task show <TASK_ID>`。

### `image multiview submit`

从一张参考图生成正、右、后、左、顶、底六张图片。先运行 `s3dcli image multiview submit --help`，确认已安装版本支持普通账号的 `model_id` 和 `images` 输入。如需将已有视角图生成一个模型，使用 [3d submit](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#3d-submit)。

将以下内容保存为 `six-views.json`，把参考图放在同一目录。将 `<IMAGE_MODEL_ID>` 替换为 Studio 生图模型 ID，与普通 `image submit` 相同，不填 EP ID。为每次新提交生成新的 UUID v4：

```json
{
  "model_id": "<IMAGE_MODEL_ID>",
  "idempotency_key": "55555555-5555-4555-8555-555555555555",
  "images": [{"kind": "file", "path": "./chair.png"}]
}
```

```Bash
s3dcli image multiview submit --input @six-views.json
s3dcli task show <TASK_ID>
s3dcli asset download <IMAGE_ASSET_ID> --output ./front.png
```

`images` 只接受一张本地图片、图片资产或已上传的图片资源。`result.task_ids` 按正、右、后、左、顶、底排序，对应 `front_view`、`right_view`、`back_view`、`left_view`、`top_view`、`bottom_view`。取每个任务 ID 分别查询，任务成功后用其图片资产 ID 下载。同一请求再次使用相同本地文件和幂等键时会复用已上传的资源。提交结果不确定时先查 `task list --type image`。托管 Agent 仍使用会话的 `input_image` 输入格式。

### `3d submit`

用一张图片生成 3D 模型，或用同一物体的多张视角图生成一个 Seed3D\-3.0 模型。

将下面内容保存为 `model.json`，并将 `chair.png` 放到同一目录：

```json
{
  "idempotency_key": "44444444-4444-4444-8444-444444444444",
  "images": [{"kind": "file", "path": "./chair.png"}],
  "target_face_level": "Medium"
}
```

要用正、背两张照片生成一个模型，可改用以下 `model.json`（目标环境须支持 Seed3D\-3.0）：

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

两种输入使用同一条命令。每个新任务请使用新的 UUID v4。

```Bash
s3dcli 3d submit --input @model.json
```

|参数 |类型 |说明 |
|---|---|---|
|`--input` |string |必填，`@<JSON_FILE_PATH>` |

|JSON 字段 |类型 |说明 |
|---|---|---|
|`idempotency_key` |string |必填，UUID v4 |
|`images` |array |必填，默认一张；Seed3D\-3.0 接受 1–6 张；支持 [输入文件与图片来源](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#input-files-and-image-sources) 中的 `file`、`asset`、`resource` 形式 |
|`images[].role` |string |仅 Seed3D\-3.0；可选值：`front_view`、`back_view`、`left_view`、`right_view`、`top_view`、`bottom_view`。省略视为正面。必须含正面且视角不可重复 |
|`seed3d_v3.geometry_quality` |string |启用多视角建模；可选 `low`、`medium`、`high`、`xhigh`、`ultra`，不与 `target_face_level` 同用 |
|`target_face_level` |string |未传 `seed3d_v3` 时必填，`Low`、`Medium` 或 `High`，注意首字母大写 |
|`topic_id` |string |可选，关联的平台 Topic ID |

生 3D 输入不使用 `settings`。若图片已经生成，可将示例中的 `images` 替换为 `[{"kind":"asset","id":"<IMAGE_ASSET_ID>"}]`，直接引用图片资产。

受理结果包含 `result.task_id`、`result.status`，以及平台返回的 `topic_id`。用 `task show <TASK_ID>` 查询进度，模型成功生成后通过资产命令查看或下载。

## 任务查询

### `task list`

查询当前用户最近的图片提交或模型产物，用于找回任务 ID。

```Bash
s3dcli task list --type image
s3dcli task list --type model
```

|参数 |类型 |说明 |
|---|---|---|
|`--type` |string |必填，`image` 或 `model` |
|`--cursor` |string |可选，仅普通用户查询图片提交历史时可用。传入上一页返回的 `result.next_cursor` |

`--type image` 每页最多返回 20 次图片提交，每条提交的 `tasks` 包含任务 ID。如果 `result.has_more` 为 `true`，将下例中的 `<NEXT_CURSOR>` 替换为本页返回的 `result.next_cursor`，用同一账号查询下一页：

```Bash
s3dcli task list --type image --cursor <NEXT_CURSOR>
```

当 `result.has_more` 为 `false` 时，已到末页。`--type model` 仅返回第一页，最多包含 20 条模型产物，每条包含 `task_id`。模型历史和 Studio Agent 会话均不支持 `--cursor`。

### `task show`

查看一个平台生成任务的状态和结果。

```Bash
s3dcli task show <TASK_ID>
```

|参数 |类型 |说明 |
|---|---|---|
|`TASK_ID` |string |必填位置参数，来自 `image submit` 或 `image multiview submit` 的 `task_ids`、`3d submit` 的 `task_id`、`task list` 或工作流结果 |

结果位于 `result.task`。检查任务状态及产物信息，受理或运行中不代表生成成功。图片的 `submission_id`、资产的 `asset_id` 都不能作为这里的任务 ID。此命令单次查询，不会等待任务完成，也不会重新提交生成。

## 资产查询与下载

### `asset list`

列出当前用户成功生成的图片、模型产物所关联的资产。

```Bash
s3dcli asset list
s3dcli asset list --type image --limit 20
s3dcli asset list --type model --limit 20 --cursor <NEXT_CURSOR>
```

最后一条的 `<NEXT_CURSOR>` 替换为上一次模型列表返回的 `result.pages.model.next_cursor`。

|参数 |类型 |说明 |
|---|---|---|
|`--type` |string |可选，`image` 或 `model`；不指定时分别读取两类各一页 |
|`--limit` |integer |可选，每类每页扫描的产物条数；默认 `20`，范围 `1..100` |
|`--cursor` |string |可选，平台返回的下一页游标；必须同时指定对应的 `--type` |

`result.items` 每项包含 `asset_id`、`type`、`creation_task_id`、`create_time`，本次取回的结果按创建时间倒序排列。`result.scope` 为 `current_user_output_assets`：该列表不包含公开素材库、上传资源或未关联成功产物的资产。

分页信息位于 `result.pages.image` / `result.pages.model`，包含 `next_cursor`、`has_more`、`scanned_outputs` 和 `returned_assets`。只扫描到成功产物才会产生资产条目，所以实际资产数可能小于 `--limit`，甚至空页仍有下一页。继续查询时保持相同账号和类型；不能把每页条数或产物数当成资产总数。

### `asset show`

查看当前用户可访问的图片或模型资产详情。

```Bash
s3dcli asset show <ASSET_ID>
```

|参数 |类型 |说明 |
|---|---|---|
|`ASSET_ID` |string |必填位置参数，来自成功任务、`asset list` 或工作流结果的资产 ID |

结果位于 `result.asset`，保留平台返回的图片或模型详情。需要保存到本地时使用 `asset download`。

### `asset download`

将已有资产下载到一个新的本地文件。

> 版本说明：`--format` 与 `--timeout` 将随公网 CLI `0.1.16` 发布，目前安装包尚未发布。已安装版本支持的参数以 `s3dcli asset download --help` 为准。

```Bash
s3dcli asset download <IMAGE_ASSET_ID> --output ./chair.png
s3dcli asset download <MODEL_ASSET_ID> --output ./chair.glb
s3dcli asset download <MODEL_ASSET_ID> --variant preview --output ./chair-preview.webp
s3dcli asset download <MODEL_ASSET_ID> --format fbx --output ./chair.fbx
s3dcli asset download <MODEL_ASSET_ID> --format obj --output ./chair.zip
s3dcli asset download <MODEL_ASSET_ID> --format usdz --output ./chair.usdz
s3dcli asset download <MODEL_ASSET_ID> --format stl --output ./chair.stl --timeout 15m
```

|参数 |类型 |说明 |
|---|---|---|
|`ASSET_ID` |string |必填位置参数，图片或模型资产 ID |
|`--output` |string |必填，新文件路径；父目录须存在，已有文件或符号链接不可覆盖 |
|`--variant` |string |可选，`original`（默认）或 `preview` |
|`--format` |string |可选，仅模型：`glb`、`fbx`、`obj`、`usdz`、`stl`；不能与 `--variant preview` 同用 |
|`--timeout` |duration |可选，转换与下载的总等待时间，默认 `10m`，须大于 0 |

|资产类型 |`original` |`preview` |
|---|---|---|
|图片 |原始图片 |同样为原始图片 |
|模型 |GLB 模型文件 |带纹理的 WebP 预览图 |

不传 `--format` 时按上表下载；指定模型格式时，优先下载已有转换结果，首次需要转换则由 Studio 创建转换任务，CLI 等待完成后下载。OBJ 返回包含模型及配套资源的 ZIP 包，请使用 `.zip` 后缀；其余分别使用 `.glb`、`.fbx`、`.usdz`、`.stl`。CLI 保留 `--output` 的文件名，不按后缀推断格式。STL 不携带颜色或纹理。

格式转换适用于网页支持转换的模型，并受同样的模型访问权限与转换限制约束。上述格式与超时参数仅适用于普通账号登录；Managed Agent 会话仍仅支持显式 `--variant preview`。

`--timeout` 是整条命令的总时限，包含资产查询、格式转换和文件下载，默认 `10m`；未指定格式的原文件和预览图下载也适用。可按需增大，例如 `--timeout 30m`。

下载上限为 5 GiB，不支持重定向或私网下载目标。转换失败、超时或中断时返回非零退出码；中断等待不会取消云端转换，可用同一命令重试以取得已有转换结果。等待命令成功后再使用目标文件。

成功结果包含 `asset_id`、`variant`、`format`、`path`、`size_bytes` 和本地文件的 `sha256`，不输出下载签名 URL。格式转换不会重新生成模型。

## 文生 3D 工作流

### `+text-to-3d`

从一段文字连续生成一张图片，再引用图片资产生成一个 3D 模型，并等待最终结果。

将下面内容保存为 `text-to-3d.json`，把 `<IMAGE_MODEL_ID>` 替换为 Studio 支持的生图模型 ID：

```json
{
  "schema_version": "studio.text-to-3d/v1",
  "prompt": "一把木质餐椅，完整主体，白色背景",
  "image": {
    "model_id": "<IMAGE_MODEL_ID>",
    "resolution": "1K",
    "ratio": "1:1",
    "output_format": "png"
  },
  "model": {"face_level": "medium"}
}
```

```Bash
s3dcli +text-to-3d --input @text-to-3d.json --timeout 20m
```

|参数 |类型 |说明 |
|---|---|---|
|`--input` |string |新工作流的 JSON 文件，使用 `@FILE`；与 `--resume` 二选一 |
|`--resume` |string |已有工作流的 `run_id`；与 `--input` 互斥 |
|`--timeout` |duration |可选，总执行时限，包含网络请求；默认 `20m`，须大于 0 且不超过 `24h` |

|JSON 字段 |类型 |说明 |
|---|---|---|
|`schema_version` |string |必填，固定为 `studio.text-to-3d/v1` |
|`prompt` |string |必填，非空 UTF\-8 文本，最多 12 KiB |
|`image.model_id` |string |必填，Studio 生图模型 ID |
|`image.resolution` |string |可选，默认 `1K`；可选值同 [image submit](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#image-submit) |
|`image.ratio` |string |可选，默认 `1:1`；可选值同 [image submit](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#image-submit) |
|`image.output_format` |string |可选，默认 `png`；可选值同 [image submit](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-generation-and-assets#image-submit) |
|`model.face_level` |string |可选，`low`、`medium` 或 `high`，默认 `medium`；此处使用小写 |

输入文件也遵循 64 KiB、无未知或重复字段的规则。工作流固定生成一张图片，不接受 `count`；两阶段的幂等键由 CLI 创建，无需在输入中提供。

生成可能计费。此命令每 10 秒查询进度，超时或 Ctrl\-C 仅停止本地等待，不取消云端任务。保留输出中的 `run_id`，使用同一账号和用户恢复：

```Bash
s3dcli +text-to-3d --resume <RUN_ID> --timeout 20m
```

进度文件位于 `~/.s3dcli/workflows/<RUN_ID>.json`，恢复需要该文件仍存在。恢复会查询已受理阶段，并可能继续提交尚未开始的 3D 阶段，因此也可能产生新的生成费用。若只想查询已知任务，用 `task show <TASK_ID>`。

成功输出的 `result` 包含 `run_id`、两阶段状态和资产详情。失败或暂停返回非零退出码，并在错误结果中保留已知进度。提交结果未知或阶段失败时不会自动重新提交；遇到 `WORKFLOW_SUBMISSION_UNKNOWN` 应先排查原任务，不应通过新建工作流规避。

工作流不会自动下载模型；成功后用 `asset download <MODEL_ASSET_ID> --output ./chair.glb` 保存。已有模型可继续使用 [SimReady 命令](https://ark.volcengine.com/region:cn-beijing/docs/seed3d-studio-cli-simready) 构建仿真资产。
