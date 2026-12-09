---
name: seed3d
description: Build a 3D asset with Seed3D. Use for 单图建模、多视角建模、生成白模、模型贴纹理 or retrieving a Seed3D task. Do not use for a 2D render alone.
---

# Seed3D 建模

先确认平台及权限。下例为已开通 Seed3D 3.0 提前接入权限的国内方舟账号，用 `ARK_API_KEY`，无需 Studio 登录。海外需另核对可用模型与地址。已有任务 ID 直接走查询。

1. 图生模型收集同一物体的 1–6 张独立视角图，必须含正面，每种视角最多一张。将用户素材换成服务可读取的 URL 或图片 data URI。告知用户示例采用 `medium` 几何精度、GLB 白模。若需要纹理或给已有白模贴图，先查[同目录的提前接入参数表](seed3d-3-0-api.md)，尤其注意白模贴图和图生模型所需输入不同。
2. 在临时目录准备 `request.json`，替换图片地址：

   ```json
   {"model":"doubao-seed3d-3-0-261128","content":[{"type":"image_url","role":"front_view","image_url":{"url":"<正面图 URL>"}}],"texture":false,"geometry_quality":"medium","file_format":"glb"}
   ```

3. 创建并保留任务 ID。提交结果未知时不要自动重试。

   ```bash
   api=https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks
   curl -fsS "$api" -H "Authorization: Bearer ${ARK_API_KEY:?}" -H 'Content-Type: application/json' --data-binary @request.json -o submitted.json &&
     jq -er '.id | strings | select(length>0)' submitted.json > task.id
   ```

4. 用已保存或用户提供的 ID 查询：

   ```bash
   curl -fsS "https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks/$(cat task.id)" -H "Authorization: Bearer ${ARK_API_KEY:?}" -o result.json &&
     jq '{id,status,error}' result.json
   ```

5. 排队或执行中每 15 秒查一次，本轮最多等 10 分钟，超时保留 ID 供续查。失败、取消或过期即停止并回报原因。成功后下载 `content.file_url`，下载时不带方舟密钥，按实际返回格式保存。核对文件非空及格式；交付模型文件和任务 ID。
