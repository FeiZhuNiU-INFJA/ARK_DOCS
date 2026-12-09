# Seed3D 3.0 API 参数说明（申请权限时填写对接销售+公司名）

> **提前接入说明：开通模型权限后，可用方舟 API Key 通过 HTTP 创建和查询任务。**
>
> [飞书原文](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue) · 原文版本：936。保留正文、参数表和调用示例；插图保留说明，原图见飞书。

> 本文档面向 Seed3D 3.0 API 提前接入客户，说明说明模型能力和接口的请求参数、响应参数与使用限制。
> **模型正式发布前，参数配置信息可能发生变动，最终以官网公开文档为准。**

## 一、模型能力

Seed3D 3.0 支持**图生白模、图生带纹理模型、白模贴纹理**，新增多视角输入、五档几何质量、目标面数、表面细节和纹理分辨率控制。

### 能力对比

| 类别 | 项目 | Seed3D 3.0 | Seed3D 2.0 |
| --- | --- | --- | --- |
| 模型能力 | Model ID | `doubao-seed3d-3-0-261128` | `doubao-seed3d-2-0-260328` |
| 模型能力 | 图生白模 | ✅ 支持 根据 1～6 张不同视角图生成不带纹理的几何模型 | ❌ 不支持 |
| 模型能力 | 图生带纹理模型 | ✅ 支持 根据 1～6 张不同视角图生成带纹理的几何模型 | ✅ 支持 根据 1 张图片生成带纹理和 PBR 材质的几何模型 |
| 模型能力 | 白模贴纹理 | ✅ 支持 输入 1 个 glb 白模和 1～6 张不同视角图，为白模生成纹理 | ❌ 不支持 |
| 产物规格 | [几何质量（geometry_quality）](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#AIpKdpg8QoFdUTxhlGUcv7knnab) | `low`、`medium`、`high`、`xhigh`、`ultra` 仅图生白模、图生带纹理模型任务支持配置 档位越高，几何质量越高，详见参数 [`geometry_quality`](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#AIpKdpg8QoFdUTxhlGUcv7knnab) | ❌ 不支持 |
| 产物规格 | [几何表面细节风格（geometry_detail）](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#JOHIdROXkohQWhx89CIclkzlnZe) | `smooth`（平滑表面）、`micro`（微细节表面） 仅当几何质量为 `high`、`xhigh`、`ultra` 三档时支持配置 | ❌ 不支持 |
| 产物规格 | [目标面数（face）](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#ZNF2dlW1copLmnxiYONcqm8qnSh) | 1 万～350 万（整数） 仅图生白模、图生带纹理模型任务支持配置 不同档位对应的范围不同，详见参数 [`face`](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#ZNF2dlW1copLmnxiYONcqm8qnSh)；不再支持`subdivision_level` | `high`（10 万）、`medium`（50 万）、`low`（100 万） 通过 `subdivision_level` 控制 |
| 产物规格 | [纹理分辨率（texture_resolution）](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#VE1SdjA3LoFI9mxncCLckB3MnIe) | `4k`、`8k` 仅图生带纹理模型、白模贴纹理任务支持 | ❌ 不支持 |
| 产物规格 | [UV 布局复用（preserve_uv）](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#L1fKdSsDoo2rYzxzA7ScQihwn5b) | `true`（沿用白模自带的 UV） 、`false`（重新生成 UV） 仅白模贴纹理任务支持配置 | ❌ 不支持 |
| 产物规格 | [模型文件格式（file_format）](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#GID6dPLlPob9JUxUgfLcVIIJnGd) | - 图生白模：glb、usdz、usd、fbx、obj、3mf、stl。 - 图生带纹理模型、白模贴纹理：glb、usdz、usd、fbx、obj、3mf。 | glb、obj、usd、usdz |

### 任务类型选择

Seed3D 3.0 根据输入素材和目标产物区分三类任务，通过`content` 数组中输入项的`type` 、`role` 等参数指定任务类型。下表汇总各任务的判定规则、输入和输出，帮助您选择任务类型。

#### 模型生成

##### 图生白模

**判定规则**：参考图配置：
- 主参考图（必选）：提供 1 张主参考图，作为物体的主参考图，将其 `content[].role` 设置为 `front_view`。

- 补充参考图（可选）：可提供左视图（`left_view`）、右视图（`right_view`）、顶视图（`top_view`）、底视图（`bottom_view`）和后视图（`back_view`），并将各图片的 `content[].role` 设置为对应值。

- 每种视角最多提供 1 张且需作为独立图片传入，不支持将多个视角拼接在同一张图片中输入。

- 所有参考图需展示同一物体，各视角按其相对于主参考图的视角设置。

- 每张参考图对应的 `content[].type` 均设置为 `image_url`。

参数配置：
- `texture` 为 `false`。

**输入**：1～6 张不同视角图。

**输出**：不带纹理的几何模型（白模）。

##### 图生带纹理模型

**判定规则**：参考图配置：
- 主参考图（必选）：提供 1 张主参考图，作为物体的主参考图，将其 `content[].role` 设置为 `front_view`。

- 补充参考图（可选）：可提供左视图（`left_view`）、右视图（`right_view`）、顶视图（`top_view`）、底视图（`bottom_view`）和后视图（`back_view`），并将各图片的 `content[].role` 设置为对应值。

- 每种视角最多提供 1 张且需作为独立图片传入，不支持将多个视角拼接在同一张图片中输入。

- 所有参考图需展示同一物体，各视角按其相对于主参考图的视角设置。

- 每张参考图对应的 `content[].type` 均设置为 `image_url`。

参数配置：
- `texture` 为 `true`。

**输入**：1～6 张不同视角图。

**输出**：带纹理的几何模型。

#### 纹理生成

##### 白模贴纹理

**判定规则**：白模输入配置：
- `content[].type` 为 `file_url`，且对应的`content[].role` 为 `mesh_to_texture`。

参考图配置：
- 主参考图（必选）：提供 1 张主参考图，作为物体的主参考图，将其 `content[].role` 设置为 `front_view`。

- 补充参考图（可选）：可提供左视图（`left_view`）、右视图（`right_view`）、顶视图（`top_view`）、底视图（`bottom_view`）和后视图（`back_view`），并将各图片的 `content[].role` 设置为对应值。

- 每种视角最多提供 1 张且需作为独立图片传入，不支持将多个视角拼接在同一张图片中输入。

- 所有参考图需展示同一物体，各视角按其相对于主参考图的视角设置。

- 每张参考图对应的 `content[].type` 均设置为 `image_url`。

**输入**：1 个 GLB 白模 + 1～6 张不同视角图。

**输出**：带纹理的几何模型。

## 二、接口信息

| 类别 | 项目 | 说明 |
| --- | --- | --- |
| 接口地址 | 创建任务（Create） | `POST` `https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks` |
| 接口地址 | 查询任务（Get） | `GET` `https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks/{id}` |
| 接口地址 | 查询列表（List） | `GET` `https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks` |
| 接口地址 | 取消或删除（Delete） | `DELETE` `https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks/{id}` |
| Model ID |  | `doubao-seed3d-3-0-261128` |
| 鉴权方式 |  | API Key（[获取 API Key](https://console.volcengine.com/ark/region:ark+cn-beijing/apiKey)） |
| 响应方式 |  | 异步任务： - Create 返回任务 ID，不直接返回模型文件。 - 使用 Get 查询任务状态；任务成功后下载产物压缩包。 |

## 三、创建任务（Create）

`POST https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks`

提交图片或白模，创建一个异步生成任务。请求被受理后返回任务 ID，生成进度与产物通过 Get 查询。

### 请求参数

> 以下参数通过 JSON 请求体（JSON Body）传入。

#### 模型参数

##### `model`

类型：String；可选 / 必选：必选；默认值：—

模型 ID 或 Endpoint ID。模型 ID：`doubao-seed3d-3-0-261128`。

示例：

```json
{
  "model": "doubao-seed3d-3-0-261128"
}
```

#### content：输入信息

`content` 是输入对象列表，按输入对象类型组织为图片信息和白模文件信息。每项的 `type` 标识输入对象类型，`role` 标识素材用途；本次任务类型由输入组合、`role` 和 `texture` 等共同确定。各任务所需的输入组合、数量及必填条件见下方 `content` 描述

##### `content`

类型：Object[]；可选 / 必选：必选；默认值：—

输入给模型生成或处理 3D 模型的信息，支持图片、白模文件两类输入。输入项无需按固定顺序排列。
各任务类型的输入要求如下：
- 图生白模：1–6 张不同视角图，主参考视图（`front_view`）必传；同时指定`texture=false`。

- 图生带纹理模型：1–6 张不同视角图，主参考视图（`front_view`）必传；同时指定`texture=true`。

- 白模贴纹理：1–6 张不同视角图，主参考视图（`front_view`）必传，同时需提供 1 个 `role=mesh_to_texture` 的白模。

示例：

```json
{
  "content": [
    {
      "type": "image_url",
      "image_url": {
        "url": "<FRONT_IMAGE_URL>"
      },
      "role": "front_view"
    }
  ]
}
```

#### 图片信息

用于图生白模、图生带纹理模型、白模贴纹理任务的视角图。`type` 固定为 `image_url`，通过 `role` 指定视角。

##### `content[].type`

类型：String；可选 / 必选：必选；默认值：—

输入内容的类型，此处固定为 `image_url`。

示例：

图生白模

```json
{
  "model": "doubao-seed3d-3-0-261128",
  "content": [
    {
      "type": "image_url",
      "image_url": {
        "url": "<FRONT_IMAGE_URL>"
      },
      "role": "front_view"
    }
  ],
  "texture": false,
  "geometry_quality": "medium"
}
```

图生带纹理模型

```json
{
  "model": "doubao-seed3d-3-0-261128",
  "content": [
    {
      "type": "image_url",
      "image_url": {
        "url": "<FRONT_IMAGE_URL>"
      },
      "role": "front_view"
    }
  ],
  "texture": true,
  "geometry_quality": "medium"
}
```

白模贴纹理

```json
{
  "model": "doubao-seed3d-3-0-261128",
  "content": [
    {
      "type": "file_url",
      "file_url": {
        "url": "<MESH_GLB_URL>"
      },
      "role": "mesh_to_texture"
    },
    {
      "type": "image_url",
      "image_url": {
        "url": "<FRONT_IMAGE_URL>"
      },
      "role": "front_view"
    }
  ]
}
```

##### `content[].image_url`

类型：Object；可选 / 必选：`type=image_url`时必选；默认值：—

输入给模型的图片对象。

##### `content[].image_url.url`

类型：String；可选 / 必选：`type=image_url`时必选；默认值：—

参考图对象，支持图片 URL 或 Base64。
- 图片 URL：公网可访问的图片 URL。

- Base64 编码：请遵循此格式 `data:image/<图片格式>;base64,<Base64 编码>`。注意 `<图片格式>` 需小写，如 `data:image/png;base64,<base64_image>`。

传入单张图片要求：

- 格式：jpeg、png、webp、bmp、tiff、gif（多帧图片仅处理首帧）

- 宽高比（宽/高）：[0.4, 2.5]

- 宽高长度（px）：[300, 6000]

- 大小：单张图片小于 30 MB。请求体大小不超过 64 MB。大文件请勿使用 Base64 编码。

##### `content[].role`

类型：String；可选 / 必选：可选；默认值：`front_view`

标识图片的视角或用途。
图生白模、图生带纹理模型、白模贴纹理任务中，`role` 用于标识图片的视角。
多视角输入时，必须先选择一张图片作为主参考视图 （`front_view`），并以该视图对应的观察位置作为基准，设置 其他视角图的`role`。可选值：
- `front_view`：选定的主参考视图。

`front_view` 不必是物体通常意义上的“正面”。建议将最希望准确还原的视角设为主参考视图，其他视角以该视图对应的观察位置为基准设置。

- `back_view`：从参考位置绕物体移动 180° 后看到的视图。

- `left_view`：物体保持不动，观察者从主参考位置向左绕物体移动 90° 后看到的视图。

- `right_view`：物体保持不动，观察者从主参考位置向右绕物体移动 90° 后看到的视图。

- `top_view`：从物体正上方向下看的视图。

- `bottom_view`：从物体正下方向上看的视图。
图注更新.png（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）
说明

- 主参考视图（`front_view`）必传，其他视图可按需补充。输入项无需按固定顺序排列。

- 每个视角仅支持 1 张且需作为独立图片传入，不支持将多个视角拼接在同一张图片中输入；未指定时，默认按 `front_view`处理。

- 若传入 2 张或以上相同 `role` 的图片，接口将报错。多张图片均省略 `role` 时，会全部按 `front_view` 处理并触发重复视角限制而报错。

#### 白模文件信息

用于白模贴纹理任务的白模输入。`type` 固定为 `file_url`，`role` 设为 `mesh_to_texture`。

##### `content[].type`

类型：String；可选 / 必选：必选；默认值：—

输入内容的类型，此处固定为 `file_url`。

示例：

白模贴纹理

```json
{
  "model": "doubao-seed3d-3-0-261128",
  "content": [
    {
      "type": "file_url",
      "file_url": {
        "url": "<MESH_GLB_URL>"
      },
      "role": "mesh_to_texture"
    },
    {
      "type": "image_url",
      "image_url": {
        "url": "<FRONT_IMAGE_URL>"
      },
      "role": "front_view"
    }
  ]
}
```

##### `content[].file_url`

类型：Object；可选 / 必选：`type=file_url`必选；默认值：—

输入给模型的文件（白模）对象。

##### `content[].file_url.url`

类型：String；可选 / 必选：`type=file_url` 时必选；默认值：—

模型文件（白模）对象，仅支持 URL，不支持 Base64。
- 模型文件 URL：公网可访问的模型文件 URL。

传入模型文件要求：

- 格式：glb

- 大小：小于 200 MB

- 面数：
- 推荐范围：[300 , 2000000]

- 上限：3500000

- 包含的 mesh 文件个数上限：30

- 纹理信息：若输入白模自带纹理，模型将自动忽略

##### `content[].role`

类型：String；可选 / 必选：`type=file_url` 时必选；默认值：—

标识白模文件的用途。可选值：
- `mesh_to_texture`：白模贴纹理。

#### 其他请求参数

以下字段位于请求体顶层，与 `model`、`content` 同级。

#### 几何生成控制（仅图生白模、图生带纹理模型支持配置）

##### `texture`

类型：Boolean；可选 / 必选：可选；默认值：`true`

3.0 新增：几何 / 纹理任务切换。

控制图生模型任务是否带纹理。可选值：
- `true`：生成带纹理的几何模型。

- `false`：生成不带纹理的几何模型（白模）。

说明：

白模贴纹理任务不支持该参数，传入报错。

示例：

```json
{
  "texture": false
}
```

##### `geometry_quality`

类型：String；可选 / 必选：图生白模、图生带纹理模型任务 必选；默认值：—

3.0 新增：几何模型质量控制

控制几何模型的生成质量与细节丰富度。档位越高，模型的结构完整度与表面精度越高，生成耗时也相应增加。可选值：
- `low`：优先保证生成效率，适用于白模参考、移动端非游戏展示和游戏非核心道具等简单资产。

- `medium`：兼顾细节表现与表面规整度，适用于广告素材、产品 3D 原型和 XR 内容等常规资产。

- `high`：注重复杂结构与局部细节的还原，适用于 3A 游戏的核心角色、电影级原型和品牌展示等高质量资产。

- `xhigh`：强化复杂结构与大量细小细节的还原，适用于 3D 打印、数字雕刻、电子收藏品和电影特写渲染等高细节资产。

- `ultra`：兼顾整体结构与更高的局部精度，适用于精细角色的服饰、建筑群或街区等大型场景的门窗、栏杆与装饰，以及带小字、浮雕或细密纹饰的物体。

说明：

- 不同档位对应的几何生成 Token 用量及单次费用不同，详见 [计费说明](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#share-TZQUd3XqtoSagvxfqpscg6Smnbg)。

- 图生白模、图生带纹理模型任务必须配置；其余任务类型传参报错

- `high`、`xhigh`、`ultra`档位额外支持通过 `geometry_detail` 进一步指定表面复杂度

示例：

```json
{
  "geometry_quality": "high"
}
```

##### `geometry_detail`

类型：String；可选 / 必选：条件可选；默认值：`micro`

3.0 新增：高质量档位的表面细节控制

控制模型的表面细节风格。`geometry_quality` 的进阶细分选项，用于在高质量档位下进一步控制模型在表面规整度与高频细节的侧重。可选值：
- `smooth`：表面更规整平滑，适合追求干净拓扑的资产

- `micro`：保留更多高频微观细节，适合追求真实质感的资产

说明：

仅当 `geometry_quality` 为 `high`、`xhigh` 或 `ultra` 时支持，其余档位时传入报错。

示例：

```json
{
  "geometry_detail": "smooth"
}
```

##### `face`

类型：Integer；可选 / 必选：可选；默认值：—

3.0 新增：目标面数控制，替代原有参数 subdivision_level。

指定输出几何模型的目标面数。取值必须落在所选 `geometry_quality` 档位对应的允许区间内，超出区间将报错。各档位允许区间与默认值：
- low：`[10000, 500000]`，默认 `300000`

推荐面数：100,000～500,000

- medium：`[30000, 1000000]`，默认 `500000`

推荐面数：300,000～1,000,000

- high：`[30000, 2000000]`，默认 `1500000`

推荐面数：1,000,000～2,000,000

- xhigh：`[1500000, 2500000]`，默认 `2000000`

- ultra：`[2000000, 3500000]`，默认 `2500000`

说明：

- Seed3D 3.0 不再支持 `subdivision_level` 参数，需通过 `face` 指定目标面数。

- 面数越高，几何细节越精细，文件体积相应增加；实际输出面数可能因几何质量档位与模型结构在目标值附近浮动。

- 仅图生白模、图生带纹理模型任务支持；其余任务类型传参报错

示例：

```json
{
  "face": 1500000
}
```

#### 纹理生成控制（仅白模贴纹理、图生带纹理模型支持配置）

##### `texture_resolution`

类型：String；可选 / 必选：可选；默认值：`4k`

3.0 新增：纹理分辨率控制

控制生成纹理贴图的分辨率，分辨率越高贴图细节越清晰。可选值：
- `4k`：标准分辨率，生成更快，适用大多数场景。

- `8k`：高分辨率，贴图细节更丰富，适用对纹理精度要求高的资产。

说明：

仅图生带纹理模型、白模贴纹理任务支持；其余任务类型传参报错

示例：

```json
{
  "texture_resolution": "8k"
}
```

##### `preserve_uv`

类型：Boolean；可选 / 必选：可选；默认值：`false`

3.0 新增：输入 UV 复用控制

是否复用输入模型已有的 UV 布局（用于确定纹理与模型表面的对应关系）。可选值：
- `true` ：沿用输入模型已有的 UV 布局生成纹理，便于与已有素材衔接。

- `false` ：重新生成新的 UV 布局。

说明：

- 仅白模贴纹理任务支持；其余任务类型传参报错。

- 若传入的白模不包含有效 UV 信息时，即使参数配置为 `true` ，模型仍会按标准流程重新生成 UV。

示例：

```json
{
  "preserve_uv": true
}
```

#### 输出设置

##### `file_format`

类型：String；可选 / 必选：可选；默认值：`glb`

3.0 新增格式： fbx / 3mf；白模文件额外支持 stl。

指定输出几何模型的文件格式。可指定的文件格式与任务类型有关：
- 图生白模任务，可选值：`glb` / `usdz` / `usd` / `fbx` / `obj` / `3mf` / `stl`

- 图生带纹理模型、白模贴纹理任务，可选值：`glb` / `usdz` / `usd` / `fbx` / `obj` / `3mf`

说明

- 指定的文件格式与任务类型不匹配时，接口将报错。

- 模型会自动将生成产物打包为 .zip 格式文件，该参数用于指定压缩包内的模型文件格式。

示例：

```json
{
  "file_format": "glb"
}
```

#### 通用任务控制

##### `callback_url`

类型：String；可选 / 必选：可选；默认值：—

填写本次生成任务结果的回调通知地址。当生成任务有状态变化时，方舟将向此地址推送 POST 请求。
回调请求内容结构与 [查询任务API](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#VKUFd75I0oiChlxYLhAcLtNAnbg) 的返回体一致。
回调返回的 status 包括以下状态：
- `queued`：排队中。

- `running`：任务运行中。

- `succeeded`： 任务成功。（如发送失败，即5秒内没有接收到成功发送的信息，回调三次）

- `failed`：任务失败。（如发送失败，即5秒内没有接收到成功发送的信息，回调三次）

- `expired`：任务超时，即任务处于运行中或排队中状态超过过期时间。可通过 execution_expires_after 字段设置过期时间。

示例：

```json
{
  "callback_url": "https://example.com/ark/callback"
}
```

##### `execution_expires_after`

类型：Integer；可选 / 必选：可选；默认值：`172800`

任务超时阈值。指定任务提交后的过期时间（单位：秒），从 `created at` 时间戳开始计算。
取值范围：`[3600，259200]`。

示例：

```json
{
  "execution_expires_after": 172800
}
```

##### `priority`

类型：Integer；可选 / 必选：可选；默认值：`0`

设置当前请求的执行优先级，决定其在队列中的排序位置。
取值范围：`[0，9]`，数值越大，优先级越高。
默认情况下，请求按 FIFO（First In, First Out，先进先出）顺序执行。设置较高优先级后，该请求将插队到同 Endpoint（推理接入点）下所有低优先级请求之前。
说明

- 相同优先级的请求之间仍按 FIFO 排序。

- 优先级仅影响排队顺序，不会中断正在执行中（status=running）的任务。

- 优先级仅在同一 Endpoint 内生效，不影响其他 Endpoint。

示例：

```json
{
  "priority": 0
}
```

##### `service_tier`

类型：String；可选 / 必选：可选；默认值：`default`

指定处理本次请求的服务等级类型，当前仅支持在线推理。
- `default`：在线推理模式，RPM 和并发数配额较低，适合对推理时效性要求较高的场景。

说明

不支持修改已提交任务的服务等级。

示例：

```json
{
  "service_tier": "default"
}
```

##### `safety_identifier`

类型：String；可选 / 必选：可选；默认值：—

终端用户的唯一标识符，用于协助平台检测您的应用中可能违反火山方舟使用政策的用户。该标识符为英文字符串，需保证对单个用户固定且唯一，长度不超过 64 个字符。
推荐传入对用户名、用户 ID 或邮箱进行哈希处理后生成的字符串，避免泄露用户隐私信息。

示例：

```json
{
  "safety_identifier": "sha256_user_abc123"
}
```

### 响应参数

| 参数 | 子参数 | 类型 | 描述 |
|-|-|-|-|
| `id` | — | String | 生成任务 ID，后续通过该 ID 查询任务状态与产物。   生成任务 ID 有效期为 7 天，从 `created_at` 时间戳开始计算，超时后将自动失效。 |

## 四、查询任务（Get）

`GET https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks/{id}`

根据 Create 任务返回的任务 ID 查询状态、实际生效参数和生成结果；任务成功后，可在`content.file_url`处下载产物压缩包。仅支持查询最近 7 天的任务，查询窗口为 `[T−7 天, T)`，其中 `T` 为请求发起时刻的 UTC Unix 时间戳。

### 请求参数

> 以下参数通过 URL 路径（Path）传入，用任务 ID 替换接口路径中的 `{id}`。

| 参数 | 子参数 | 类型 | 可选 / 必选 | 默认值 | 描述（仅针对 Seed3D 3.0 模型） |
|-|-|-|-|-|-|
| `id` | — | String | 必选 | — | 需要查询的生成任务 ID。替换接口路径中的 {id}。 |

### 响应参数

#### 任务信息

##### `id`

类型：String

生成任务 ID。

##### `model`

类型：String

实际使用的模型名称和版本。

##### `status`

类型：String

任务状态。
- `queued`：任务排队中。

- `running`：任务运行中。

- `cancelled`：任务已取消。取消状态 24h 自动删除（只支持 `queued` 状态的任务被取消）。

- `succeeded`：任务成功。

- `failed`：任务失败。

- `expired`：任务超时。

##### `created_at`

类型：Integer

任务创建时间的 Unix 时间戳（秒）。

##### `updated_at`

类型：Integer

任务最后更新时间的 Unix 时间戳（秒）。

##### `service_tier`

类型：String

实际处理任务使用的服务等级。

##### `execution_expires_after`

类型：Integer

任务提交后的过期时间。任务超过该时间未完成会被自动终止，并标记为 `expired` 状态。

##### `priority`

类型：Integer

当前任务的执行优先级，与创建任务时设置的 `priority` 一致。

##### `safety_identifier`

类型：String

终端用户的唯一标识符。若创建任务时设置了该参数，接口会原样返回此信息。

#### 生成结果

##### `content`

类型：Object

3D 生成任务输出内容。

##### `content.file_url`

类型：String

生成的 3D 文件 URL。
说明：

- URL 有效期 24 小时，下载次数上限 100 次。

- 模型会自动将生成的 3D 文件打包为 .zip 格式以供下载，压缩包内文件的格式与创建任务时所指定的格式一致。

- 推荐配置火山引擎 TOS 提供的数据订阅功能，将您的模型推理产物自动转存到自己的 TOS 桶中，便于长期备份或二次加工。详细介绍请参见 [TOS 数据订阅](https://docs.volcengine.com/docs/torch-object-storage/data-subscription?lang=zh)。

#### 参数实际生效值

##### `geometry_quality`

类型：String

本次任务实际采用的几何生成档位。取值为 `low`、`medium`、`high`、`xhigh`、`ultra`。仅图生白模、图生带纹理模型任务返回。

##### `texture_resolution`

类型：String

本次任务实际采用的纹理分辨率。取值为 `4k` 或 `8k`，仅图生带纹理模型、白模贴纹理任务成功时返回。

##### `file_format`

类型：String

生成的 3D 模型文件格式。

#### 用量与错误信息

##### `usage`

类型：Object

本次任务的计量用量信息。
图生白模、图生带纹理模型、白模贴纹理返回总 token 及几何、纹理分项明细。

##### `usage.completion_tokens`

类型：Integer

生成部分的计量 token 总数。
`completion_tokens` = `completion_tokens_details.geometry_tokens` + `completion_tokens_details.texture_tokens`
几何生成、纹理生成按各自计费项分别结算，不能用总 token 乘单一单价计算整次任务费用。

##### `usage.completion_tokens_details`

类型：Object

生成计量 token 的分项明细。
- 适用任务：图生白模、图生带纹理模型、白模贴纹理。

- 包含字段：`geometry_tokens`、`texture_tokens`。

- 未涉及的分项返回 0，不省略字段。

- 未返回该对象不表示总用量为 0。

##### `usage.completion_tokens_details.geometry_tokens`

类型：Integer

几何生成部分的计量 token 数。
返回规则
- 图生白模、图生带纹理模型：按实际生效的 `geometry_quality` 档位返回计量值，详见 [计费说明](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#JqxldJUUToccKfxP8SUcciE3ndc)。

- 白模贴纹理：返回 0。

##### `usage.completion_tokens_details.texture_tokens`

类型：Integer

纹理生成部分的计量 token 数。
返回规则
- 白模贴纹理、图生带纹理模型：按实际生效的 `texture_resolution` 档位返回计量值，详见 [计费说明](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#JqxldJUUToccKfxP8SUcciE3ndc)。

- 图生白模：返回 0。

##### `usage.total_tokens`

类型：Integer

本次任务的计量 token 总数。
当前不统计输入 token，`total_tokens` = `completion_tokens`。

##### `error`

类型：Object

错误信息。

##### `error.code`

类型：String

错误码。

##### `error.message`

类型：String

错误提示信息。

## 五、查询任务列表（List）

`GET https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks`

查询指定接入点下的 Seed3D 3.0 生成任务，支持按任务状态、服务等级筛选，并使用游标分页。仅支持查询最近 7 天的任务，查询窗口为 `[T−7 天, T)`，其中 `T` 为请求发起时刻的 UTC Unix 时间戳。

> **迁移提醒**
> Seed3D 3.0 仅支持 **新版的 List 接口配置，详见下方参数表**。若您此前使用 Seed3D 2.0 的 [List 接口配置](https://ark.volcengine.com/region:cn-beijing/docs/get-3d-generation-task-list-api)，升级模型时需同步调整请求参数和响应解析：
> - **查询范围**：将 `filter.model` 改为 Query 顶层必填参数 `model`，取值见下方参数说明。
> - **分页方式**：使用 `after` 游标分页，替代原有的 `page_num` 页码分页。首次查询不传 `after`；若响应中的 `has_more` 为 `true`，将该响应的 `last_id` 作为下一次请求的 `after`，继续查询，直到 `has_more` 为 `false`。每次最多返回的任务数量由 `limit` 指定，替代原有的 `page_size`。
> - **状态筛选**：将 `filter.status` 改为 `filter.statuses`，并支持查询多个状态下的任务。
> - **指定任务查询**：不再支持 `filter.task_ids`精确查询指定任务。
> - **响应解析**：从 `data` 读取任务列表，替代原有 `items`；通过 `has_more` 判断是否继续翻页。
> - **任务总数**：不再返回精确总数 `total`。

### 请求参数

> 以下参数通过 URL Query 传入。

#### 查询范围与分页

##### `model`

类型：String；可选 / 必选：必选；默认值：—

指定要查询的推理接入点（Endpoint）ID。
说明

可在控制台 [在线推理] → [自定义推理接入点] 页面复制推理接入点 ID (格式为 `ep-` 开头的字符串)，或通过创建推理接入点接口获取。

##### `limit`

类型：Integer；可选 / 必选：可选；默认值：20

每次请求最多返回的任务数量。取值范围：`[1，100]`。

##### `after`

类型：String；可选 / 必选：可选；默认值：—

指定本次查询的起始位置。传入上一次 List 响应中的 `last_id`，从该任务之后继续查询。首次查询时省略。
分页步骤与注意事项

- 首次查询：传入 `model`，按需设置 `limit`、筛选条件和 `order`，省略 `after`。

- 继续查询：若 `has_more=true`，将响应中的 `last_id` 作为下一次请求的 `after`。

- 结束查询：若 `has_more=false`，停止翻页。

注意

- 连续翻页时保持相同的 API Key、`model`、筛选条件和排序方向。

- `after` 对应的任务已删除或超出最近 7 天的查询范围时，接口报错。

##### `order`

类型：String；可选 / 必选：可选；默认值：desc

按任务创建时间 `created_at` 排序。
- `desc`：从新到旧。

- `asc`：从旧到新。

#### 筛选条件

##### `filter`

类型：Object；可选 / 必选：可选；默认值：—

任务筛选条件。

##### `filter.statuses`

类型：String[]；可选 / 必选：可选；默认值：—

按任务状态筛选。
- `queued`：任务排队中。

- `running`：任务运行中。

- `cancelled`：任务已取消。

- `succeeded`：任务成功。

- `failed`：任务失败。

支持同时指定多个状态，每个状态分别使用`filter.statuses[]` 参数传入，例如 ：`filter.statuses[]=queued&filter.statuses[]=running`。

##### `filter.service_tier`

类型：String；可选 / 必选：可选；默认值：default

按处理任务使用的服务等级筛选。
Seed3D 3.0 仅支持 `default`。

### 响应参数

#### 分页

##### `first_id`

类型：String / Null

本页第一个任务的 ID。`data` 为空时为 `null`。

##### `last_id`

类型：String / Null

本页最后一个任务的 ID，作为下一页请求的 `after` 传入。`data` 为空时为 `null`。

##### `has_more`

类型：Boolean

是否还有下一页。`false` 表示已到末页；`data` 为空时为 `false`。

#### 任务列表

##### `data`

类型：Object[]

生成任务列表，仅包含当前 API Key 有权访问且匹配筛选条件的任务。无匹配任务时为空数组 `[]`。

##### `data[].id`

类型：String

生成任务 ID，可作为翻页请求的 `after` 游标。

##### `data[].model`

类型：String

任务实际使用的模型名称与版本。Agent Plan 场景返回不带版本号的模型名称（virtual model ID）。

##### `data[].content`

类型：Object

任务产物信息。请及时保留产物信息，产物链接过期后不再重新签发。

##### `data[].service_tier`

类型：String

服务等级。

##### `data[].status`

类型：String

任务状态：`queued` / `running` / `cancelled` / `succeeded` / `failed`。

##### `data[].created_at`

类型：Integer

任务创建时间的 Unix 时间戳，单位：秒。

##### `data[].updated_at`

类型：Integer

任务状态更新时间的 Unix 时间戳，单位：秒。

##### `data[].usage`

类型：Object

本次请求的用量信息，不同模型的用量字段存在差异。

#### 错误信息

##### `data[].error`

类型：Object

错误提示信息。任务成功时返回 `null`，任务失败时返回错误数据。

##### `data[].error.code`

类型：String

错误码。

##### `data[].error.message`

类型：String

错误提示信息。

### 调用示例

List 接口使用游标分页查询任务列表，调用流程如下：

1. 首次查询时指定接入点、每页数量和排序方向，省略 `after`，从响应的 `data` 读取当页任务。
2. 若 `has_more=true`，将响应中的 `last_id` 作为下一次请求的 `after`，保持相同查询条件继续翻页；`has_more=false` 时结束。

- 首次查询任务列表

将 `<ENDPOINT_ID>` 替换为待查询的推理接入点 ID（ep- 开头）。首次查询不传 `after`，以下示例每页最多返回 2 条任务，并按创建时间从新到旧排列。

请求示例：

```bash
curl -X GET "https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks?model=<ENDPOINT_ID>&limit=2&order=desc" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

响应示例：

```json
{
  "data": [
    {
      "id": "<TASK_ID_1>",
      "model": "doubao-seed3d-3-0-261128",
      "content": {
        "file_url": "<OUTPUT_ZIP_URL_1>"
      },
      "service_tier": "default",
      "status": "succeeded",
      "created_at": 1796030400,
      "updated_at": 1796030520,
      "usage": {
        "completion_tokens": 18000,
        "completion_tokens_details": {
          "geometry_tokens": 18000,
          "texture_tokens": 0
        },
        "total_tokens": 18000
      },
      "error": null
    },
    {
      "id": "<TASK_ID_2>",
      "model": "doubao-seed3d-3-0-261128",
      "content": {
        "file_url": "<OUTPUT_ZIP_URL_2>"
      },
      "service_tier": "default",
      "status": "succeeded",
      "created_at": 1796029800,
      "updated_at": 1796029920,
      "usage": {
        "completion_tokens": 58000,
        "completion_tokens_details": {
          "geometry_tokens": 34000,
          "texture_tokens": 24000
        },
        "total_tokens": 58000
      },
      "error": null
    }
  ],
  "first_id": "<TASK_ID_1>",
  "last_id": "<TASK_ID_2>",
  "has_more": true
}
```

- 继续查询下一页

从步骤 1 响应的 `data` 读取当页任务。若 `has_more=true`，将上一页的 `last_id` 原值传入 `after`（此处为`<TASK_ID_2>`）继续查询。

请求示例：

```bash
curl -X GET "https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks?model=<ENDPOINT_ID>&limit=2&order=desc&after=<TASK_ID_2>" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

响应示例：

```json
{
  "data": [
    {
      "id": "<TASK_ID_3>",
      "model": "doubao-seed3d-3-0-261128",
      "content": {
        "file_url": "<OUTPUT_ZIP_URL_3>"
      },
      "service_tier": "default",
      "status": "succeeded",
      "created_at": 1796029200,
      "updated_at": 1796029320,
      "usage": {
        "completion_tokens": 24000,
        "completion_tokens_details": {
          "geometry_tokens": 0,
          "texture_tokens": 24000
        },
        "total_tokens": 24000
      },
      "error": null
    }
  ],
  "first_id": "<TASK_ID_3>",
  "last_id": "<TASK_ID_3>",
  "has_more": false
}
```

## 六、取消或删除任务（Delete）

`DELETE https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks/{id}`

对指定任务发起取消或删除操作。取消执行与删除任务记录是不同操作，允许的操作取决于当前任务状态。

### 请求参数

> 以下参数通过 URL 路径（Path）传入，用任务 ID 替换接口路径中的 `{id}`。

##### `id`

类型：String；可选 / 必选：必选；默认值：—

需要取消或者删除的生成任务 ID。替换接口路径中的 {id}。
任务状态不同，调用 `DELETE` 接口，执行的操作有所不同，具体说明如下：这张表格详细展示了Seed3D 3.0的DELETE接口在不同任务状态下的执行规则，共分为四列：当前任务状态、是否支持DELETE操作、操作含义、DELETE操作后任务状态。其中，queued、succeeded、failed、expired状态支持DELETE操作，running与cancelled状态不支持该操作；queued状态调用DELETE可取消排队，任务状态变更为cancelled，其余支持状态的操作均为删除对应3D生成任务记录，后续不再支持查询。（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）

### 响应参数

本接口无特有的返回参数，成功时 HTTP 状态码为 `200`，返回结构中 `Result` 为空对象 `{}`。

---

## 七、调用示例

### 调用流程

3D 模型生成是一个异步过程：

1. 调用 `POST /contents/generations/tasks` 创建任务，成功后获取响应中的任务 ID。
2. 使用任务 ID 轮询 `GET /contents/generations/tasks/{id}`，等待任务状态变为 succeeded。
3. 任务成功后，从 `content.file_url` 获取产物下载链接，下载 ZIP 压缩包并解压得到模型文件。**产物链接有效期为 24 小时，下载次数上限为 100 次，请及时下载或转存。**

- 创建生成任务

创建任务成功后，获取响应中的任务 ID

请求示例：

```bash
curl "https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -d '{
  "model": "doubao-seed3d-3-0-261128",
  "content": [
    {
      "type": "image_url",
      "image_url": {
        "url": "<FRONT_IMAGE_URL>"
      },
      "role": "front_view"
    }
  ],
  "texture": true,
  "geometry_quality": "high",
  "texture_resolution": "4k",
  "file_format": "glb"
}'
```

响应示例：

```json
{
  "id": "<TASK_ID>"
}
```

- 使用任务 ID，查询生成状态和结果

```bash
curl https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks/<TASK_ID> \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

- 下载产物链接

在 `content.file_url` 字段处下载 产物文件。

```json
{
    "id": "cgt-2026xxxxxx-xxxx",
    "model": "doubao-seed3d-3-0-261128",
    "status": "succeeded",
    "content": {
        "file_url": "<OUTPUT_IMAGE_URL>"
    },
    "file_format": "glb",
    "geometry_quality": "high",
    "texture_resolution": "4k",
    "created_at": 1790239308,
    "updated_at": 1790239481,
    "service_tier": "default",
    "execution_expires_after": 172800,
    "priority": 0,
    "usage": {
        "completion_tokens": 58000,
        "completion_tokens_details": {
            "geometry_tokens": 34000,
            "texture_tokens": 24000
        },
        "total_tokens": 58000
    }
}
```

---

### 调用示例-图生白模

Seed3D 3.0 支持根据物体图片生成不带纹理的几何模型（白模）。支持输入单张参考视图，也可以提供同一对象的多个视角，为不同面的几何结构补充参考。

**⚠️  调用时，需注意以下关键参数的配置，避免请求报错：**

| 配置类别 | 配置项 | 要求 |
| --- | --- | --- |
| 输入配置 | `content[]`（视角图输入） | 1～6 张不同视角图，`content[].type` 为 `image_url`，`content[].role`指定视角类型： - 主参考图：必须提供 1 张，作为物体的主参考图，对应 `front_view`。 - 补充参考图：可按需提供左视图（`left_view`）、右视图（`right_view`）、顶视图（`top_view`）、底视图（`bottom_view`）和后视图（`back_view`）。 - 每种视角最多提供 1 张且需作为独立图片传入，不支持将多个视角拼接在同一张图片中输入。 - 所有参考图需展示同一物体，各视角按其相对于主参考图的视角设置。 - 未指定 `content[].role` 时，该图片默认作为主参考图（`front_view`）。多图输入时，补充参考图必须指定对应视角，否则会因视角重复导致请求报错。 |
| 任务类型配置 | `texture`（控制是否带纹理） | 必填，设置为 `false`，即生成不带纹理的白模。 |
| 几何生成配置 | `geometry_quality`（控制几何模型质量） | 必填，可选值： `low`、`medium`、`high`、`xhigh`、`ultra`。 |
| 几何生成配置 | `geometry_detail`（控制几何模型表面细节风格） | 仅 `geometry_quality`为`high`、`xhigh`、`ultra` 支持。 可选值： `smooth` 、`micro`（默认值） |
| 几何生成配置 | `face`（控制目标面数） | 目标面数须落在所选`geometry_quality`档位的允许范围内 |
| 输出配置 | `file_format`（控制输出模型格式） | 可选值： `glb`（默认值）、`usdz`、`usd`、`fbx`、`obj`、`3mf`、`stl` |
| 不支持的参数 | `texture_resolution`（纹理分辨率控制） `preserve_uv`（ UV 复用控制） | 传参报错 |

---

以下示例使用 主参考视图、后视图、左视图、右视图 生成白模：

**输入（参考图）**

这张图片是Seed3D 3.0图生白模调用示例中的主参考视图，对应的标识为front_view。图中展示了一个科幻风格的人形机甲白模，整体主体为米白色，搭配浅金色的装饰线条，机甲头部带有两根竖直的角状突起，背部生有层次分明的羽翼结构，右手旁竖立着一根长杖形器物，机甲全身布满规整的机甲刻线与装甲结构，姿态端正地呈正面朝向视角，背景为纯净的灰色。该参考视图将和对应的后视图、左视图、右视图一同输入，用于生成对应的三维白模。（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）
主参考视图（front_view）

这张图片呈现的是Seed3D 3.0图生白模调用示例里的后视图，展示的是一款带有大型羽翼、具备精致机械纹理的白色类人型机甲，机甲旁还配有一根长兵器，整体造型规整，为白色系的立体白模形态，属于生成白模所需的后视图参考图，是该示例中输入参考图的组成部分，用于辅助生成对应模型白模。（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）
后视图（back_view）

这是Seed3D 3.0图生白模调用示例中的后视图参考图，对应生成白模所需的back_view参数输入素材。图中展示的是一个机甲风格人形白模的后侧视角，整体为素净的浅米白色素模质感，机甲人物站姿挺拔，手中握持长柄器械，头部带有尖锐的尖角造型，全身机甲装甲结构细节清晰，背景为均匀的深灰色，清晰呈现该白模后方的完整结构轮廓，为AI生成完整3D白模提供后维度的形态参考。（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）
左视图（left_view）

这是一张Seed3D图生白模调用示例中用于生成3D白模的输入参考图，对应示例要求提供的四组参考视图里的左视图内容。图中呈现了一个全身科幻机甲风格的人形素体白模左侧视角，整体为浅米白的素模质感，机甲表面布满精细的结构纹路，人物左手握持一把长柄武器，肩部斜向伸出尖锐的装饰性长刃，搭配造型复杂的机甲下肢，在纯灰色的背景衬托下，清晰展示了该白模左侧的全部轮廓与细节特征。（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）
右视图（right_view）

**输出**

这是Seed3D 3.0图生白模调用示例的输出成果图，呈现了一个精细的线框素模风格机甲类3D白模。该模型为带有双翼的人形战甲造型，头部生有两根竖直尖角，背部两侧各延伸出三层羽翼结构，周身布满复杂的机甲纹理细节，右手旁垂落一把长剑，整体为无着色的灰度线框白模效果。该模型是通过输入主参考视图、后视图、左视图、右视图这四张参考图生成得到的最终3D白模成果。（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）

```bash
curl "https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -d '{
  "model": "doubao-seed3d-3-0-261128",
  "content": [
    {
      "type": "image_url",
      "image_url": {
        "url": "https://arkdocs.tos-cn-beijing.volces.com/images/seed3d-3-0/seed3d-white-reference-front"
      },
      "role": "front_view"
    },
    {
      "type": "image_url",
      "image_url": {
        "url": "https://arkdocs.tos-cn-beijing.volces.com/images/seed3d-3-0/seed3d-white-reference-back"
      },
      "role": "back_view"
    },
    {
      "type": "image_url",
      "image_url": {
        "url": "https://arkdocs.tos-cn-beijing.volces.com/images/seed3d-3-0/seed3d-white-reference-left.jpg"
      },
      "role": "left_view"
    },
    {
      "type": "image_url",
      "image_url": {
        "url": "https://arkdocs.tos-cn-beijing.volces.com/images/seed3d-3-0/seed3d-white-reference-right.jpg"
      },
      "role": "right_view"
    }
  ],
  "texture": false,
  "geometry_quality": "medium",
  "file_format": "glb"
}'
```

---

### 调用示例-图生带纹理模型

Seed3D 3.0 支持根据物体直接生成带纹理的几何模型。

**⚠️  调用时，需注意以下关键参数的配置，避免请求报错：**

| 配置类别 | 配置项 | 要求 |
| --- | --- | --- |
| 输入配置 | `content[]`（视角图输入） | 1～6 张不同视角图，`content[].type` 为 `image_url`，`content[].role`指定视角类型： - 主参考图：必须提供 1 张，作为物体的主参考图，对应 `front_view`。 - 补充参考图：可按需提供左视图（`left_view`）、右视图（`right_view`）、顶视图（`top_view`）、底视图（`bottom_view`）和后视图（`back_view`）。 - 每种视角最多提供 1 张且需作为独立图片传入，不支持将多个视角拼接在同一张图片中输入。 - 所有参考图需展示同一物体，各视角按其相对于主参考图的视角设置。 - 未指定 `content[].role` 时，该图片默认作为主参考图（`front_view`）。多图输入时，补充参考图必须指定对应视角，否则会因视角重复导致请求报错。 |
| 任务类型配置 | `texture`（控制是否带纹理） | 设置为 `true`，即生成带纹理的几何模型；省略时默认为 `true`。 |
| 几何生成配置 | `geometry_quality`（控制几何模型质量） | 必填，可选值： `low`、`medium`、`high`、`xhigh`、`ultra`。 |
| 几何生成配置 | `geometry_detail`（控制几何模型表面细节风格） | 仅 `geometry_quality` 为 `high`、`xhigh`、`ultra` 时支持。 可选值： `smooth`、`micro`（默认值）。 |
| 几何生成配置 | `face`（控制目标面数） | 目标面数须落在所选 `geometry_quality` 档位的允许范围内。 |
| 纹理生成配置 | `texture_resolution`（控制纹理分辨率） | 可选值： `4k`（默认值）、`8k`。 |
| 输出配置 | `file_format`（控制输出模型格式） | 可选值： `glb`（默认值）、`usdz`、`usd`、`fbx`、`obj`、`3mf`。 |
| 不支持的参数 | `preserve_uv`（UV 复用控制） | 传参报错。 |

---

以下示例传入一张 参考图，生成带 4k 纹理 的模型：

**输入（参考图）**

这是Seed3D 3.0图生带纹理模型调用示例的输入参考图，图中是一位站立的矮人风格战士角色。该角色留着编有发辫的棕褐色长发与长胡须，面部带有蓝色纹饰，身着配有银色金属护甲件的深灰服饰，服饰边缘带有精致纹样装饰，腰间系有刻着纹饰的宽皮带，右手持一把带纹饰的斧头，后背斜靠着一块带有凯尔特风格纹样的圆盾。这张图将用于生成对应4k纹理的3D模型。（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）

**输出**

这张图是Seed3D 3.0图生带纹理模型调用示例的最终输出成果，展示了一个高精度的矮人风格3D角色模型。该角色留着编成辫状的浓密深棕长须，配有金属头带，身着布满铆钉的哑光黑银重甲与复古皮靴，左手旁的身侧配有雕花战斧，后背背负刻有精致纹样的圆形黑铁盾牌，模型的服饰纹理、金属质感细节清晰细腻，达到了4k纹理的高精细度表现，是该接口调用后生成的带纹理3D模型示例。（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）

```bash
curl "https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -d '{
  "model": "doubao-seed3d-3-0-261128",
  "content": [
    {
      "type": "image_url",
      "image_url": {
        "url": "https://arkdocs.tos-cn-beijing.volces.com/images/seed3d-3-0/seed3d-textured-reference"
      },
      "role": "front_view"
    }
  ],
  "texture": true,
  "geometry_quality": "medium",
  "texture_resolution": "4k",
  "file_format": "glb"
}'
```

---

### 调用示例-白模贴纹理

Seed3D 3.0 支持根据参考图片，为已有几何模型生成纹理。白模提供几何结构，参考图片提供颜色、材质等外观参考。您可以使用已有的白模文件，也可以使用 [图生白模任务](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue#ZG4PdHk4To9JOmxIVEtcDiBLnlc) 的输出产物。

**⚠️  调用时，需注意以下关键参数的配置，避免请求报错：**

| 配置类别 | 配置项 | 要求 |
| --- | --- | --- |
| 输入配置 | `content[]`（白模输入） | 必须传入 1 个 `glb` 白模。`content[].type` 为 `file_url`，`content[].role` 为 `mesh_to_texture`。 |
| 输入配置 | `content[]`（视角图输入） | 1～6 张不同视角图，`content[].type` 为 `image_url`，`content[].role`指定视角类型： - 主参考图：必须提供 1 张，作为物体的主参考图，对应 `front_view`。 - 补充参考图：可按需提供左视图（`left_view`）、右视图（`right_view`）、顶视图（`top_view`）、底视图（`bottom_view`）和后视图（`back_view`）。 - 每种视角最多提供 1 张且需作为独立图片传入，不支持将多个视角拼接在同一张图片中输入。 - 所有参考图需展示同一物体，各视角按其相对于主参考图的视角设置。 - 未指定 `content[].role` 时，该图片默认作为主参考图（`front_view`）。多图输入时，补充参考图必须指定对应视角，否则会因视角重复导致请求报错。 |
| 纹理生成配置 | `texture_resolution`（控制纹理分辨率） | 可选值：`4k`（默认值）、`8k`。 |
| 纹理生成配置 | `preserve_uv`（控制是否复用已有 UV 布局） | 可选值： - `true`：复用输入白模已有的有效 UV 布局。 - `false`（默认值）：生成新的 UV 布局。 白模没有有效 UV 时，即使设置为 `true`，仍会生成新的 UV 布局。 |
| 输出配置 | `file_format`（控制输出模型格式） | 可选值： `glb`（默认值）、`usdz`、`usd`、`fbx`、`obj`、`3mf`。 |
| 不支持的参数 | `texture`（控制任务是否带纹理） `geometry_quality`（控制几何模型质量） `geometry_detail`（控制几何模型表面细节风格） `face`（控制目标面数） | 传参报错。 |

---

以下示例输入一个 glb 格式的白模文件和一张参考图，生成 4k 纹理的模型。

**输入（GLB 白模文件）**

这是Seed3D 3.0白模贴纹理调用示例中的GLB格式白模文件对应展示图，为未赋予任何色彩纹理的灰色立体人物模型。该模型呈现身着民族传统服饰的人物形象，带有编发、特色帽饰，衣身、袖口、裙摆处均预留了纹样造型的结构细节，整体是无贴图的素模状态，可用于后续结合参考图生成4k纹理的模型。（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）
glb 格式的白模文件可在下方代码示例中`content[].file_url`处下载。

**输入（参考图）**

这张展示的是身着传统服饰的女性形象工艺品，服饰以蓝、红、金三色为主，帽子为红色并饰有金色“ཨོཾ”符号，梳着两条编发，服饰上带有精致的金色花纹与装饰，腰间系有配有圆形挂饰的腰带，整体呈现出浓厚的民族风格。该图片对应文档中白模贴纹理的调用示例部分，文档提及示例输入glb格式的白模文件与参考图生成4k纹理模型，这张图作为相关参考图，可用于展示纹理贴附后的最终效果相关参考。（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）

**输出**

这是Seed3D 3.0白模贴纹理调用示例的最终输出成果，为一尊完成4K纹理生成的蒙古族女性风格瓷塑人像。人像身着带有精美传统民族纹样的服饰，主体衣身呈深邃的藏蓝色，衣摆、袖口、衣襟边缘搭配红底配烫金卷草纹样的镶边，头戴红底带金饰纹样的尖顶民族帽，梳两条垂在胸前的麻花辫，整体色彩饱满精致，纹理细节清晰细腻，完整呈现了白模生成4K纹理模型的最终效果。（[查看原图](https://bytedance.larkoffice.com/wiki/I2TGwtVv4iILRPkq0XBcS0Mgnue)）

```bash
curl "https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -d '{
  "model": "doubao-seed3d-3-0-261128",
  "content": [
    {
      "type": "file_url",
      "file_url": {
        "url": "https://arkdocs.tos-cn-beijing.volces.com/files/seed3d-3-0/seed3d-mesh-to-texture-input.glb"
      },
      "role": "mesh_to_texture"
    },
    {
      "type": "image_url",
      "image_url": {
        "url": "https://arkdocs.tos-cn-beijing.volces.com/images/seed3d-3-0/seed3d-mesh-to-texture-reference"
      },
      "role": "front_view"
    }
  ],
  "texture_resolution": "4k",
  "preserve_uv": false,
  "file_format": "glb"
}'
```

---

## 八、计费说明

Seed3D 3.0 按生成用量计费，几何生成、纹理生成分别计量和结算。任务涉及的计费项见下表。

> **每次任务按实际生效档位使用固定的计量 Token 值，**实际用量以 Get 响应中的 `usage.completion_tokens_details.geometry_tokens` 和 `usage.completion_tokens_details.texture_tokens` 为准。

### 各任务计费项

| 任务类型 | 几何生成 | 纹理生成 |
|-|-|-|
| 图生白模 | 按实际 `geometry_quality` 档位计量。 | 不涉及，`texture_tokens` 为 `0`。 |
| 图生带纹理模型 | 按实际 `geometry_quality` 档位计量。 | 按实际 `texture_resolution` 档位计量。 |
| 白模贴纹理 | 不涉及，`geometry_tokens` 为 `0`。 | 按实际 `texture_resolution` 档位计量。 |

### 档位用量与价格

> `单次任务费用 = 几何生成 Token 用量 × 几何生成单价 + 纹理生成 Token 用量 × 纹理生成单价`

- **几何生成**

| `geometry_quality`档位 | Token 用量（K tokens／次） | 单价（元／K tokens） | 费用（元／次） |
| --- | --- | --- | --- |
| `low` | 14 | 0.08 | 1.12 |
| `medium` | 18 | 0.08 | 1.44 |
| `high` | 34 | 0.08 | 2.72 |
| `xhigh` | 42 | 0.08 | 3.36 |
| `ultra` | 182 | 0.08 | 14.56 |

- **纹理生成**

| `texture_resolution`档位 | Token 用量（K tokens／次） | 单价（元／K tokens） | 费用（元／次） |
| --- | --- | --- | --- |
| `4k` | 24 | 0.08 | 1.92 |
| `8k` | 36 | 0.08 | 2.88 |
