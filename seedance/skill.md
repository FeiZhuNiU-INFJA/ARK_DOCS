---
name: seedance
description: Generate or edit video with Seedance. Use for 文生视频、图生视频、视频延长 or checking a Seedance task ID. Do not use for still images.
---

# Seedance 视频任务

先确认平台。以下地址和模型属于国内火山方舟；海外须另行核对地址、模型和凭证。使用已导出的 `ARK_API_KEY`，不打印密钥。若用户给了任务 ID，直接查询，不重复提交。

1. 从需求确定是新建、编辑还是延长，并说明采用的模型。新任务推荐 2.6 标准版 `doubao-seedance-2-6-261215`；指定 2.6 Flash 时用 `doubao-seedance-2-6-flash-261215`。指定 2.5 标准版或需要用 Draft 样片 ID 生成正式视频时，用 `doubao-seedance-2-5-260628`。编辑或延长先按[联合教程](seedance-2-5.md)选素材角色和尺寸。把请求存到本次任务的临时目录 `request.json`，不要把本机路径直接当素材 URL。
2. 最小文生视频示例：

   ```json
   {"model":"doubao-seedance-2-6-261215","content":[{"type":"text","text":"固定镜头，一片红叶慢慢落在水面上，水波向外扩散。"}]}
   ```

3. 创建并保存 ID。以下命令在同一个工作目录执行；收到 ID 只代表已受理。若提交超时且未收到 ID，先核对[任务列表](list-video-generation-tasks-api.md)，不要自动重发。

   ```bash
   api=https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks
   curl -fsS "$api" -H "Authorization: Bearer ${ARK_API_KEY:?}" -H 'Content-Type: application/json' --data-binary @request.json -o submitted.json &&
     jq -er '.id | strings | select(length>0)' submitted.json > task.id
   ```

4. 用同一账号续查（可将用户给出的 ID 写入 `task.id`）。排队或执行中隔 10 秒再查；本轮最多等待 10 分钟，超时交还 ID，下次从这里继续。失败、取消、过期均停止并报告原因。

   ```bash
   curl -fsS "https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks/$(cat task.id)" -H "Authorization: Bearer ${ARK_API_KEY:?}" -o result.json &&
     jq '{id,status,error}' result.json
   ```

5. 仅在 `status=succeeded` 时，从 `content.video_url` 下载至用户指定目录，下载时不带方舟密钥。检查下载成功、文件非空再交付视频与任务 ID。取消或删除只在用户指定任务并明确要求时执行，参见[删除规则](cancel-or-delete-video-generation-tasks-api.md)。
