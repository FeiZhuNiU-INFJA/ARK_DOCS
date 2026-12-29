# 火山方舟 · Managed Agents 文档合集

> 来源：[Managed Agents 官方目录](https://docs.volcengine.com/docs/82379/2553706?lang=zh)
> 由页面自带的「复制 Markdown」原文拼接而成，未做二次改写。

## 目录

- [Managed Agents 概述](#doc-2553713) · `2553713`
- [快速入门（代码）](#doc-2553714) · `2553714`
- [快速入门（控制台）](#doc-2553715) · `2553715`
- [将零代码应用迁移至 Managed Agents](#doc-2662833) · `2662833`
- [Agent](#doc-2553716) · `2553716`
- [Skills](#doc-2553717) · `2553717`
- [MCP](#doc-2553718) · `2553718`
- [Tools](#doc-2553719) · `2553719`
- [工具权限策略](#doc-2553720) · `2553720`
- [配置云环境](#doc-2553721) · `2553721`
- [云沙箱参考](#doc-2553722) · `2553722`
- [配置 CUA 桌面环境](#doc-2880649) · `2880649`
- [自托管环境概述](#doc-2664204) · `2664204`
- [配置并运行自托管环境](#doc-2664205) · `2664205`
- [自托管环境安全说明](#doc-2664206) · `2664206`
- [配置沙箱实例](#doc-2856954) · `2856954`
- [通过 E2B SDK 调用](#doc-2856955) · `2856955`
- [启动 Session](#doc-2553723) · `2553723`
- [管理 Session](#doc-2553724) · `2553724`
- [Session 事件流](#doc-2553725) · `2553725`
- [会话分析](#doc-2885947) · `2885947`
- [使用 Webhook 接收事件通知](#doc-2780804) · `2780804`
- [使用 Vaults 认证](#doc-2553726) · `2553726`
- [运行和管理后台工具任务](#doc-2733248) · `2733248`
- [定时运行 Agent](#doc-2781353) · `2781353`
- [使用分叉会话](#doc-2860548) · `2860548`
- [上传与挂载文件](#doc-2553727) · `2553727`
- [持久化记忆](#doc-2553728) · `2553728`
- [使用 Dream 整理长期记忆](#doc-2709555) · `2709555`
- [配置上下文压缩](#doc-2781263) · `2781263`
- [Advisor](#doc-2553729) · `2553729`
- [编排 Multi Agent](#doc-2553730) · `2553730`
- [使用平台托管配置发布到飞书](#doc-2886119) · `2886119`
- [选择渠道接入与发布方式](#doc-2886118) · `2886118`
- [使用 Channel SDK 集成飞书](#doc-2886121) · `2886121`
- [使用平台托管接入豆包工作伙伴](#doc-2886120) · `2886120`
- [定义 Outcome](#doc-2553731) · `2553731`
- [Goal 目标](#doc-2860549) · `2860549`
- [Plan 规划](#doc-2860550) · `2860550`
- [构建连续对话的工单分诊助手](#doc-2598398) · `2598398`
- [工单分诊 Agent 系统提示词版本管理](#doc-2598399) · `2598399`
- [构建可持续迭代的 AI 研究交付工作台](#doc-2598403) · `2598403`
- [构建从 CSV 到交互式报告的数据分析 Agent](#doc-2604769) · `2604769`
- [使用 Vaults 让开发 Agent 以用户身份提交 GitHub PR](#doc-2604770) · `2604770`
- [使用 Memory Store 构建有记忆的购物助手](#doc-2604771) · `2604771`
- [用多智能体团队生成定制销售提案](#doc-2604772) · `2604772`
- [使用 arkcli 构建集成 Vault 与 Memory 的投研 Agent](#doc-2604773) · `2604773`
- [Custom Tool 使用教程](#doc-2608630) · `2608630`
- [使用 Viking 知识库检索构建知识问答 Agent](#doc-2702315) · `2702315`
- [在豆包工作中使用 Managed Agents](#doc-2702316) · `2702316`
- [使用 Seedance Managed Agent 生成图片和视频](#doc-2709539) · `2709539`
- [使用知识视频 API 生成讲解视频](#doc-2851837) · `2851837`
- [在 Managed Agents 上接入 lark-cli 飞书工具](#doc-2856917) · `2856917`
- [规格与限制](#doc-2880672) · `2880672`
- [模型支持的参数列表](#doc-2662855) · `2662855`
- [计费与用量](#doc-2886109) · `2886109`

<a id="doc-2553713"></a>

---

## Managed Agents 概述

> 来源：[https://docs.volcengine.com/docs/82379/2553713?lang=zh](https://docs.volcengine.com/docs/82379/2553713?lang=zh)

方舟 Managed Agents 是火山方舟提供的 **预构建、可配置的智能体框架**，运行在方舟托管的基础设施之上，最适合承载 **长时间运行、多轮工具调用、有状态的异步任务**。

基于模型 API 构建一个可用的 Agent，需要自行实现 AgentLoop、工具调用、上下文管理、沙箱调度、断点续跑与权限隔离等通用组件。建设周期通常需要 4 至 8 周，且需随模型迭代持续适配。方舟 Managed Agents 提供 Agent 层的完整基础设施，你只需定义 Agent 行为、发送用户事件并订阅结果流。

> 方舟目前提供两种基于豆包大模型的构建方式：需对 Agent 循环进行细粒度控制时，选用 **模型 API**；需将完整 Agent 交由平台托管、聚焦业务逻辑时，选用 **Managed Agents**。两者的详细差异参见下文 [与模型 API 对比](https://www.volcengine.com/docs/82379/2553713#vs_model_api)。

**快速入门**

4 步跑通你的第一个方舟托管 Agent：创建 Agent、创建环境、开启会话、发送消息并接收流式响应。

**启动 Session**

基于 Agent 与 Environment 创建 Session，发送用户事件，让 Agent 开始执行任务。

## 基本概念

方舟 Managed Agents 围绕以下核心概念构建：

| 概念            | 描述                                                                                                                                                            |
| --------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Agent**       | 可版本化、可复用的智能体配置资产，定义了一个智能体的角色、能力、行为边界和运行规则，是所有任务运行的模板和基准。创建一次，通过 `agent_id` 在多个 Session 中复用 |
| **Environment** | Session 运行的环境配置，包含网络、预装依赖包、环境变量与产物存储。通过 `environment_id` 引用                                                                    |
| **Session**     | 在 Environment 中运行的 Agent 实例，用于执行一次具体任务。上下文、文件、状态相互隔离，同一 Agent 可发起多个并行 Session                                         |
| **Events**      | 应用与 Agent 之间交换的原子消息，涵盖用户消息、思考、工具调用、工具结果与状态更新。以只增不删的方式在服务端持久化，支持实时订阅或事后回放                       |
| **Skills**      | 可复用的能力包，用于给 Agent 补充领域知识、操作流程和最佳实践                                                                                                   |
| **Tools**       | Agent 可调用的执行能力，包括基础工具集、多模态工具、MCP 工具和自定义工具                                                                                        |
| **MCP**         | 用于把第三方系统的工具与数据源接入 Agent 的协议，通过 MCP Server 声明外部工具                                                                                   |

## 核心优势

### 与模型 API 对比

**模型 API** 是访问模型能力的最原子接口：需自行实现循环、解析工具调用、维护上下文，适用于需要 **细粒度控制** 的场景。**方舟 Managed Agents** 则是访问 Agent 能力的封装接口：将 Agent 层原本需自建的通用能力统一收敛至平台内部。

#### 不再需要自行实现的部分

| 之前（模型 API + 自建循环）                                                       | 之后（方舟 Managed Agents）                                                   |
| --------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| 维护对话历史数组，每一轮将完整历史传回模型                                        | Session 由服务端持久化历史，仅需发送 / 订阅事件                               |
| 手动循环调用：模型返回后解析 `tool_use`，执行工具并追加 `tool_result`，再调用模型 | 平台内置 AgentLoop 自动驱动整个循环；Agent 结束时发出 `session.status_idle`   |
| 自建沙箱以执行 Agent 生成的代码，机器、容器、扩缩容与清理均需自行管理             | Session 自带沙箱，代码执行、文件读写、Bash 命令由平台代为承载，任务结束即释放 |
| 自研上下文压缩策略以避免超出上下文窗口                                            | 上下文自动压缩，Event API 全量留存，不丢失内容                                |
| 自研长程任务的状态保存与恢复机制                                                  | 自动保存沙箱状态，长程任务原生支持断点续跑                                    |
| 自研 IAM、密钥注入与执行环境隔离                                                  | 基于火山 IAM + 零信任凭证隔离，密钥不会进入沙箱进程                           |

#### 仍由你掌控的部分

- **模型与系统提示词**：字段保持不变，仅位置调整至 Agent 定义中。

- **自定义工具**：仍以 JSON Schema 声明 `input_schema`；执行方式调整为：由用户客户端订阅 `agent.custom_tool_use` 事件后自行执行，执行完成后通过 `user.custom_tool_result` 事件将结果回传至 Session。

- **上下文注入**：仍可通过系统提示词、Skills、上传文件等方式注入。

- **中断与引导**：可随时向 Session 发送额外用户事件以调整方向，或发送 `user.interrupt` 事件中断本轮执行。

#### 何时仍应选择模型 API

若目标 **恰在于自定义 Agent 循环本身**，例如探索新的推理策略、构建自研 Agent 框架，或需对每一步 `tool_use` 进行特殊改写，则模型 API 更为合适。Managed Agents 面向的是「直接获取可运行的 Agent」，而非「构建 Agent 引擎」。

### 与开源 Agent 对比

主流开源 Agent Runtime（LangChain、OpenCode 等）解决了「能够运行」的问题，但要实现「稳定、高效、具备业务价值」的运行仍需大量投入。方舟并非「在开源框架之上叠加一层豆包适配」，而是 **自底向上自研 AgentLoop 调度内核，并与豆包大模型的原生能力进行深度双向优化**。

| 对比维度         | 方舟 Managed Agents（原生 AgentLoop）        | 开源 Agent Runtime                           |
| ---------------- | -------------------------------------------- | -------------------------------------------- |
| **模型适配方式** | 与豆包全系列原生双向优化                     | 通用 prompt 模板适配所有模型                 |
| **推理完成率**   | 思维链原生拆解、断点续跑、上下文自动压缩     | 长任务易偏离预期、中断后无法续跑、上下文丢失 |
| **工具调用**     | 协议级对齐，自动校验 / 重试 / 并行           | 通用 JSON 解析                               |
| **长程任务**     | 原生支持长程任务运行，自动生成快照、按需拉起 | 固定模板适配所有场景，需自建沙箱调度         |
| **接入成本**     | 开箱即用，零适配成本                         | 需 4–8 周自研适配，踩坑周期较长              |

## 适用场景

方舟 Managed Agents 最适合具备以下特征的工作负载：

- **长时间运行**：单次任务需运行数分钟至数小时，涉及多次工具调用与迭代思考。

- **有状态**：跨多轮交互持久保存文件系统、对话历史与执行状态，支持断点续跑。

- **异步执行**：任务发起后由 Agent 自主推进，客户端仅需订阅事件流即可获取结果。

- **最少的基础设施**：无需自建 Agent 循环、沙箱与工具执行层。

- **弹性调用**：业务调用量波峰波谷差异显著，期望按实际用量计费，无需为常驻闲置资源付费。

在上述特征之上，以下为已验证 PMF 的典型业务场景：

| 场景                   | 重复度 | 风险 | 说明                                                                       |
| ---------------------- | ------ | ---- | -------------------------------------------------------------------------- |
| **IT 工单处理**        | 高     | 低   | 结构化强、模板化程度高，Agent 处理准确率高                                 |
| **报表自动生成**       | 高     | 低   | 数据抓取与汇总逻辑固定，易于 Agent 化                                      |
| **供应商邮件处理**     | 中     | 低   | 分类与回复流程明确，适合规则化自动化                                       |
| **代码 Review 与文档** | 高     | 低   | 研发团队收益直观，ROI 显著                                                 |
| **销售线索初筛**       | 中     | 低   | CRM 录入自动化，释放销售人力                                               |
| **视觉内容创作**       | 中     | 中   | 组合视觉搜索、图片生成、视频生成和视频合成工具，适合广告素材与短视频生产。 |

正在使用开源 Agent 自建业务、或通过脚本拼接 Agent 能力的团队，均可考虑迁移至方舟 Managed Agents 进行试点验证。

## 工作流程

方舟 Managed Agents 从创建到接入业务，通常经历以下 5 个步骤。其中前 4 步即可跑通你的第一个 Agent，第 5 步是运行中的引导或中断：

1. **创建 Agent**：在控制台或通过 API 定义模型、系统提示词与 Skills / Tools / MCPs，获得稳定的 `agent_id`，可在多个 Session 中通过 ID 复用。

2. **创建 Environment**：定义沙箱运行环境（网络、预装包、环境变量和产物存储），获得稳定的 `environment_id`。

3. **启动 Session**：基于 `agent_id` 与 `environment_id` 创建一次会话（Session）。

4. **发送事件并流式接收响应**：将用户消息作为事件发送至 Session，Agent 自主执行工具并通过 SSE（server\-sent events）流式返回结果，事件历史由服务端持久化保存，支持完整获取。

5. **引导或中断**：Agent 执行过程中，可随时发送额外用户事件以引导其调整方向，或发送 `user.interrupt` 事件中断本轮执行。

上手方式提供以下两种路径：

- 如需以 **可视化方式** 快速完成原型验证，参见 [快速入门（控制台）](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-console)。

- 如需直接以 **代码 / API** 完成端到端接入，参见 [快速入门（代码）](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-code)。

## 计费说明

Managed Agents 按照 Agent 运行过程中实际消耗的 Tokens、Agent 运行时时长和工具调用次数三项累加计费。详情请参见 [Managed Agents 计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#managed-agents)。

除默认的方舟账单外，使用豆包工作的企业也可以使用豆包 AI 额度直连计费。详情请参见 [计费与用量](https://ark.volcengine.com/region:cn-beijing/docs/managed-agents-billing-and-usage)。

<a id="doc-2553714"></a>

---

## 快速入门（代码）

> 来源：[https://docs.volcengine.com/docs/82379/2553714?lang=zh](https://docs.volcengine.com/docs/82379/2553714?lang=zh)

4 步跑通你的第一个方舟托管 Agent：创建 Agent、创建环境、开启会话、发送消息并接收流式响应。

## 准备工作

### 1. 获取并配置 API Key

1. **获取 API Key**：访问 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)，创建你的 API Key。仅有 `ArkAgentDevAccess` 权限的子账号无法创建 API Key，也无法查看 API Key 明文；使用这类账号时，请联系账号管理员获取可用的 API Key。

2. **配置环境变量**：在终端中运行下面命令（替换 `your_api_key_here` 为你的方舟 API Key），配置 API Key 到环境变量。

配置持久化环境变量方法参见 [环境变量配置指南](https://ark.volcengine.com/region:cn-beijing/docs/environment-variable-configuration-guide)。

**macOS**

```Bash
export ARK_API_KEY="your_api_key_here"
```

**Linux**

```Bash
export ARK_API_KEY="your_api_key_here"
```

**Windows_CMD**

```Bash
setx ARK_API_KEY "your_api_key_here"
```

**Windows_PowerShell**

```PowerShell
$env:ARK_API_KEY = "your_api_key_here"
```

### 2. 开通 Managed Agents 服务

访问 [Managed Agents 开通页面](https://ark.volcengine.com/region:cn-beijing/openManagement?advancedActiveKey=manageAgent) 开通服务。

### 3. 开通模型服务

访问 [开通管理页面](https://ark.volcengine.com/region:cn-beijing/openManagement) 开通模型服务。

## 1. 创建 Agent

创建一个 Agent，定义其模型、系统提示和可用工具。

```Bash
agent=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/agents" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<'EOF'
{
  "name": "Quick Start Agent",
  "model": {"id": "doubao-seed-2-1-pro-260628"},
  "system": "你是一个高效的编程助手，擅长代码编写和问题排查。",
  "tools": [
    {"type": "agent_toolset_20260916"}
  ]
}
EOF
)

AGENT_ID=$(jq -er '.id' <<<"$agent")

echo "Agent ID: $AGENT_ID"
```

## 2. 创建环境

Environment 定义 Agent 执行代码和调用工具时使用的沙箱环境，可配置预装依赖、环境变量和产物存储。创建 Session 时，通过 `environment_id` 引用 Environment。

本示例使用 `config.type=cloud` 的云托管环境，由方舟按需启动和自动休眠沙箱，无需自行维护主机。

> `name` 在当前项目内必须唯一；与已有环境重名时，创建请求返回 HTTP 409 `ResourceConflict`。

```Bash
environment=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/environments" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<'EOF'
{
  "name": "demo-env",
  "config": {
    "type": "cloud",
    "networking": {"type": "unrestricted"}
  }
}
EOF
)

ENVIRONMENT_ID=$(jq -er '.id' <<<"$environment")

echo "Environment ID: $ENVIRONMENT_ID"
```

## 3. 开启会话

创建一个引用您的 Agent 和环境的会话。

```Bash
session=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "agent": "$AGENT_ID",
  "environment_id": "$ENVIRONMENT_ID",
  "title": "Quickstart session"
}
EOF
)

SESSION_ID=$(jq -er '.id' <<<"$session")

echo "Session ID: $SESSION_ID"
```

## 4. 发送消息并流式接收响应

获取 `session_id` 后，先通过 [流式获取会话事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api) 建立 SSE 连接并等待服务端返回 `: ready`，再通过 [发送会话事件](https://ark.volcengine.com/region:cn-beijing/docs/send-event-api) 发送 `user.message` 事件。客户端通过已建立的连接接收 Agent 状态、工具调用和响应内容。

> **说明**

> SSE 只推送连接建立后产生的事件，不回放历史事件。如果先发送消息再建立连接，客户端会漏掉连接建立前已产生的事件。

```Bash
# Open the SSE stream and wait for the ready comment before sending the message
STREAM_DIR=$(mktemp -d)
STREAM_PIPE="$STREAM_DIR/events"
mkfifo "$STREAM_PIPE"

cleanup_stream() {
  exec 3<&- || true
  if kill -0 "$STREAM_PID" 2>/dev/null; then
    kill "$STREAM_PID" 2>/dev/null || true
  fi
  wait "$STREAM_PID" 2>/dev/null || true
  rm -f "$STREAM_PIPE"
  rmdir "$STREAM_DIR" 2>/dev/null || true
}

curl -sS -N --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/sessions/$SESSION_ID/events/stream" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Accept: text/event-stream" >"$STREAM_PIPE" &
STREAM_PID=$!
exec 3<"$STREAM_PIPE"
trap cleanup_stream EXIT

stream_ready=false
while IFS= read -r line <&3; do
  if [[ $line == ": ready" ]]; then
    stream_ready=true
    break
  fi
done
if [[ $stream_ready != true ]]; then
  printf 'SSE stream closed before it was ready.\n' >&2
  exit 1
fi

# Send the user message after the stream is ready
curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- >/dev/null <<'EOF'
{
  "events": [
    {
      "type": "user.message",
      "content": [
        {"type": "text", "text": "用 Python 编写一个脚本，生成前 20 个斐波那契数，并将其保存到 fibonacci.txt。"}
      ]
    }
  ]
}
EOF

# Process events from the established stream
stream_finished=false
while IFS= read -r line <&3; do
  [[ $line == data:* ]] || continue
  json=${line#data: }
  case $(jq -r '.type' <<<"$json") in
    agent.message)
      jq -j '.content[] | select(.type == "text") | .text' <<<"$json"
      ;;
    agent.tool_use)
      printf '\n[Using tool: %s]\n' "$(jq -r '.name' <<<"$json")"
      ;;
    session.status_idle)
      printf '\n\nAgent finished.\n'
      stream_finished=true
      break
      ;;
  esac
done

if [[ $stream_finished != true ]]; then
  printf 'SSE stream closed before the Agent finished.\n' >&2
  exit 1
fi

cleanup_stream
trap - EXIT
```

**示例输出：**

```Plain Text
[Using tool: write]

[Using tool: bash]

[Using tool: read]
已完成任务：
1. 编写了 Python 脚本 /workspace/generate_fibonacci.py，用于生成斐波那契数列
2. 成功运行脚本，生成的前 20 个斐波那契数为：[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181]
3. 结果已保存到 /workspace/fibonacci.txt 文件中，文件内按序号清晰列出了每一个斐波那契数，内容验证正确。

Agent finished.
```

## 完整脚本

将上面 4 步合并为一个可直接运行的脚本，开头加 `set -euo pipefail`，任一步失败立即终止。脚本不会删除本次创建的 Agent、Environment 和 Session。

**用法：**

1. 将下面代码保存为 `quickstart.sh`。

2. 确保已按「准备工作」配置好 `ARK_API_KEY` 环境变量，并已安装 `curl` 与 `jq`。

3. **执行**：

   ```Bash
   bash quickstart.sh
   ```

```Bash
#!/usr/bin/env bash
set -euo pipefail

export ARK_API_KEY="${ARK_API_KEY:?请先 export ARK_API_KEY}"
ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
RESOURCE_SUFFIX="$(date +%Y%m%d%H%M%S)-$RANDOM"

# Step 1: Create Agent
agent=$(
  curl -sS --fail-with-body "$ARK_BASE_URL/agents" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "name": "quick-start-agent-$RESOURCE_SUFFIX",
  "model": {"id": "doubao-seed-2-1-pro-260628"},
  "system": "你是一个高效的编程助手，擅长代码编写和问题排查。",
  "tools": [
    {"type": "agent_toolset_20260916"}
  ]
}
EOF
)
AGENT_ID=$(jq -er '.id' <<<"$agent")
echo "Agent ID: $AGENT_ID"

# Step 2: Create Environment
environment=$(
  curl -sS --fail-with-body "$ARK_BASE_URL/environments" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "name": "quick-start-env-$RESOURCE_SUFFIX",
  "config": {
    "type": "cloud",
    "networking": {"type": "unrestricted"}
  }
}
EOF
)
ENVIRONMENT_ID=$(jq -er '.id' <<<"$environment")
echo "Environment ID: $ENVIRONMENT_ID"

# Step 3: Create Session
session=$(
  curl -sS --fail-with-body "$ARK_BASE_URL/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "agent": "$AGENT_ID",
  "environment_id": "$ENVIRONMENT_ID",
  "title": "Quickstart session"
}
EOF
)
SESSION_ID=$(jq -er '.id' <<<"$session")
echo "Session ID: $SESSION_ID"

# Step 4: Open the SSE stream before sending the message
STREAM_DIR=$(mktemp -d)
STREAM_PIPE="$STREAM_DIR/events"
mkfifo "$STREAM_PIPE"

cleanup_stream() {
  exec 3<&- || true
  if kill -0 "$STREAM_PID" 2>/dev/null; then
    kill "$STREAM_PID" 2>/dev/null || true
  fi
  wait "$STREAM_PID" 2>/dev/null || true
  rm -f "$STREAM_PIPE"
  rmdir "$STREAM_DIR" 2>/dev/null || true
}

curl -sS -N --fail-with-body \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events/stream" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Accept: text/event-stream" >"$STREAM_PIPE" &
STREAM_PID=$!
exec 3<"$STREAM_PIPE"
trap cleanup_stream EXIT

stream_ready=false
while IFS= read -r line <&3; do
  if [[ $line == ": ready" ]]; then
    stream_ready=true
    break
  fi
done
if [[ $stream_ready != true ]]; then
  printf 'SSE stream closed before it was ready.\n' >&2
  exit 1
fi

# Send the user message after the stream is ready
curl -sS --fail-with-body \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- >/dev/null <<'EOF'
{
  "events": [
    {
      "type": "user.message",
      "content": [
        {"type": "text", "text": "用 Python 编写一个脚本，生成前 20 个斐波那契数，并将其保存到 fibonacci.txt。"}
      ]
    }
  ]
}
EOF

stream_finished=false
while IFS= read -r line <&3; do
  [[ $line == data:* ]] || continue
  json=${line:5}
  json=${json# }
  case $(jq -r '.type' <<<"$json") in
    agent.message)
      jq -j '.content[] | select(.type == "text") | .text' <<<"$json"
      ;;
    agent.tool_use)
      printf '\n[Using tool: %s]\n' "$(jq -r '.name' <<<"$json")"
      ;;
    session.status_idle)
      printf '\n\nAgent finished.\n'
      stream_finished=true
      break
      ;;
  esac
done

if [[ $stream_finished != true ]]; then
  printf 'SSE stream closed before the Agent finished.\n' >&2
  exit 1
fi

cleanup_stream
trap - EXIT
```

### SDK 完整示例

SDK 示例与上方的 cURL 完整脚本一致，运行结束后会保留本次创建的 Session、Environment 和 Agent，便于在控制台查看结果或继续复用。

需要清理时，按 Session、Agent、Environment 的顺序删除，删除前确认资源不再需要。删除 Session 会永久移除 Session 记录、所有事件和内置沙箱；删除 Agent 或 Environment 后无法恢复。

删除影响详情参见 [数据保留与删除影响](https://ark.volcengine.com/region:cn-beijing/docs/manage-session#checkpoint-retention)。

**Python**

```Python
import json
import os
import time

import httpx
from arkruntime import Ark


client = Ark(
    api_key=os.environ["ARK_API_KEY"],
    base_url="https://ark.cn-beijing.volces.com/api/v3",
)
suffix = str(int(time.time()))

agent = client.agents.create(
    name=f"quick-start-agent-{suffix}",
    model={"id": "doubao-seed-2-1-pro-260915"},
    system="你是一个高效的编程助手，擅长代码编写和问题排查。",
    tools=[{"type": "agent_toolset_20260916"}],
)
environment = client.environments.create(
    name=f"quick-start-env-{suffix}",
    config={
        "type": "cloud",
        "networking": {"type": "unrestricted"},
    },
)
session = client.sessions.create(
    agent=agent.id,
    environment_id=environment.id,
    title="Quickstart session",
)

stream_url = "https://ark.cn-beijing.volces.com/api/v3/sessions/{}/events/stream".format(session.id)
stream_headers = {
    "Authorization": "Bearer {}".format(os.environ["ARK_API_KEY"]),
    "Accept": "text/event-stream",
}
with httpx.stream(
    "GET", stream_url, headers=stream_headers, timeout=None
) as response:
    response.raise_for_status()
    lines = response.iter_lines()
    for line in lines:
        if line == ": ready":
            break
    else:
        raise RuntimeError("SSE stream closed before it was ready.")

    client.sessions.events.send(
        session.id,
        events=[
            {
                "type": "user.message",
                "content": [
                    {
                        "type": "text",
                        "text": "用 Python 输出前 20 个斐波那契数。",
                    }
                ],
            }
        ],
    )

    agent_finished = False
    for line in lines:
        if not line.startswith("data:"):
            continue
        data = line.removeprefix("data:").strip()
        if not data:
            continue
        event = json.loads(data)
        print(event)
        if event["type"] in {
            "session.status_idle",
            "session.status_terminated",
        }:
            agent_finished = True
            break
    if not agent_finished:
        raise RuntimeError("SSE stream closed before the Agent finished.")
```

**Go**

```Go
package main

import (
    "context"
    "fmt"
    "os"
    "time"

    "github.com/volcengine/ark-runtime-go/arkruntime"
    agentmodel "github.com/volcengine/ark-runtime-go/arkruntime/model/agent"
    envmodel "github.com/volcengine/ark-runtime-go/arkruntime/model/environment"
    sessionmodel "github.com/volcengine/ark-runtime-go/arkruntime/model/session"
)

func main() {
    ctx := context.Background()
    client := arkruntime.NewClientWithApiKey(
        os.Getenv("ARK_API_KEY"),
        arkruntime.WithBaseUrl("https://ark.cn-beijing.volces.com/api/v3"),
    )
    suffix := fmt.Sprint(time.Now().Unix())

    agent, err := client.CreateAgent(ctx, &agentmodel.CreateAgentRequest{
        Name:   "quick-start-agent-" + suffix,
        Model:  agentmodel.ModelConfig{ID: "doubao-seed-2-1-pro-260915"},
        System: agentmodel.NewOptString("你是一个高效的编程助手。"),
        Tools:  []agentmodel.ToolItem{{Type: "agent_toolset_20260916"}},
    })
    if err != nil {
        panic(err)
    }

    environment, err := client.CreateEnvironment(ctx, &envmodel.CreateEnvironmentRequest{
        Name: "quick-start-env-" + suffix,
        Config: envmodel.NewOptEnvConfig(envmodel.EnvConfig{
            Type: envmodel.EnvConfigTypeCloud,
            Networking: envmodel.NewOptNetworkingConfig(envmodel.NetworkingConfig{
                Type: envmodel.NetworkingTypeUnrestricted,
            }),
        }),
    })
    if err != nil {
        panic(err)
    }

    session, err := client.CreateSession(ctx, &sessionmodel.CreateSessionRequest{
        Agent:         sessionmodel.NewStringAgentIdentifier(agent.ID),
        EnvironmentID: sessionmodel.NewOptString(environment.ID),
        Title:         sessionmodel.NewOptString("Quickstart session"),
    })
    if err != nil {
        panic(err)
    }

    content := sessionmodel.ManagedAgentsMessageContentBlock{
        OneOf: sessionmodel.NewManagedAgentsTextBlockManagedAgentsMessageContentBlockSum(
            sessionmodel.ManagedAgentsTextBlock{Text: "用 Python 输出前 20 个斐波那契数。"},
        ),
    }
    event := sessionmodel.ManagedAgentsEventParams{
        OneOf: sessionmodel.NewManagedAgentsUserMessageEventParamsManagedAgentsEventParamsSum(
            sessionmodel.ManagedAgentsUserMessageEventParams{
                Content: []sessionmodel.ManagedAgentsMessageContentBlock{content},
            },
        ),
    }

    stream, err := client.StreamSessionEvents(ctx, session.ID)
    if err != nil {
        panic(err)
    }
    defer stream.Close()

    _, err = client.SendSessionEvents(ctx, session.ID, &sessionmodel.SendSessionEventsRequest{
        Events: []sessionmodel.ManagedAgentsEventParams{event},
    })
    if err != nil {
        panic(err)
    }

    agentFinished := false
    for stream.Next() {
        frame := stream.Event()
        fmt.Printf("%s: %s\n", frame.Type, frame.RawPayload)
        if frame.Type == "session.status_idle" || frame.Type == "session.status_terminated" {
            agentFinished = true
            break
        }
    }
    if err := stream.Err(); err != nil {
        panic(err)
    }
    if !agentFinished {
        panic("SSE stream closed before the Agent finished.")
    }
}
```

**Java**

```Java
package com.ark.sample;

import com.volcengine.ark.runtime.models.agent.Agent;
import com.volcengine.ark.runtime.models.agent.CreateAgentRequest;
import com.volcengine.ark.runtime.models.agent.ModelConfig;
import com.volcengine.ark.runtime.models.agent.ToolItem;
import com.volcengine.ark.runtime.models.environment.CreateEnvironmentRequest;
import com.volcengine.ark.runtime.models.environment.EnvConfig;
import com.volcengine.ark.runtime.models.environment.EnvConfigType;
import com.volcengine.ark.runtime.models.environment.Environment;
import com.volcengine.ark.runtime.models.environment.NetworkingConfig;
import com.volcengine.ark.runtime.models.environment.NetworkingType;
import com.volcengine.ark.runtime.models.session.AgentIdentifier;
import com.volcengine.ark.runtime.models.session.CreateSessionRequest;
import com.volcengine.ark.runtime.models.session.ManagedAgentsMessageContentBlock;
import com.volcengine.ark.runtime.models.session.ManagedAgentsTextBlock;
import com.volcengine.ark.runtime.models.session.ManagedAgentsUserMessageEventParams;
import com.volcengine.ark.runtime.models.session.SendSessionEventsRequest;
import com.volcengine.ark.runtime.models.session.Session;
import com.volcengine.ark.runtime.service.ArkService;
import okhttp3.ResponseBody;
import okio.BufferedSource;
import retrofit2.Response;

import java.util.Arrays;

public class ManagedAgentsQuickStart {
    public static void main(String[] args) throws Exception {
        ArkService service = ArkService.builder()
                .apiKey(System.getenv("ARK_API_KEY"))
                .baseUrl("https://ark.cn-beijing.volces.com/api/v3")
                .build();
        String suffix = String.valueOf(System.currentTimeMillis());

        Agent agent = service.createAgent(
                CreateAgentRequest.builder()
                        .name("quick-start-agent-" + suffix)
                        .model(ModelConfig.builder().id("doubao-seed-2-1-pro-260915").build())
                        .system("你是一个高效的编程助手。")
                        .tools(Arrays.asList(ToolItem.builder().type("agent_toolset_20260916").build()))
                        .build());
        Environment environment = service.createEnvironment(
                CreateEnvironmentRequest.builder()
                        .name("quick-start-env-" + suffix)
                        .config(EnvConfig.builder()
                                .type(EnvConfigType.CLOUD)
                                .networking(NetworkingConfig.builder()
                                        .type(NetworkingType.UNRESTRICTED)
                                        .build())
                                .build())
                        .build());
        Session session = service.createSession(
                CreateSessionRequest.builder()
                        .agent(AgentIdentifier.ofString(agent.getId()))
                        .environmentId(environment.getId())
                        .title("Quickstart session")
                        .build());

        try {
            ManagedAgentsTextBlock text = ManagedAgentsTextBlock.builder()
                    .text("用 Python 输出前 20 个斐波那契数。")
                    .build();
            ManagedAgentsUserMessageEventParams event =
                    ManagedAgentsUserMessageEventParams.builder()
                            .content(Arrays.<ManagedAgentsMessageContentBlock>asList(text))
                            .build();

            Response<ResponseBody> response =
                    service.streamSessionEvents(session.getId()).execute();
            if (!response.isSuccessful() || response.body() == null) {
                throw new IllegalStateException("Stream request failed: " + response.code());
            }
            try (ResponseBody body = response.body()) {
                BufferedSource source = body.source();

                // SSE only delivers events produced after the connection is established: wait for : ready before sending the message
                String line;
                boolean streamReady = false;
                while ((line = source.readUtf8Line()) != null) {
                    if (": ready".equals(line)) {
                        streamReady = true;
                        break;
                    }
                }
                if (!streamReady) {
                    throw new IllegalStateException(
                            "SSE stream closed before it was ready.");
                }

                service.sendSessionEvents(
                        session.getId(),
                        SendSessionEventsRequest.builder()
                                .events(Arrays.asList(event))
                                .build());

                boolean agentFinished = false;
                while ((line = source.readUtf8Line()) != null) {
                    if (!line.startsWith("data:")) {
                        continue;
                    }
                    String data = line.substring(5).trim();
                    System.out.println(data);
                    // Match the top-level type field to detect terminal states and avoid matching Agent reply text by substring
                    if (data.contains("\"type\":\"session.status_idle\"")
                            || data.contains("\"type\":\"session.status_terminated\"")) {
                        agentFinished = true;
                        break;
                    }
                }
                if (!agentFinished) {
                    throw new IllegalStateException(
                            "SSE stream closed before the Agent finished.");
                }
            }
        } finally {
            service.shutdownExecutor();
        }
    }
}
```

## 运行说明

当您发送用户事件时，方舟托管 Agent 会：

1. **配置沙箱**：您的环境配置决定了沙箱的构建方式。

2. **运行 Agent 循环**：方舟根据您的消息确定要使用哪些工具。

3. **执行工具**：启动沙箱，在沙箱内运行文件写入、bash 命令和其他工具调用。

4. **流式传输事件**：您会在 Agent 工作时收到实时更新。

5. **进入空闲状态**：当 Agent 没有更多任务要执行时，会发出 `session.status_idle` 事件。

## 设计建议

配置 Agent 和 Session 时，按照配置的生命周期区分长期能力与单次任务：

- **长期能力写入 Agent 定义**：通过 [创建智能体](https://ark.volcengine.com/region:cn-beijing/docs/create-agent-api) 或 [更新智能体](https://ark.volcengine.com/region:cn-beijing/docs/update-agent-api) 配置系统提示词、Skills、Tools 和 MCP Server，供多个 Session 复用。

- **单次任务通过 Session 事件传入**：通过 [发送会话事件](https://ark.volcengine.com/region:cn-beijing/docs/send-event-api) 发送 `user.message` 事件，不要将本次任务写入 Agent 的 `system` 字段。

将单次任务写入 `system` 会降低 Agent 定义的复用性；将长期规则放入 Session 事件则需要重复传输，也容易造成不同 Session 的配置不一致。

<a id="doc-2553715"></a>

---

## 快速入门（控制台）

> 来源：[https://docs.volcengine.com/docs/82379/2553715?lang=zh](https://docs.volcengine.com/docs/82379/2553715?lang=zh)

方舟 Managed Agents 控制台提供可视化界面，让你无需编写 API 代码即可创建、配置并测试 Agent。你可以在控制台里交互式地打磨 Agent 配置，验证行为符合预期后，再拿到对应的 ID 接入到自己的业务代码中。

> 首次访问需登录 [火山方舟控制台](https://ark.volcengine.com/region:cn-beijing/managed-agents/agents?projectName=default)，进入 **Managed Agents** 模块。

## 准备工作

> **说明**

- > 子账号需要具备 `ArkAgentDevAccess` 或更高权限的预设策略；按项目隔离权限时，还需要具备 `ArkGlobalInitAccess` 和项目级 `ArkAgentDevAccess`。

- > `ArkAgentDevAccess` 不允许创建或管理 API Key。如果当前账号不能创建 API Key，请联系账号管理员获取。

- > Managed Agents 服务和模型的开通需要由账号管理员完成。

### 1. 获取 API Key

访问 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)，单击 **创建 API Key**，作为后续接入业务代码的访问密钥。如果当前账号没有创建权限，请联系账号管理员获取可用的 API Key。

### 2. 开通 Managed Agents 服务

访问 [Managed Agents 开通页面](https://ark.volcengine.com/region:cn-beijing/openManagement?advancedActiveKey=manageAgent) 开通服务。

### 3. 开通模型服务

访问 [开通管理页面](https://ark.volcengine.com/region:cn-beijing/openManagement) 开通模型服务。

创建 Seedance Managed Agent 前，根据控制台提示开通 Seedance Managed Agent 使用权限及所需的模型和工具服务。

## 构建 Agent

### 1. 创建 Agent

Agent 是可版本化、可复用的智能体配置资产，定义角色、能力、行为边界和运行规则，是所有任务运行的模板和基准。

访问 [火山方舟控制台](https://ark.volcengine.com/region:cn-beijing/managed-agents/agents?projectName=default)，进入 **Managed Agents** 模块。在 **Agents** 页面单击 **创建 Agent**，跟随界面引导填写：

- **智能体类型**：根据任务类型选择通用 Agent、Seedance Managed Agent、Codex Agent 或 DeepSeek Harness Agent。

- **模型和系统提示词**：选择一个 **模型**，并编写 **系统提示词**，为 Agent 设定角色、做事风格与工作原则。

- **Skills**：从 **社区精选** 或 **Ark 预置** 中选择预置 **Skill**，或本地上传自定义 **Skill**，扩展 Agent 的领域能力。

- **Tools**：通用 Agent 与 Seedance Managed Agent 勾选内置的 **Agent Toolset**（如 `bash`、`edit`、`read`、`write` 等基础工具），让 Agent 能够读写文件、执行命令；Codex Agent 与 DeepSeek Harness Agent 的内置工具由运行时提供，`tools` 中配置的是平台工具集（如 `agent_toolset_20261001`，提供 `web_search`、`web_fetch`）。

- **MCPs**：以 URL 形式接入远程 **MCP Server**，把外部系统能力接入 Agent。

- **Multi Agents**：将多个 Agent 组合成协同工作流，一个 Agent 可以调用另一个 Agent 完成子任务。

保存后，控制台会为该 Agent 生成一个稳定的 `agent_id`。每次修改配置都会自动生成新版本，支持版本对比、回滚和灰度发布。

### 2. 创建 Environment

定义 Agent 的运行环境模板，预置依赖、环境变量和产物存储等。创建 Session 时绑定 Environment，确保代码在一致环境中执行。

在 [Environments 页面](https://ark.volcengine.com/region:cn-beijing/managed-agents/environments?projectName=default) 单击 **创建 Environment**，跟随界面引导填写：

- **类型**：选择 **云托管**（沙箱由方舟按需拉起、自动休眠）或 **自托管**（使用企业自建 Worker）。快速入门建议选择云托管。

- **预装包**：按需添加 `pip`、`apt` 依赖（如 `numpy`、`pandas`），沙箱首次启动时安装。

- **环境变量**：以键值对形式注入到沙箱进程，沙箱启动时自动加载，供 Agent 执行的代码和命令直接读取。常用于配置业务侧的非敏感参数，例如设置时区 `TZ=Asia/Shanghai`。

- **产物存储**：可选。需要长期保留 Agent 写入 `/mnt/session/outputs/` 的最终产物时，选择已授权的自有 TOS 目录；不选择时使用方舟公共 TOS，你需要在平台 TTL 到期前下载所需文件。

保存后得到一个稳定的 `environment_id`。

> **说明**

> 你的 TOS Bucket 必须与 Managed Agents 服务部署在同一地域。首次选择 TOS 目录时，如果控制台提示未授权，先按页面引导完成项目授权。

## 调试 Agent

在控制台里以交互方式测试 Agent。每次调试创建一个 Session，展示事件流、工具调用、输入输出完整记录，可随时回放。

Session 是一次独立的 Agent 任务运行会话，包含从发起、执行到结束的完整生命周期：

1. 在 [Sessions 页面](https://ark.volcengine.com/region:cn-beijing/managed-agents/sessions?projectName=default) 单击 **创建 Session**，选择要绑定的 **Agent** 和 **Environment**。Session 默认继承该 Environment 的产物存储配置。

2. 在 **Session 详情** 页面调试会话：

   - **发起**：在 **会话面板** 输入自然语言指令，或上传附件（表格、文档、代码、图片等）作为任务输入；也可以在创建 Session 时填写初始信息，直接带着第一个任务开始。

   - **观察**：**事件时间轴（Trace）** 实时呈现 Agent 的思考过程、工具调用、代码执行、错误重试等全链路节点。

   - **验证**：Session 结束后可查看 **最终交付产物**、**总耗时**、**Token 消耗**、**工具调用次数** 等运行统计，判断 Agent 行为是否符合预期。

反复调整 **系统提示词**、**Tools**、**Skills**，直到 Session 试跑结果符合预期。

## 从原型到代码

Agent 配置验证通过后，把它接入到业务代码中只需两步。

> **说明**

> 仅有 `ArkAgentDevAccess` 权限的子账号无法使用 Session 详情页的 **API 接入** 功能（创建并使用、选择使用）。需要以 API 方式调用时，请联系账号管理员获取 API Key。

### 1. 从控制台复制 ID

- 从 **Agent 详情页** 复制 `agent_id`。

- 从 **Environment 详情页** 复制 `environment_id`。

- 使用已获取的 API Key 作为访问密钥；如果当前账号不能创建 API Key，请联系账号管理员获取。

### 2. 在代码中引用它们创建 Session

将 `agent_id`、`environment_id` 和 API Key 填入下面的请求，创建一个绑定该 Agent 与环境的 Session：

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "agent-xxxxxxxxxxxxxx-xxxxx",
    "environment_id": "env-xxxxxxxxxxxxxx-xxxxx",
    "title": "My first session"
  }'
```

拿到返回的 `session_id` 后，即可通过 Events API 向 Session 发送消息，并通过 SSE 流式接收 Agent 的响应事件。详情请参见 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)。

<a id="doc-2662833"></a>

---

## 将零代码应用迁移至 Managed Agents

> 来源：[https://docs.volcengine.com/docs/82379/2662833?lang=zh](https://docs.volcengine.com/docs/82379/2662833?lang=zh)

应用实验室中的存量零代码应用可以通过控制台 **我的应用** 页面的 **迁移至 MA**（一键迁移入口）迁移至 **方舟 Managed Agents**。迁移配置会在 **快速开始** 中生成，按页面提示确认后创建 Agent、Environment 和测试 Session。

一键迁移只支持零代码应用（`BotType=NoCode`），一次处理一个应用。高代码应用（`BotType=ProCode`）的“迁移至 MA”按钮为禁用状态，请按手动重建方案处理。

## 迁移方式与适用范围

已发布的存量零代码应用仍可继续通过 Bot API 调用。应用实验室不再提供新建零代码应用的入口。自 2026 年 12 月 31 日 10:00（UTC+8）起，创建和更新接口同步停用；2027 年 2 月 24 日 10:00（UTC+8）起，应用实验室及 Bot API 正式下线，详细安排见[应用实验室及 Bot API 下线公告](https://ark.volcengine.com/region:cn-beijing/docs/app-lab-bot-api-deprecation)。需要继续使用相近能力时，打开 [我的应用](https://ark.volcengine.com/region:cn-beijing/assistant?projectName=default) 页面，在存量零代码应用卡片上点击 **迁移至 MA**。

| 场景                               | 是否支持一键迁移   | 处理方式                                          |
| ---------------------------------- | ------------------ | ------------------------------------------------- |
| 存量零代码应用（`BotType=NoCode`） | 支持               | 从存量应用发起迁移                                |
| 高代码应用（`BotType=ProCode`）    | 不支持             | 按手动重建方案处理                                |
| 一次迁移多个应用                   | 不支持             | 逐个应用发起迁移                                  |
| 新建应用                           | 不适用             | 通过快速开始新建                                  |
| 需要完全自定义 Agent、工具和调用链 | 不建议依赖默认迁移 | 按手动重建方案处理，或直接使用 Managed Agents API |

## 选择迁移方式

- **保留现有配置**：已有零代码 Bot，希望保留名称、描述、系统提示词和角色配置，优先使用一键迁移；迁移完成后可进入测试 Session。

- **高代码或深度定制**：高代码应用，或需要精确控制新 Agent 的模型、工具、MCP、技能和调用链，按手动重建方案处理。

- **全新 Agent**：打开控制台 [快速开始](https://ark.volcengine.com/region:cn-beijing/managed-agents/quickstart?projectName=default) 页面，点击 **自定义创建**，不经过 Bot 迁移。

原应用能力与 Managed Agents 能力并非一一对应。迁移前，先确认哪些配置可以自动转换，哪些能力需要迁移后重新配置。

| 应用能力                       | Managed Agents 对应能力                      | 迁移说明                                                                                                                                                            |
| ------------------------------ | -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 应用 ID（Bot ID）              | Agent 的 `tags`                              | 一键迁移写入 `Key=Id`、`Value=<源 Bot ID>` 的来源标签，不覆盖新 Agent 自身的 ID。                                                                                   |
| 应用名称和描述                 | Agent 的 `name` 和 `description`             | 一键迁移原样保留。                                                                                                                                                  |
| 系统提示词                     | Agent 的 `system`                            | 原样保留，包括换行，不自动改写或追加。                                                                                                                              |
| 推理接入点                     | Agent 的 `model.id`                          | 解析接入点对应的模型，并检查 Managed Agents 是否支持；模型不可选或查询失败时，按页面提示确认替换为 Seed 2.1 Turbo。                                                 |
| 联网内容插件（仅单聊）         | 内置 `web_search` 和 `web_fetch` 工具        | 不会自动迁移。迁移后按需要启用工具，并重新配置内容源、问题改写、引用条数和来源展示。                                                                                |
| 知识库插件（仅单聊）           | 记忆存储、MCP 或自定义工具                   | 不会自动迁移。少量静态参考内容可以整理到记忆存储；需要检索、重排或来源引用时，通过 MCP 或自定义工具接入原知识服务。                                                 |
| 计算器、网页解析插件（仅单聊） | 内置工具、MCP 或自定义工具                   | 不会自动迁移。计算任务可以评估 `bash` 或自定义工具；普通网页抓取可以评估 `web_fetch`。PDF、视频等特定解析能力需要单独验证。                                         |
| 群聊场景和角色配置             | `coordinator` 模式的主 Agent 和 N 个子 Agent | 配置可以自动转换，但原群聊的发言、上下文共享和指定角色回复能力不会等效保留，详见 [群聊配置映射](https://www.volcengine.com/docs/82379/2662833#group-chat-mapping)。 |
| Trace 服务                     | 控制台事件时间轴与 Session 事件流            | 不迁移 Trace 开关。迁移后使用 Managed Agents 的事件和 Session 观测能力。                                                                                            |

## 迁移前确认

迁移前不需要导出配置或手动创建资源。迁移配置会在快速开始中生成；Agent、Environment 和 Session 需要在快速开始中按提示确认创建。开始前，确认以下事项：

- 确认应用类型为 `BotType=NoCode`。

- 当前账号有权限使用 Managed Agents。服务未开通时，按页面提示完成开通；开通成功后自动继续。

- **模型兼容性**：若原接入点对应的模型不可选或查询失败，点击 **迁移至 MA** 后会弹出“确认替换模型”提示。确认后替换为 Seed 2.1 Turbo（`doubao-seed-2-1-turbo-260628`，界面显示 `doubao-seed-2-1-turbo（260628）`），其余角色保留原模型。

- **能力差异**：原应用的插件、知识库和群聊交互不会自动等效迁移，迁移后需要检查并补充配置。

- 准备 5 到 10 个真实问题，用于迁移完成后验证回答和工具调用。

迁移过程涉及以下核心对象：

| 概念            | 说明                                                                                      |
| --------------- | ----------------------------------------------------------------------------------------- |
| **Bot**         | 应用实验室中的存量零代码应用，通过 Bot API 调用。                                         |
| **Agent**       | Managed Agents 中的行为定义，包含模型、系统提示词、工具、技能、MCP 和多智能体协作配置。   |
| **Environment** | Agent 执行任务时使用的运行环境；迁移时在快速开始中选择创建新环境或复用已有环境。          |
| **Session**     | Agent 在指定 Environment 中运行的一次会话；迁移流程创建后，从快速开始页面打开该 Session。 |
| **Tags**        | Agent 上的来源标签，用于记录源 Bot ID 和源配置更新时间。                                  |

> **说明**

> 常见误解：迁移只保留名称、描述、系统提示词、模型和 Tags，不会自动启用原应用插件，也不会自动发送测试问题。创建测试 Session 后，需要进入会话手动发送问题验证。

## 一键迁移操作流程

从存量零代码应用发起迁移后，按以下步骤完成：

1. 打开 [我的应用](https://ark.volcengine.com/region:cn-beijing/assistant?projectName=default) 页面，找到需要迁移的存量零代码应用，点击卡片上的 **迁移至 MA**。高代码应用的按钮为禁用状态。

2. 如果原应用角色模型不可选或查询失败，在 **确认替换模型** 弹窗中确认是否替换为 `doubao-seed-2-1-turbo（260628）`；其余角色保留原模型。

3. 页面跳转到控制台 [快速开始](https://ark.volcengine.com/region:cn-beijing/managed-agents/quickstart?projectName=default) 页面，并在“创建并测试智能体”面板中自动填入迁移配置附件 `bot-migration.yaml` 和迁移指令。检查输入内容后点击 **发送**。

4. 快速开始读取迁移配置并展示 **信息确认** 卡。核对 Agent 名称、描述、模型、系统提示词、工具、MCP、多智能体和 Tags 后，点击 **确定** 创建 Agent。

5. Agent 创建后，在 **选择运行环境** 中选择 **创建新环境（推荐）** 或复用已有环境，点击 **提交**。

6. 在 **信息确认** 卡中核对环境配置（使用新环境时，默认类型为云环境、网络无限制、base 镜像、规格 1x），点击 **确定** 创建 Environment。

7. 在 **信息确认** 卡中核对 Session 标题、绑定的 Agent 和 Environment，点击 **确定** 创建 Session。

8. Session 创建完成后，快速开始展示迁移结果，并提供 Agent 详情页和测试 Session 入口；点击测试 Session 进入会话。

迁移过程中需要确认模型替换（如有）、点击发送迁移指令、确认创建 Agent、选择运行环境、确认创建 Environment 和 Session；不需要手动填写 Agent、Environment 和 Session 配置。

开通和模型处理规则如下：

| 情况                  | 处理方式                                                 |
| --------------------- | -------------------------------------------------------- |
| 已开通 Managed Agents | 直接继续迁移。                                           |
| 未开通 Managed Agents | 按页面提示完成服务开通。                                 |
| 开通成功              | 自动继续当前迁移。                                       |
| 开通取消或失败        | 不创建迁移资源，可以稍后重新发起。                       |
| 模型受支持            | 使用原应用对应的模型。                                   |
| 模型不受支持          | 在“确认替换模型”弹窗中确认替换为 Seed 2.1 Turbo 后继续。 |

迁移失败时，按阶段处理已经创建的资源：

| 失败阶段           | 资源处理                                           |
| ------------------ | -------------------------------------------------- |
| 配置校验失败       | 不创建迁移资源。                                   |
| 服务开通取消或失败 | 不创建迁移资源。                                   |
| 创建过程中部分失败 | 保留已创建的资源，继续完成未完成步骤，不重复创建。 |

全部步骤完成后，快速开始会展示迁移结果。点击测试 Session 入口即可进入可对话的 Session。

## 自动迁移的配置

点击 **迁移至 MA** 并完成模型替换确认（如有）后，系统会生成 `bot-migration.yaml`，并在快速开始页面填入迁移指令。该配置仅用于快速开始创建资源，不是公开迁移 API。以下示例说明转换结果，不需要手动编写或上传。只关心迁移操作时，可以直接看 [迁移完成后检查](https://www.volcengine.com/docs/82379/2662833#verify)。

最终创建仍遵循 Managed Agents 的创建 Agent 接口：`name` 和 `model` 必填，`description`、`system` 和 `tags` 可选。

迁移描述中的 `Tags[]` 使用 `Key`/`Value`；创建 Agent 后，对应 Agent 的 `tags[].key`/`tags[].value`。

### 单 Agent 配置映射

单聊应用按以下规则转换：

| Bot 来源字段                                 | 迁移描述字段            | Managed Agents 字段 | 转换规则                                                                                                          |
| -------------------------------------------- | ----------------------- | ------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `Name`                                       | `MainAgent.Name`        | `name`              | 原样保留。                                                                                                        |
| `Description`                                | `MainAgent.Description` | `description`       | 原样保留；空值不自动补写。                                                                                        |
| `NoCodeRuntimeConfig.LLMConfig.SystemPrompt` | `MainAgent.System`      | `system`            | 原样保留，包括换行，不自动改写或追加。                                                                            |
| `NoCodeRuntimeConfig.LLMConfig.EndpointId`   | `MainAgent.Model.Id`    | `model.id`          | 解析接入点对应的模型并检查 Managed Agents 是否支持；模型不可选或查询失败时，按页面提示确认替换为 Seed 2.1 Turbo。 |
| `Id`                                         | `MainAgent.Tags[]`      | `tags[]`            | 新增 `Key=Id`、`Value=<源 Bot ID>`；不覆盖新 Agent ID。                                                           |
| `UpdateTime`                                 | `MainAgent.Tags[]`      | `tags[]`            | 新增 `Key=UpdateTime`、`Value=<源配置更新时间>`；不覆盖新 Agent 的更新时间。                                      |

单 Agent 转换结果示例

```yaml
MainAgent:
  Name: "test"
  Description: "测试"
  Model:
    Id: "doubao-seed-2-0-lite-260428"
  System: "提示词测试一下"
  Tags:
    - Key: "Id"
      Value: "bot-20260924165617-hsl99"
    - Key: "UpdateTime"
      Value: "2026-09-24T08:59:50Z"
```

系统提示词中的换行会原样保留，多行提示词可以使用 YAML 多行文本写法。

### 群聊配置映射

群聊应用的配置可以自动转换，转换结果是一个主 Agent 和 N 个子 Agent，主 Agent 通过 `coordinator` 模式关联子 Agent。N 取 `Characters[]` 数组的实际长度，不固定为 3。

| Bot 来源字段或派生规则                             | 迁移描述字段           | Managed Agents 字段                        | 转换规则                                                                     |
| -------------------------------------------------- | ---------------------- | ------------------------------------------ | ---------------------------------------------------------------------------- |
| `NoCodeRuntimeConfig.GroupChatConfig.Characters[]` | `SubAgents[]`          | N 个子 Agent，以及主 Agent 的 `multiagent` | 逐项转换；不合并同模型或同提示词的角色。                                     |
| `Characters[].Name`                                | `SubAgents[].Name`     | 子 Agent 的 `name`                         | 原样保留；不传 `display_name`。                                              |
| `Characters[].LLMConfig.EndpointId`                | `SubAgents[].Model.Id` | 子 Agent 的 `model.id`                     | 每个角色单独解析和校验，不能统一改成同一个模型。                             |
| `Characters[].LLMConfig.SystemPrompt`              | `SubAgents[].System`   | 子 Agent 的 `system`                       | 各自原样保留，不合并到主 Agent。                                             |
| `Characters[].Id`                                  | `SubAgents[].Tags[]`   | 子 Agent 的 `tags[]`                       | 新增 `Key=Id`、`Value=<源 character ID>`。                                   |
| `UpdateTime`                                       | `MainAgent.Tags[]`     | 主 Agent 的 `tags[]`                       | 新增 `Key=UpdateTime`、`Value=<源配置更新时间>`；不覆盖新 Agent 的更新时间。 |
| 第一个角色经校验后的模型                           | `MainAgent.Model.Id`   | 主 Agent 的 `model.id`                     | 群聊原始配置没有主 Agent 模型时，沿用第一个角色已校验的模型。                |
| 固定协调提示词                                     | `MainAgent.System`     | 主 Agent 的 `system`                       | 使用固定协调提示词，不取任一角色的系统提示词。                               |
| 子 Agent 创建结果                                  | 快速开始自动关联       | 主 Agent 的 `multiagent.agents[]`          | 使用新建子 Agent 返回的真实 Agent ID，不能使用源 character ID。              |
| 固定模式                                           | 快速开始自动关联       | `multiagent.type`                          | 固定为 `coordinator`。                                                       |

`tags[]` 中的源 character ID 只用于来源追溯。主 Agent 关联子 Agent 时，注意以下字段：

- `multiagent.agents[].id` 必须使用子 Agent 创建后返回的真实 Agent ID。

- `multiagent.agents[].type` 使用 `agent`。

群聊转换结果示例（3 个角色）

```yaml
MainAgent:
  Name: "deep_research_tech"
  Description: ""
  Model:
    Id: "doubao-seed-2-1-turbo-260628"
  System: "你负责协调子 Agent 完成用户任务，根据任务需要分配工作并汇总结果。"
  Tags:
    - Key: "Id"
      Value: "bot-20261008120901-qfqqq"
    - Key: "UpdateTime"
      Value: "2026-10-08T04:12:47Z"

SubAgents:
  - Name: "角色1"
    Model:
      Id: "doubao-seed-2-1-turbo-260628"
    System: "测试"
    Tags:
      - Key: "Id"
        Value: "character-20261008120901-zkqn6"

  - Name: "角色2"
    Model:
      Id: "doubao-seed-2-1-turbo-260628"
    System: "测试"
    Tags:
      - Key: "Id"
        Value: "character-20261008120901-vqtsd"

  - Name: "角色3"
    Model:
      Id: "doubao-seed-2-1-turbo-260628"
    System: "测试"
    Tags:
      - Key: "Id"
        Value: "character-20261008120901-lzlcq"
```

示例中的 3 个角色只是示意，实际数量由 `Characters[]` 决定。阅读示例时注意以下规则：

- YAML 不包含最终的 `multiagent.agents[].id`，因为真实 Agent ID 要在子 Agent 创建后回填。

- 主、子 Agent 均省略 `tools`，沿用快速开始默认工具配置；这不表示原应用的插件已经等效迁移。

- 空数组、缺少关键字段或超过 20 个子 Agent 上限时，迁移不会创建资源，也不会截断角色。

`coordinator` 模式的行为如下：

- 主 Agent 按任务需要委派固定成员，并等待子 Agent 返回结果。

- 每次委派创建一次性子 Thread。

- 只支持一层委派。

> **说明**

> `coordinator` 是兼容模式，仅用于维护已有配置，不推荐新业务使用。新业务建议使用 `multiagent_20261001`。迁移后如需使用新的 Multi Agent 能力，参见 [Multi Agent](https://ark.volcengine.com/region:cn-beijing/docs/multi-agent)。

> **说明**

> 群聊行为差异：Managed Agents 的多智能体协作与 Bot API 的群聊机制不同。迁移后不能保证每个角色都发言或按固定顺序轮流发言，不能保证所有角色共享完整聊天历史，也不能保证用户可以指定某个角色回复。

### 不会等效迁移的配置和能力

| Bot 字段或能力                           | 一键迁移处理                         | 迁移后需要做什么                                  |
| ---------------------------------------- | ------------------------------------ | ------------------------------------------------- |
| `ActionConfig` 中的内容插件等配置        | 不按原插件配置转换                   | 检查并按需配置 Tools、MCP、Skills 或自定义工具。  |
| `PhaseConfig`                            | 不直接映射                           | 按 Managed Agents 能力重新配置搜索和处理流程。    |
| `OpeningRemarks`                         | 当前映射不覆盖                       | 按需要在新应用中补充开场白和推荐问题。            |
| `EnableTrace`                            | 不迁移                               | 使用 Managed Agents 的事件时间轴和 Session 事件。 |
| `UserName`                               | 不映射为 Agent 名称                  | 按新的交互方式处理。                              |
| `Status`、`PublishDomain`、`ProjectName` | 不作为 Agent 配置迁移                | 按新资源的发布和权限流程配置。                    |
| 历史消息                                 | 不迁移到新 Session                   | 不要把历史对话拼进系统提示词。                    |
| Bot 自定义 `Tags`                        | 除 `Id` 和 `UpdateTime` 外不承诺迁移 | 有业务依赖时手动补充。                            |
| `DisplayName`、`Metadata`、`Tools`       | 不传                                 | 迁移后检查最终 Agent 配置。                       |

> **说明**

> 默认工具不等于插件已迁移：迁移配置不指定 `tools`，新 Agent 会沿用快速开始默认工具配置，并在信息确认卡中展示（通用 Agent 默认为 `agent_toolset_20260916`）。默认工具可用不代表原应用的联网内容插件、知识库或外部调用已经等效迁移。进入新 Session 前，检查新 Agent 实际启用的工具和权限。

## 迁移完成后检查

迁移完成后，快速开始会展示本次迁移结果和运行资源。点击测试 Session 入口可以进入可对话的 Session。建议按以下清单检查：

1. Session 可以直接发送消息，Agent 能正常回复。

2. Agent 的名称、描述和系统提示词与源应用一致。

3. 模型符合解析结果；在“确认替换模型”弹窗中替换为 Seed 2.1 Turbo 时，确认这是预期选择。

4. `tags` 中的源 Bot ID 和源配置更新时间正确，新 Agent 自身的 ID 和更新时间没有被覆盖。

5. 群聊应用的角色数量与 `Characters[]` 一致，每个角色的名称、模型、系统提示词和来源 ID 正确。

6. 主 Agent 与子 Agent 的协作关系已建立。

7. 工具、插件、知识来源和权限符合预期；没有自动迁移的能力已经补充。

8. 用迁移前准备的真实问题回归，检查回答、工具调用和失败处理。

## 无法一键迁移时手动重建

以下情况建议手动重建：应用为高代码类型；需要精确设计模型、工具、MCP、技能和角色协作；一键迁移的校验无法通过；希望先修改配置再创建资源。

### 通过控制台手动重建

完整界面操作参见文档 [快速入门（控制台）](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-console)。

1. 打开 [智能体（Agents）](https://ark.volcengine.com/region:cn-beijing/managed-agents/agents?projectName=default)[ 页面](https://ark.volcengine.com/region:cn-beijing/managed-agents/agents?projectName=default)，单击 **创建智能体**。

2. 将原应用的名称、描述和系统提示词填写到 Agent 的对应配置中。

3. 选择 Managed Agents 支持的模型，并按能力映射表重新配置工具、技能、MCP 和知识来源。

4. 在 [环境页面](https://ark.volcengine.com/region:cn-beijing/managed-agents/environments?projectName=default) 创建 Environment，配置 Agent 运行所需的网络、依赖包、环境变量和产物存储。

5. 在 [会话页面](https://ark.volcengine.com/region:cn-beijing/managed-agents/sessions?projectName=default) 创建绑定 Agent 与 Environment 的 Session，使用原应用的典型问题完成回归测试。

6. 记录 `agent_id` 和 `environment_id`。业务服务使用这两个 ID 创建 Session，再通过 Session 事件接口发送消息和订阅事件。

   > **说明**

   > 迁移时，先选择 5 到 10 个真实问题做回归集。每次调整系统提示词或工具配置后，用同一批问题测试，能更快判断迁移后的 Agent 是否覆盖原能力。

   > **说明**

   > 知识库迁移边界：不要把应用中依赖检索、重排或来源引用的完整知识库直接写入记忆存储。记忆存储适合保存整理后的静态参考内容；需要保留原知识库检索能力时，通过 MCP 或自定义工具接入知识服务。完成知识问答回归验证前，保留原应用作为兜底。

### 通过 API 手动重建

当前没有 Bot 迁移专用的服务端 API。本节使用 Managed Agents 的普通创建和会话 API 手动重建资源，不会触发控制台的一键迁移流程。

如果业务代码已经调用 Bot API，新的调用链路需要先创建 Agent 和 Environment，再创建 Session、发送事件并订阅事件流。Bot ID 不能直接替换为 Agent ID。

> **保护 API Key**

> 不要把 API Key 写进代码仓库、日志或前端页面。这些位置会扩大明文密钥的可见范围，导致凭据泄露和未授权调用。迁移过程中如果需要多人协作，只共享应用配置和测试问题，不共享明文 API Key。

| 步骤                | 说明                                                                    |
| ------------------- | ----------------------------------------------------------------------- |
| 1. 创建 Agent       | 定义模型、系统提示词以及迁移后需要的工具、技能和 MCP，获得 `agent_id`。 |
| 2. 创建 Environment | 定义云沙箱网络、依赖包和环境变量，获得 `environment_id`。               |
| 3. 创建 Session     | 绑定 `agent_id` 与 `environment_id`，获得 `session_id`。                |
| 4. 发送输入事件     | 将原 Bot API 中的输入消息转换为 `user.message` 事件。                   |
| 5. 订阅事件流       | 使用 SSE 接收 Agent 回复、工具调用和状态事件。                          |

API 重建时，三个 ID 的传递关系如下：

```text
agent_id + environment_id -> 创建 session -> session_id
session_id + user.message -> 触发 Agent 执行 -> Session 事件流
```

创建 Agent 后，记录返回的 `agent_id`。创建 Environment 后，记录返回的 `environment_id`。创建 Session 后，记录返回的 `session_id`。业务服务后续发送消息和订阅事件，都围绕 `session_id` 执行。

可直接复用 [快速入门（代码）](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-code) 中的端到端示例：

- **创建 Agent**：参考 [创建 Agent](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-code#create_agent)。

- **创建环境**：参考 [创建环境](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-code#create_environment)。

- **创建 Session**：参考 [创建 Session](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-code#create_session)。

- **发送消息并接收流式响应**：参考 [发送消息并接收流式响应](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-code#send_message_stream)。

> **说明**

> 上下文迁移限制：Bot API 的 `messages` 数组不能原样作为 Managed Agents 的长期上下文迁移。Managed Agents 的上下文由 Session 事件维护。迁移时应把固定角色设定写入 Agent 的 `system`，把每次输入作为新的 `user.message` 事件发送。

> 不要把 Bot API 中的一轮多消息历史直接拼进 Agent 的系统提示词。这样会把临时对话变成永久规则，后续 Session 会持续继承错误的背景设定。固定角色、输出格式和工具使用规则写入 `system`；每次真实问题通过 `user.message` 发送。

手动 API 重建后，用原应用的真实用例验证以下结果：

- Agent 能按原系统提示词完成基础问答。

- 开启联网能力后，事件流中能看到 `web_search` 或 `web_fetch` 相关工具调用。

- 需要读写文件或运行脚本时，事件流中能看到 `bash`、`read`、`write` 等工具调用。

- 需要知识库能力时，答案能使用记忆存储、MCP 或自定义工具提供的信息。

- 业务侧收到完整的 `agent.message`，随后收到 `stop_reason.type = "end_turn"` 的 `session.status_idle`。

期望看到的事件轨迹如下：

```text
user.message           发送原零代码应用回归问题
agent.tool_use         调用 web_search、web_fetch、bash、read 或 write
agent.tool_result      返回工具执行结果
agent.message          输出完整回复
session.status_idle    stop_reason.type = end_turn
```

如果订阅时指定了 `event_deltas`，还会收到 `event_start` 和 `event_delta` 预览帧。预览帧不写入事件历史，验证以完整事件为准。

如果事件流与预期不一致，按以下方式排查：

- `session.status_idle` 的 `stop_reason.type` 为 `requires_action` 时，表示 Session 正在等待工具确认或结果，并不表示迁移用例已经执行完成。先处理对应的阻塞事件，再继续等待最终回复。

- 事件流里没有出现预期工具调用时，先检查 Agent 的工具配置，再检查系统提示词中是否明确说明了何时调用工具。

## 常见问题

### 哪些应用支持一键迁移？

仅支持应用实验室中 `BotType=NoCode` 的存量零代码应用。高代码应用（`BotType=ProCode`）不支持一键迁移。一键迁移一次只能处理一个应用，不支持批量迁移。

### 高代码应用为什么不能一键迁移？

高代码应用的配置结构和运行方式与零代码应用不同，当前一键迁移只覆盖零代码应用。高代码应用需要按手动重建方案，根据业务逻辑重新创建 Agent 和调用链路。

### Managed Agents 未开通时，开通后需要重新发起迁移吗？

不需要。开通成功后会继续当前迁移，不需要返回旧页面或再次点击迁移。开通取消或失败时不会创建迁移资源，可以稍后重新发起。

### 原应用使用的模型不受支持时怎么处理？

迁移会解析推理接入点对应的模型，并检查 Managed Agents 是否支持。模型不可选或查询失败时，页面会弹出“确认替换模型”提示，确认后替换为 Seed 2.1 Turbo，其余角色保留原模型。迁移完成后，可以在控制台按需要调整模型。

### 群聊应用可以一键迁移吗？

可以。群聊配置会转换为一个主 Agent 和 N 个子 Agent，并使用 `coordinator` 模式关联。角色数量由 `Characters[]` 决定，不固定为 3。迁移不会等效复现原群聊的发言顺序、共享聊天历史和指定角色回复能力。

### 迁移失败后会重复创建 Agent 吗？

不会。部分失败时，迁移会保留已创建的资源，继续完成未完成步骤，不会重复创建。

### 现有零代码应用还能继续通过 Bot API 调用吗？

可以。已发布的存量零代码应用仍可继续通过 Bot API 调用。应用实验室不再提供新建零代码应用的入口，存量业务可以按需要安排迁移。

### 旧插件、知识库和联网搜索配置会一起迁移吗？

不会自动等效迁移。迁移配置不指定 `tools`，新 Agent 沿用快速开始默认工具配置（通用 Agent 默认为 `agent_toolset_20260916`）。联网内容插件、知识库插件、计算器和网页解析插件都需要在迁移后重新配置和验证。

### 迁移后如何计费？

Managed Agents 与 Bot API 使用同一套方舟账号和 API Key 体系。Managed Agents 会按 Agent 运行过程中的模型 token、Agent 运行时长和工具调用次数计费。

详情参见 [Managed Agents 计费](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#managed-agents)。

### 还能创建新的零代码应用吗？

不能。应用实验室不再提供新建零代码应用的入口。已发布的存量应用仍可继续通过 Bot API 调用。

## 后续阅读

- [快速入门（代码）](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-code)：通过 API 创建 Agent、Environment 和 Session 的端到端示例。

- [快速入门（控制台）](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-console)：在控制台手动创建和调试 Agent 的完整界面操作。

- [Multi Agent](https://ark.volcengine.com/region:cn-beijing/docs/multi-agent)：了解 `multiagent_20261001` 与 `coordinator` 的协作模式。

- [Managed Agents 计费](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#managed-agents)：查看模型 token、运行时长和工具调用计费。

## 清理测试资源

如果只是验证迁移流程，确认不再需要测试资源后，按 Session、Agent、Environment 的顺序删除：

- 调用 [删除会话](https://ark.volcengine.com/region:cn-beijing/docs/delete-session-api) 删除测试 Session。

- 调用 [删除智能体](https://ark.volcengine.com/region:cn-beijing/docs/delete-agent-api) 删除测试 Agent。

- 调用 [删除环境](https://ark.volcengine.com/region:cn-beijing/docs/delete-environment-api) 删除测试 Environment。

> **警告**

> 只删除本次创建、且记录了精确 ID 的资源。删除操作不可恢复，不要按名称模糊匹配批量删除。已经接入业务代码的 Agent 和 Environment 不要删除。

<a id="doc-2553716"></a>

---

## Agent

> 来源：[https://docs.volcengine.com/docs/82379/2553716?lang=zh](https://docs.volcengine.com/docs/82379/2553716?lang=zh)

方舟 Managed Agents 是火山方舟平台推出的全托管 Agent 服务，给您带来开箱即用的 Agent 体验。Agent 是方舟 Managed Agents 的基础元件，是一套包含基本信息、System Prompt、扩展能力（Skills、Tools、MCP 等）的配置模板，可以被任意 Session 复用，并支持版本化管理。

Agent 的完整字段定义（包括名称、模型、System Prompt、Skills、Tools、MCP、多智能体协作、上下文压缩、元数据等），请参见 [创建智能体](https://ark.volcengine.com/region:cn-beijing/docs/create-agent-api)。

## 准备工作

1. 获取 API Key。API Key 是调用方舟平台模型和服务的鉴权信息。

   访问 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，创建你的 API Key。

2. 安装 `curl` 和 `jq`，并配置环境变量。API Key 是敏感信息，一旦意外泄露，可能会造成资金损失或安全风险，因此不要在代码中明文写入 API Key，应将其配置到环境变量中。

   将以下命令中的 `your_api_key_here` 替换为你的 API Key，并在终端中运行命令，即可将 API Key 配置到环境变量中。详见 [环境变量配置指南](https://ark.volcengine.com/region:cn-beijing/docs/environment-variable-configuration-guide)。

   **macOS**

```Bash
   export ARK_API_KEY="your_api_key_here"
```

**Linux**

```Bash
   export ARK_API_KEY="your_api_key_here"
```

**Windows_CMD**

```CMD
   setx ARK_API_KEY "your_api_key_here"
```

**Windows_PowerShell**

```PowerShell
   $env:ARK_API_KEY = "your_api_key_here"
```

3. 开通 Managed Agents 服务。

   访问 [Managed Agents 开通页面](https://ark.volcengine.com/region:cn-beijing/openManagement?advancedActiveKey=manageAgent) 开通服务。

4. 开通模型服务。

   访问 [开通管理](https://ark.volcengine.com/region:cn-beijing/openManagement) 页面，开通模型服务。

## 选择智能体类型

Agent 用 `base_agent` 字段选择智能体类型。不同智能体类型由不同的运行引擎执行；同一套 Agent 公共字段（模型、System Prompt、Skills、Tools、MCP 等）可以配给不同智能体类型。

`base_agent` 的取值与适用场景：

| **base_agent**               | 智能体类型             | 运行引擎         | 适用场景                                                                                                |
| ---------------------------- | ---------------------- | ---------------- | ------------------------------------------------------------------------------------------------------- |
| `ark_agent_preview`          | 通用 Agent             | 平台内置引擎     | 适用于代码执行、内容检索和文档处理等通用任务。                                                          |
| `ultra_vision_agent_preview` | Seedance Managed Agent | 平台内置引擎     | 适用于图片生成、视频生成、视觉搜索和视频合成等任务。                                                    |
| `codex`                      | Codex Agent            | Codex            | 完整还原 Codex 原生 Agent Loop 与内置工具，开箱即享原生的代码编写、终端调试与多步工程修复体验。         |
| `deepseek-harness`           | DeepSeek Harness Agent | DeepSeek Harness | 完整还原 DeepSeek 开源 Harness 的原生架构，保留其插件化机制与工具调用逻辑，适合复杂研发与定制编排任务。 |

其中 `ark_agent_preview` 与 `ultra_vision_agent_preview` 都由平台内置引擎执行；`codex` 与 `deepseek-harness` 分别由 Codex 与 DeepSeek Harness 执行。对应关系如下图：

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/runtime-architecture-v3.svg)

`base_agent` 在创建 Agent 时冻结，创建后不能修改。需要切换智能体类型时，必须新建 Agent。

### 能力差异

通用 Agent 与 Seedance Managed Agent 使用相同的平台内置引擎，但对模型和工具的要求不同。四种智能体类型均支持远程 MCP 和自定义工具，其他能力与配置要求见下表。

| 能力或配置             | 通用 Agent                     | Seedance Managed Agent               | Codex Agent                                                    | DeepSeek Harness Agent               |
| ---------------------- | ------------------------------ | ------------------------------------ | -------------------------------------------------------------- | ------------------------------------ |
| 多模态工具             | 支持                           | 支持                                 | 支持                                                           | 支持                                 |
| 子 Agent 编排          | 支持（平台 Multi Agent）       | 支持（平台 Multi Agent）             | 支持（映射到 Codex 原生 Subagent，委派成员必须是 Codex Agent） | 支持（映射到 DSH 子 Agent Preset）   |
| 上下文压缩             | 支持压缩阈值与自定义压缩提示词 | 支持压缩阈值；压缩提示词使用内置版本 | 支持压缩阈值与自定义压缩提示词                                 | 支持压缩阈值；压缩提示词使用内置版本 |
| 自托管环境             | 支持                           | 支持                                 | 不支持                                                         | 不支持                               |
| 平台 Memory Store 资源 | 支持                           | 支持                                 | 不支持                                                         | 不支持                               |
| Dream 素材与产出       | 支持                           | 支持                                 | 不支持                                                         | 不支持                               |
| 独立沙箱实例           | 支持，`runtime` 填 `loop`      | 支持，`runtime` 填 `loop`            | 支持，`runtime` 填 `codex`                                     | 支持，`runtime` 填 `dsh`             |

**Seedance Managed Agent 的必选工具**：必须同时配置 `agent_toolset_20260916` 和 `agent_toolset_multimodal_20260825`；在多模态工具集中启用 `image_generate`、`visual_search`、`compose_video`、`general_search` 和 `todo_write`。

平台 Memory Store 指会话通过 `resources` 挂载的 Memory Store 资源。Codex 自身的原生记忆（`features.memories` 等）由 Codex 自己保存，不读写平台 Memory Store，两者不是同一套机制。

`codex` 与 `deepseek-harness` 的专属配置放在 `base_agent_runtime`（前者是 Codex `config.toml` 的 JSON 结构，后者是强类型配置结构）。字段类型、枚举、默认值与配置说明见 [创建智能体](https://ark.volcengine.com/region:cn-beijing/docs/create-agent-api) 的 `base_agent_runtime`。

## 创建 Agent

创建 Agent 后，接口会返回一个稳定的 Agent ID 和初始版本号 `1`。后续创建 Session 时，可以直接引用这个 Agent ID。

下面的示例使用通用 Agent 创建一个带内置工具集和自定义 Skill 的热点新闻 Agent，显式配置内置工具的启用状态和权限策略，并将响应中的 Agent ID 与当前版本保存到环境变量：

> **说明**

> 示例中挂载的自定义 Skill 需要先取得 `skill_id`。如果尚未上传自定义 Skill，请先参见 [Skills 指南](https://ark.volcengine.com/region:cn-beijing/docs/skills) 上传，再把返回的 `skill_id` 写入 Agent 的 `skills` 数组。

```Bash
AGENT_RESPONSE=$(curl -sS --fail-with-body https://ark.cn-beijing.volces.com/api/v3/agents \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "NewsAgent01",
    "model": {
      "id": "doubao-seed-2-1-pro-260628",
      "speed": "standard"
    },
    "description": "将热点新闻总结为图片的小助手。",
    "system": "你是一名热点新闻查询总结小助手，可将每天的前 10 条热点新闻以摘要图片的方式总结出来。",
    "skills": [
      {
        "type": "custom",
        "skill_id": "<SKILL_ID>"
      }
    ],
    "tools": [
      {
        "type": "agent_toolset_20260916",
        "default_config": {
          "enabled": true,
          "permission_policy": {
            "type": "always_allow"
          }
        }
      }
    ]
  }') || exit 1

jq . <<<"$AGENT_RESPONSE" || exit 1
AGENT_ID=$(jq -er '.id' <<<"$AGENT_RESPONSE") || exit 1
AGENT_VERSION=$(jq -er '.version' <<<"$AGENT_RESPONSE") || exit 1
export AGENT_ID AGENT_VERSION
printf 'Agent ID: %s\nAgent version: %s\n' "$AGENT_ID" "$AGENT_VERSION"
```

其中 `skill-yyyyMMddHHmmss-a1b2****e5` 表示你上传自定义 Skill 后获得的 `skill_id`。

示例响应如下：

```Plain Text
{
  "id": "agent-yyyyMMddHHmmss-a1b2****e5",
  "type": "agent",
  "name": "NewsAgent01",
  "description": "将热点新闻总结为图片的小助手。",
  "version": 1,
  "model": {
    "id": "doubao-seed-2-1-pro-260628",
    "speed": "standard"
  },
  "system": "你是一名热点新闻查询总结小助手，可将每天的前 10 条热点新闻以摘要图片的方式总结出来。",
  "tools": [
    {
      "type": "agent_toolset_20260916",
      "default_config": {
        "enabled": true,
        "permission_policy": {
          "type": "always_allow"
        }
      }
    }
  ],
  "skills": [
    {
      "type": "custom",
      "skill_id": "skill-yyyyMMddHHmmss-a1b2****e5"
    }
  ],
  "created_at": "2026-08-12T08:14:35Z",
  "updated_at": "2026-08-12T08:14:35Z"
}
```

## 更新 Agent 与版本

Agent 是版本化资源。每次更新配置时，都需要显式传入当前版本号；如果版本号不匹配，更新会失败。更新成功后，系统会生成一个新版本。

以下示例先查询 Agent 的当前版本，再提交更新。运行本页的创建示例后，可以直接复用 `AGENT_ID`；更新其他 Agent 时，先将其 ID 写入该环境变量。

```Bash
: "${AGENT_ID:?Run the create example first or set AGENT_ID}"

CURRENT_AGENT=$(curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/agents/$AGENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY") || exit 1
AGENT_VERSION=$(jq -er '.version' <<<"$CURRENT_AGENT") || exit 1

UPDATE_RESPONSE=$(curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/agents/$AGENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<EOF
{
    "version": $AGENT_VERSION,
    "system": "你是一名热点新闻查询总结小助手，可将每天的前 10 条热点新闻以摘要图片和音频播报的方式总结出来。",
    "skills": [
      {
        "type": "custom",
        "skill_id": "<SKILL_ID_1>"
      },
      {
        "type": "custom",
        "skill_id": "<SKILL_ID_2>"
      }
    ]
}
EOF
) || exit 1

jq . <<<"$UPDATE_RESPONSE" || exit 1
AGENT_VERSION=$(jq -er '.version' <<<"$UPDATE_RESPONSE") || exit 1
export AGENT_VERSION
printf 'Updated Agent version: %s\n' "$AGENT_VERSION"
```

示例响应如下：

```Plain Text
{
  "id": "agent-yyyyMMddHHmmss-a1b2****e5",
  "type": "agent",
  "name": "NewsAgent01",
  "description": "将热点新闻总结为图片的小助手。",
  "version": 2,
  "model": {
    "id": "doubao-seed-2-1-pro-260628",
    "speed": "standard"
  },
  "system": "你是一名热点新闻查询总结小助手，可将每天的前 10 条热点新闻以摘要图片和音频播报的方式总结出来。",
  "tools": [
    {
      "type": "agent_toolset_20260916",
      "default_config": {
        "enabled": true,
        "permission_policy": {
          "type": "always_allow"
        }
      }
    }
  ],
  "skills": [
    {
      "type": "custom",
      "skill_id": "skill-yyyyMMddHHmmss-a1b2****e5"
    },
    {
      "type": "custom",
      "skill_id": "skill-yyyyMMddHHmmss-a1b2****e5"
    }
  ],
  "created_at": "2026-08-12T08:14:35Z",
  "updated_at": "2026-08-12T08:25:21Z"
}
```

更新 Agent 时，建议关注以下规则：

- 更新请求必须带当前 `version`。

- 修改配置后会生成新的 Agent 版本。

- 更新接口返回 HTTP 400 `InvalidParameter` 且错误信息包含 `version: conflict` 时，说明其他请求已经更新了该 Agent。重新查询 Agent，合并最新配置后再提交，不要只递增本地版本号。

- 如果某些字段保持不变，可以只传需要修改的字段；例如只更新 `system` 时，不需要重复传 `tools`。

- `mcp_servers`、`tools` 和 `skills` 都使用整体替换逻辑。请求体一旦传入其中一个数组，服务端会用该数组整体覆盖对应的当前配置，不会在原有基础上追加。

- 如果只想新增或调整其中一项，先查询 Agent 的最新配置，在本地合并需要保留的条目，再把完整数组与当前 `version` 一起写回。

| 取值          | **mcp_servers**、**tools** 和 **skills** 的处理方式 | 适用场景                              |
| ------------- | --------------------------------------------------- | ------------------------------------- |
| 省略或 `null` | 保留对应字段的当前配置。                            | 只更新其他字段。                      |
| 空数组 `[]`   | 清空对应字段的已保存配置。                          | 明确移除全部 MCP Server、工具或技能。 |
| 非空数组      | 使用请求中的数组整体替换当前配置。                  | 先读取并合并所有需要保留的条目。      |

> **说明**

> 如需限制主 Agent 的内置工具范围，请显式配置内置工具集并关闭默认范围，不要通过清空 `tools` 实现。详情请参见 [核对默认工具范围](https://ark.volcengine.com/region:cn-beijing/docs/tools#tool-defaults-and-boundaries)。

## 归档或删除 Agent

不再希望新 Session 使用某个 Agent，但仍需保留配置和历史版本时，调用 [归档智能体](https://ark.volcengine.com/region:cn-beijing/docs/archive-agent-api)：

```Bash
curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/agents/<AGENT_ID>/archive" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

归档成功后，该 Agent 不能再更新，也不能用于创建新 Session，但配置和历史版本仍可查询。已有 Session 不受影响，继续使用创建时保存的 Agent 配置快照。

如果确定不再需要保留 Agent 及其历史版本，再调用 [删除智能体](https://ark.volcengine.com/region:cn-beijing/docs/delete-agent-api)。`archived_at` 已有值（已归档）的 Agent 仍可删除，但删除不可恢复；存在 `status` 为 `running`（运行中）的关联 Session 时，需要先等待任务结束或处理中断。

## 设计建议

- 把稳定能力放进 Agent，把一次性任务放进 Session 事件。

- `system` 只定义角色、约束和长期规则，不要把当前任务直接写进 `system`。

- 需要外部系统能力时，优先使用 MCP。

- 需要复用领域知识或执行规范时，优先挂载 Skills，而不是把大段操作手册直接塞进 `system`。

<a id="doc-2553717"></a>

---

## Skills

> 来源：[https://docs.volcengine.com/docs/82379/2553717?lang=zh](https://docs.volcengine.com/docs/82379/2553717?lang=zh)

Skills 是可复用的能力包，用于给 Agent 补充领域知识、操作流程和最佳实践。与直接把大量规则写进 `system` 不同，Skills 更适合承载可复用、可维护的专业能力。

## 获取 Skills

方舟 Managed Agents 支持三类 Skills 来源：

- **社区精选**：从 SkillHub 选择公共 Skills（`type=skill_hub`）。

- **Ark 预置**：从平台预置 Skills 选择（`type=ark`）。

- **自定义 Skills**：通过 [创建技能](https://ark.volcengine.com/region:cn-beijing/docs/create-skill-api) 接口上传本地 Skills（`type=custom`）。

### 方式 1：从社区精选选择 SkillHub Skills

如果你要使用 SkillHub 中的公共 Skills，可以在 Agent 的 Skills 选择器中选择 **社区精选** 页签，或前往 [SkillHub 页面](https://console.volcengine.com/skillhub) 查看 Skill ID。选择完成后，把对应 Skill ID 写入 Agent 的 `skills` 数组，`type` 使用 `skill_hub`。

### 方式 2：从 Ark 预置选择平台预置 Skills

如果你要使用平台预置 Skills，可以在 Agent 的 Skills 选择器中选择 **Ark 预置** 页签，或在 **Skills** 页面的 **预置** 页签查看。平台预置 Skills 由平台统一维护，你不需要自己上传文件，也不需要关心版本包结构；选择完成后，把对应 Skill ID 写入 Agent 的 `skills` 数组，`type` 使用 `ark`。

如需通过 API 查询 Ark 预置 Skill ID，可以调用 [查询技能列表](https://ark.volcengine.com/region:cn-beijing/docs/list-skills-api) 并传入 `source=ark`。

### 方式 3：上传自定义 Skills

如果预置 Skills 无法覆盖你的场景，可以先通过 [创建技能](https://ark.volcengine.com/region:cn-beijing/docs/create-skill-api) 接口上传本地 Skills，再在 Agent 中引用返回的 `skill_id`。

通过 API 创建自定义 Skills 时，支持两种上传方式：

- **按文件上传**：逐个上传同一个 Skill 目录中的文件，并保留目录结构。

- **ZIP 上传**：将一个完整 Skill 目录打包成 ZIP 文件后上传。

> **说明**

> 每次请求只能创建一个 Skill，且技能文件中必须包含且仅包含一个 `SKILL.md`。

#### 上传限制与目录建议

按以下约束组织自定义 Skills：

- 每次请求上传的原始文件总大小不超过 **30 MiB**。

- 单个版本最多包含 **500** 个文件。

- ZIP 解压后单个文件不超过 **30 MiB**，全部文件总大小不超过 **120 MiB**。

- 所有文件必须位于同一个顶层目录，且该目录下必须直接包含且仅包含 **1 个** `SKILL.md`。

ZIP 包使用统一顶层目录，`SKILL.md` 放在顶层目录的直接子级：

```text
basic_math.zip
└── basic_math/
    ├── SKILL.md
    └── meta.json
```

#### 按文件上传

按文件上传适合在构建流程中逐个组织文件。重复传入 `files[]`，并在每个字段的 `filename=` 中填写文件上传后在 Skill 中的路径。

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/skills \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -F "display_title=Web Artifacts Builder" \
  -F "files[]=@./basic_math/SKILL.md;filename=basic_math/SKILL.md;type=text/markdown" \
  -F "files[]=@./basic_math/scripts/init.sh;filename=basic_math/scripts/init.sh;type=text/plain"
```

其中：

- `files[]` 是按文件上传使用的字段名。

- `@` 后面是本地真实路径。

- `filename=` 指定文件上传后在 Skill 中的路径，例如 `basic_math/SKILL.md`。

- 所有 `filename=` 必须使用同一个顶层目录，例如 `basic_math/`。

- `type=` 是 MIME 类型，可以省略。

#### ZIP 上传

ZIP 方式更适合把整个 Skill 目录一次性打包上传：

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/skills \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -F "files=@./basic_math.zip;type=application/zip"
```

成功上传后，接口会返回 Skill 记录，重点关注 `id`、`latest_version`、`display_title` 和 `source`：

```json
{
  "id": "skill-yyyyMMddHHmmss-a1b2****2c",
  "object": "skill",
  "created_at": 1790433025,
  "description": "Perform basic arithmetic operations.",
  "latest_version": "1",
  "display_title": "basic-math",
  "source": "custom",
  "updated_at": 1790433025,
  "name": "basic-math"
}
```

其中 `id` 就是后续挂载到 Agent 时要引用的 `skill_id`。

## 为已有 Skill 创建新版本

已经通过 [创建技能](https://ark.volcengine.com/region:cn-beijing/docs/create-skill-api) 创建过自定义 Skill 并取得 `skill_id` 后，如果需要更新技能内容，可以调用 [创建新版本的技能](https://ark.volcengine.com/region:cn-beijing/docs/create-skill-version-api)（`POST /api/v3/skills/{skill_id}/versions`）为该 Skill 创建新版本。

创建新版本与首次上传使用不同的接口，但上传方式和 Skill 包规则相同：既可以按文件上传，也可以上传 ZIP 文件，并沿用上文的目录结构与大小限制。

创建成功后，请保存响应中的 `version`（服务端在当前最大版本号的基础上加 1）。该技能的 `latest_version`、`name` 和 `description` 会同步更新为新版本内容，其中 `name` 和 `description` 取自新版本 `SKILL.md` 的 YAML frontmatter；`display_title` 省略时使用 `SKILL.md` 中的 `name`。在 Agent 的 `skills` 中引用该 Skill 时，可以用 `version` 指定要使用的版本。

Skill 更新后，已有 Session 不会自动使用新版本。已有 Session 使用创建时冻结的 Agent 版本和 Skill 版本；要让已有 Session 使用新 Skill，先调用 [更新智能体](https://ark.volcengine.com/region:cn-beijing/docs/update-agent-api) 更新 Agent 生成新版本，再通过 [升级会话](https://ark.volcengine.com/region:cn-beijing/docs/upgrade-session-api) 升级 Session。

## 在 Agent 上引用 Skills

获取 Skills 后，你需要在 [创建智能体](https://ark.volcengine.com/region:cn-beijing/docs/create-agent-api) 或 [更新智能体](https://ark.volcengine.com/region:cn-beijing/docs/update-agent-api) 的 `skills` 字段中引用 Skill。

- **社区精选**：从 SkillHub 选择后，把对应 Skill ID 写入 `skills`，`type` 使用 `skill_hub`。

- **Ark 预置**：从 Ark 预置选择后，把对应 Skill ID 写入 `skills`，`type` 使用 `ark`。

- **自定义 Skills**：先调用 [创建技能](https://ark.volcengine.com/region:cn-beijing/docs/create-skill-api) 上传，拿到 `skill_id` 后再写入 `skills`。如果需要指定自定义 Skill 的版本，请显式传入 `version`；不指定 `version` 时使用该 Skill 的 `latest_version`。

> **说明**

> 单个 Agent 最多可配置 50 个 Skills。

> **说明**

> Skills 随 Agent 配置生效。多个 Session 即使绑定同一个沙箱实例，也按各自的 Agent 配置安装 Skills，不会因为共用实例自动共享 Skills。共享实例下的资源归属详见 [多个 Session 共用实例时的资源边界](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview#shared-sandbox-resource-boundaries)。

### `skills` 字段结构

在创建 Agent 或更新 Agent 的请求中，每个 Skill 条目都通过 `skills` 数组声明。关于字段结构的详细信息，请参见 [创建智能体](https://ark.volcengine.com/region:cn-beijing/docs/create-agent-api) 和 [更新智能体](https://ark.volcengine.com/region:cn-beijing/docs/update-agent-api)。

### 示例代码

示例如下：

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/agents \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "数据处理 Agent",
    "model": {
      "id": "doubao-seed-2-1-pro-260628"
    },
    "skills": [
      {
        "type": "skill_hub",
        "skill_id": "<SKILL_HUB_SKILL_ID>"
      },
      {
        "type": "custom",
        "skill_id": "<CUSTOM_SKILL_ID>",
        "version": "1"
      }
    ]
  }'
```

其中：

- `<SKILL_HUB_SKILL_ID>` 表示你从 [SkillHub 页面](https://console.volcengine.com/skillhub) 查到的社区精选 Skill ID。

- `<CUSTOM_SKILL_ID>` 表示 [创建技能](https://ark.volcengine.com/region:cn-beijing/docs/create-skill-api) 返回的自定义 Skill ID。

## 管理 Skill 和版本

创建或使用 Skill 后，可以按需盘点 Skill 库、查看历史版本、下载版本内容，或清理不再需要的版本和 Skill。

### 盘点 Skill 库

调用 [查询技能列表](https://ark.volcengine.com/region:cn-beijing/docs/list-skills-api) 查询当前账号的自定义 Skill 和平台预置 Skill。可通过 `source` 指定查询范围：`custom` 返回当前账号的自定义 Skill，`ark` 返回平台预置 Skill，省略时返回两类。该接口不支持查询 Skill Hub 技能。

需要查看单个 Skill 的详情（例如 `latest_version`）时，调用 [查询技能详情](https://ark.volcengine.com/region:cn-beijing/docs/get-skill-api)。

### 查看 Skill 版本

调用 [查询技能的版本列表](https://ark.volcengine.com/region:cn-beijing/docs/list-skill-versions-api)（`GET /api/v3/skills/{skill_id}/versions`）查询指定 Skill 的历史版本，结果按创建时间倒序排列。请求支持以下查询参数：

- `limit`：每页返回的版本数量，默认 20，取值范围 1～100。

- `page`：首次请求省略；后续请求将上一页响应中的 `next_page` 原样传入。

响应中的 `data` 包含每个版本的 `id`、`skill_id`、`version`、`display_title`、`description`、`type` 和 `created_at` 等字段，`has_more` 表示是否还有下一页。`version` 用于查询、下载或删除指定版本；`latest_version` 只表示最新版本号，不能代替历史版本列表。

例如，查询 `basic_math` 的版本列表，返回结果类似：

```json
{
  "data": [
    {
      "id": "skillver-yyyyMMddHHmmss-a1b2****2c",
      "type": "skill_version",
      "skill_id": "skill-yyyyMMddHHmmss-a1b2****2c",
      "version": "2",
      "display_title": "basic-math",
      "description": "Perform basic arithmetic operations.",
      "created_at": "2026-09-22T10:25:10Z"
    },
    {
      "id": "skillver-yyyyMMddHHmmss-c3d4****5e",
      "type": "skill_version",
      "skill_id": "skill-yyyyMMddHHmmss-a1b2****2c",
      "version": "1",
      "display_title": "basic-math",
      "description": "Perform basic arithmetic operations.",
      "created_at": "2026-09-20T10:15:00Z"
    }
  ],
  "has_more": false
}
```

需要查看某个版本的详情（不返回技能文件内容）时，调用 [查询指定版本的技能](https://ark.volcengine.com/region:cn-beijing/docs/get-skill-version-api)；需要获取该版本的 ZIP 包下载地址时，调用 [下载指定版本的技能](https://ark.volcengine.com/region:cn-beijing/docs/download-skill-version-content-api)。

### 清理版本和 Skill

删除指定版本和删除 Skill 仅适用于自定义 Skill，删除操作不可恢复。清理不再需要的版本时调用 [删除指定版本的技能](https://ark.volcengine.com/region:cn-beijing/docs/delete-skill-version-api)；清理整个 Skill 时调用 [删除技能](https://ark.volcengine.com/region:cn-beijing/docs/delete-skill-api)。

Skill 与版本是独立资源，删除版本不会删除 Skill 本身。删除最新版本前，如果该 Skill 还有其他版本，必须先删除其他版本，否则接口返回 HTTP 400 `InvalidAction`。删除 Skill 前，必须先删除该 Skill 的全部版本，否则接口返回 HTTP 400 `InvalidAction`；同时需要从引用该 Skill 的 Agent 中移除对应配置，否则相关 Agent 后续创建的 Session 可能运行失败。

## 使用建议

- 对稳定、通用的能力，优先选择社区精选或 Ark 预置中的 Skills。

- 对团队私有流程、内部规范或自定义操作手册，使用自定义 Skills。

- 不要把一次性任务描述写进 Skill；Skill 负责定义能力，具体任务应通过 Session 事件传入。

- 上传前建议在本地先确认 `SKILL.md`、脚本和依赖文件路径关系，避免上传后引用失败。

<a id="doc-2553718"></a>

---

## MCP

> 来源：[https://docs.volcengine.com/docs/82379/2553718?lang=zh](https://docs.volcengine.com/docs/82379/2553718?lang=zh)

MCP（Model Context Protocol）用于把第三方系统的工具与数据源接入 Agent。通过 MCP，Agent 可以访问外部服务暴露出来的标准化工具，例如代码托管、项目协作、知识库或内部业务系统。

在方舟 Managed Agents 中，MCP 配置分成两层：

- **Agent 定义层**：声明要连接哪些 MCP Server。

- **Session 运行层**：通过 Vaults 注入对应凭据，完成鉴权。

这种拆分让 Agent 定义保持可复用，同时避免把终端用户密钥固定地写在 Agent 资源里。

## 在 Agent 上声明 MCP Server

创建 Agent 时，通过 `mcp_servers` 数组声明 MCP Server。每个 Server 需要三个字段：

| 字段   | 说明                                                                                                                                                                                                                                                                    |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `type` | MCP Server 的声明方式。当前统一使用 URL 方式声明，值为 `url`。                                                                                                                                                                                                          |
| `name` | MCP Server 名称，最长 255 个字符。省略名称或名称不符合命名规则时，服务端会根据 `url` 生成名称；多个名称冲突时，服务端会为后续名称添加数字后缀，调用方无需保证名称唯一。为保证后续引用稳定，建议主动填写归一化后仍唯一的 `[a-z0-9_-]{1,64}` 小写名称，不依赖服务端生成。 |
| `url`  | MCP Server 的访问地址。同一 Agent 中不能配置重复的地址。                                                                                                                                                                                                                |

> **说明**

> MCP Server 地址必须是完整的 `https://` URL（例如 `https://mcp.example.com/mcp`），长度不超过 512 字节；不能包含空格、换行等空白或不可见字符；不能包含用户名或密码，也不能包含 `#` 及其后的片段；不能填写 localhost、127.0.0.1、内网地址或 `0.0.0.0` 等本机或保留地址。

每个 `mcp_toolset` 都必须通过 `mcp_server_name` 引用一个已声明的 MCP Server。你也可以只声明 MCP Server，暂不添加对应的 `mcp_toolset`；此时该 Server 的工具不会启用。

下面的示例把一个 GitHub MCP Server 挂到 Agent：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/agents \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "GitHub 助理",
    "model": {
      "id": "doubao-seed-2-1-pro-260628"
    },
    "mcp_servers": [
      {
        "type": "url",
        "name": "github",
        "url": "https://mcp.example.com/github"
      }
    ],
    "tools": [
      {
        "type": "agent_toolset_20260916"
      },
      {
        "type": "mcp_toolset",
        "mcp_server_name": "github"
      }
    ]
  }'
```

## 控制哪些 MCP 工具可用

`mcp_toolset` 的配置方式与内置工具集一致，也支持 `default_config` 和 `configs`。两类工具在显式提供 `default_config` 但省略 `permission_policy` 时采用不同的运行时默认值：内置工具使用 `always_allow`，MCP 工具使用 `always_ask`。为避免执行行为随工具类型变化，示例应同时显式配置 `enabled` 和 `permission_policy`。

如果某个 MCP Server 暴露的工具很多，建议先整体关闭，再按白名单开启：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/agents \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "精简 GitHub 助理",
    "model": {
      "id": "doubao-seed-2-1-pro-260628"
    },
    "mcp_servers": [
      {
        "type": "url",
        "name": "github",
        "url": "https://mcp.example.com/github"
      }
    ],
    "tools": [
      {
        "type": "mcp_toolset",
        "mcp_server_name": "github",
        "default_config": {
          "enabled": false,
          "permission_policy": {
            "type": "always_ask"
          }
        },
        "configs": [
          {
            "name": "list_issues",
            "enabled": true
          },
          {
            "name": "get_issue",
            "enabled": true
          },
          {
            "name": "add_issue_comment",
            "enabled": true
          }
        ]
      }
    ]
  }'
```

如果只需关闭少量 MCP 工具，将 `default_config.enabled` 设为 `true`，显式配置 `default_config.permission_policy`，再在 `configs` 中把对应工具设为 `enabled: false`。完整默认矩阵请参见 [工具权限策略](https://ark.volcengine.com/region:cn-beijing/docs/tool-permission-policy)。

## 在 Session 中注入 MCP 凭据

MCP Server 的认证不在 Agent 定义阶段传入，而是在创建 Session 时通过 `vault_ids` 引用 Vaults 中的凭据。这样你可以让同一个 Agent 在不同 Session 中代表不同终端用户访问外部系统。

最简示例如下：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "agent-...",
    "environment_id": "env-...",
    "vault_ids": ["vlt-..."]
  }'
```

Vaults 的创建方法、`mcp_oauth` / `static_bearer` 等凭据类型，以及多 Vaults 匹配规则，详情请参见 [使用 Vaults 认证](https://ark.volcengine.com/region:cn-beijing/docs/use-vaults-authentication)。

## 约束与建议

- 同一个 Agent 中，`mcp_servers.url` 不能重复；`mcp_servers.name` 冲突时，服务端会自动追加数字后缀。

- 每个 `mcp_toolset` 必须引用一个已声明的 MCP Server；只声明 MCP Server 不会启用其工具。

- 不要把终端用户 token 直接写进 Agent 定义；应通过 Vaults 在 Session 级注入。

- **高风险工具**：对高风险 MCP 工具，建议配合 [工具权限策略](https://ark.volcengine.com/region:cn-beijing/docs/tool-permission-policy) 使用 `always_ask`。

- **过长结果**：云环境中的 MCP 工具返回过长纯文本时，处理方式与内置工具一致，前提是 Session 具备沙箱读写能力；不具备时事件保留完整结果。客户端展示事件中的 `content`；任务依赖省略内容时，由 Agent 按摘要继续读取。完整边界请参见 [读取过长的工具结果](https://ark.volcengine.com/region:cn-beijing/docs/tools#large-tool-results)。

<a id="doc-2553719"></a>

---

## Tools

> 来源：[https://docs.volcengine.com/docs/82379/2553719?lang=zh](https://docs.volcengine.com/docs/82379/2553719?lang=zh)

模型可以理解任务并生成内容，但无法仅靠推理直接操作文件、执行命令或访问业务系统。为 Agent 配置 Tools 后，Agent 可以调用相应的执行能力，并根据工具结果继续处理任务，完成从理解需求到执行操作的闭环。

## 选择工具

根据任务需要访问的资源和工具执行方，选择对应的工具类型。

- 任务需要操作文件、执行命令或获取网页信息时，使用基础工具集。自托管环境只改变其中部分工具的执行位置。

- 任务需要生成图片、视频或组合视觉素材时，使用多模态工具。

- 任务需要访问已经接入 MCP Server 的外部系统时，使用 MCP 工具。

- 任务只需调用少量自有业务操作，且由业务应用执行时，使用自定义工具。

### 使用基础工具集

不同智能体类型使用的基础工具集不同：

- 通用 Agent 与 Seedance Managed Agent 使用 `agent_toolset_20260916`，提供 `bash`、`read`、`write`、`edit`、`glob`、`grep`、`web_fetch`、`web_search`。

- Codex Agent 与 DeepSeek Harness Agent 需要平台搜索工具时使用 `agent_toolset_20261001`，只提供 `web_search`、`web_fetch`；Codex 与 DeepSeek Harness 的内置工具由运行时提供，不在 `tools` 中配置。`agent_toolset_20260916` 不适用于这两种智能体类型。

当任务需要处理文件、运行命令或获取网页信息时，通用 Agent 与 Seedance Managed Agent 使用当前基础工具集 `agent_toolset_20260916`。典型场景包括整理输入文件、生成并运行代码，以及检索和汇总公开信息。

把 `agent_toolset_20260916` 加到 Agent 后，以下工具默认全部启用。

| 工具       | 配置名       | 说明                     |
| ---------- | ------------ | ------------------------ |
| Bash       | `bash`       | 在沙箱中执行 Bash 命令。 |
| Read       | `read`       | 读取沙箱内文件。         |
| Write      | `write`      | 写入或覆盖沙箱内文件。   |
| Edit       | `edit`       | 对文件执行字符串替换。   |
| Glob       | `glob`       | 按名称查找文件。         |
| Grep       | `grep`       | 按正则搜索文本内容。     |
| Web Fetch  | `web_fetch`  | 抓取指定 URL 内容。      |
| Web Search | `web_search` | 发起联网搜索。           |

不同版本的基础工具集包含相同的工具。历史取值仅用于兼容已有 Agent 配置，通用 Agent 与 Seedance Managed Agent 使用 `agent_toolset_20260916`。

> **说明**

> Web Search 按实际调用次数计费。

### 使用多模态工具

Seedance Managed Agent 使用 `agent_toolset_multimodal_20260825` 提供图片生成、视频生成、视觉搜索、通用搜索、视频合成和任务进度管理能力。创建 Seedance Managed Agent 时，还必须同时配置 `agent_toolset_20260916`。

自托管 Session 也可以使用多模态工具集。Environment 类型不会改变多模态工具的执行位置；方舟侧负责执行多模态工具，并将结果写入 Session 事件流。

| 配置名           | 事件中的工具名  | 是否必须启用 | 说明                                                                                                                   |
| ---------------- | --------------- | ------------ | ---------------------------------------------------------------------------------------------------------------------- |
| `image_generate` | `GenImage`      | 是           | 生成图片。通过 `configs[].models` 绑定已开通的图片生成模型。                                                           |
| `video_generate` | `GenVideo`      | 否           | 生成视频。启用时，通过 `configs[].models` 绑定已开通的视频生成模型。                                                   |
| `visual_search`  | `VisualSearch`  | 是           | 检索与创作任务相关的视觉素材。                                                                                         |
| `general_search` | `GeneralSearch` | 是           | 检索创作任务需要的通用信息。                                                                                           |
| `compose_video`  | `ComposeVideo`  | 是           | 将视频、图片和音频素材合成为视频。                                                                                     |
| `todo_write`     | `TodoWrite`     | 是           | 为复杂、长耗时任务维护待办和进度。将 `default_config.enabled` 设置为 `false` 时，需要在 `configs[]` 中显式启用该工具。 |

事件流还可能出现 `ViewMedia` 和 `record_search_quality`。这两个工具由平台自动提供，不能通过 `configs[]` 配置。工具调用的顺序和次数由任务内容决定。

多模态工具产生的模型调用费用和工具调用费用，详情请参见 [Managed Agents 计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#managed-agents)。

在请求的 `configs[].models[]` 中，每项只需填写模型 ID 或推理接入点 ID（`id`）和是否为默认模型（`default`）。每个生成工具最多配置 10 项，ID 不能重复；配置多项时，必须且只能将一项的 `default` 设置为 `true`。省略已启用生成工具的 `models` 时，服务端绑定平台默认模型，并在响应中返回实际绑定结果。响应中的模型名称（`name`）和版本（`version`）由服务端返回，不需要在请求中填写。

> **说明**

> 启用 `general_search` 时，必须在基础工具集中关闭 `web_search`。两个搜索工具同时启用时，服务端返回 400 `InvalidParameter`。

> **说明**

> 自托管环境的数据边界：自托管环境不会把图片生成、视频生成、视觉搜索和视频合成迁移到企业 Worker。多模态工具的调用参数和媒体输入会发送到方舟，执行结果也会进入 Session 事件流。业务数据不能进入该链路时，关闭多模态工具集。

Seedance Managed Agent 的完整工具配置和执行流程，详情请参见 [使用 Seedance Managed Agent 生成图片和视频](https://ark.volcengine.com/region:cn-beijing/docs/visual-creation-agent)。

### 接入 MCP 工具

当任务需要访问已经通过 MCP Server 接入的外部系统，或需要复用一组标准化外部工具时，使用 MCP 工具集 `mcp_toolset`。典型场景包括查询项目数据、读取业务信息和触发外部工作流。

MCP 工具集通过 `type: "mcp_toolset"` 将一个 MCP Server 暴露的工具提供给 Agent。`mcp_server_name` 必须与 `mcp_servers[].name` 一致；只声明 MCP Server 而不添加对应的 `mcp_toolset` 时，Agent 无法调用该 Server 的工具。

云环境和自托管环境中的 MCP 工具均由方舟侧执行，不会转交企业 Worker。

可以通过 `default_config` 设置该 Server 下工具的默认状态，再通过 `configs` 按工具名称覆盖。完整配置和鉴权方式请参见 [MCP](https://ark.volcengine.com/region:cn-beijing/docs/mcp)。

显式提供 `default_config` 但省略 `permission_policy` 时，MCP 工具运行时使用 `always_ask`，基础工具使用 `always_allow`。为避免 MCP 调用意外暂停，建议显式配置权限策略。

### 接入自定义工具

当任务只需要调用少量自有业务操作，且无需为这些操作单独部署 MCP Server 时，使用自定义工具 `custom`。典型场景包括查询订单、提交工单和触发审批。业务应用负责执行实际操作，再把结果回传给 Agent。

自定义工具通过 `type: "custom"` 声明。每个工具需要配置名称、用途描述和输入参数 Schema。以下示例使用 `curl` 创建 Agent，并使用 `jq` 保存返回的 Agent ID。示例同时显式关闭基础工具集，避免主 Agent 回退启用全部基础工具：

**Curl**

```Bash
AGENT_RESPONSE=$(curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/agents" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "CustomToolDemo",
    "model": {
      "id": "doubao-seed-2-2-turbo-261215"
    },
    "system": "你是一个可以调用业务工具的助手。需要外部业务能力时，调用已声明的自定义工具。不要编造工具结果。",
    "tools": [
      {
        "type": "agent_toolset_20260916",
        "default_config": {
          "enabled": false,
          "permission_policy": {
            "type": "always_allow"
          }
        }
      },
      {
        "type": "custom",
        "name": "query_order",
        "description": "根据订单 ID 查询订单状态。仅当用户要求查询订单信息时使用。",
        "input_schema": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string",
              "description": "订单 ID。"
            }
          },
          "required": ["order_id"],
          "additionalProperties": false
        }
      }
    ]
  }') || exit 1

jq . <<<"$AGENT_RESPONSE" || exit 1
AGENT_ID=$(jq -er '.id' <<<"$AGENT_RESPONSE") || exit 1
export AGENT_ID
printf 'Agent ID: %s\n' "$AGENT_ID"
```

配置后，Agent 需要查询订单时会发送 `agent.custom_tool_use`。业务应用读取工具名称和输入参数，执行查询，再通过 `user.custom_tool_result` 回传结果。完整接入流程和多媒体场景示例请参见 [Custom Tool 使用教程](https://ark.volcengine.com/region:cn-beijing/docs/managed-agent-custom-tool-tutorial)。

## 配置基础工具集

创建 Agent 前，先确定任务必须使用哪些工具、哪些工具可以修改数据，以及哪些调用需要业务应用确认。显式配置 `default_config.enabled` 和 `permission_policy`，再通过 `configs` 覆盖单个工具，可以避免不同工具类型的默认行为造成权限范围偏差。

以下配置以通用 Agent 与 Seedance Managed Agent 的 `agent_toolset_20260916` 为例；Codex Agent 与 DeepSeek Harness Agent 的内置工具不在此配置，需要平台搜索工具时使用 `agent_toolset_20261001`。

> **说明**

> 不要通过省略 `tools`、传入空数组 `[]`，或只配置 MCP、自定义工具等其他工具来关闭主 Agent 的基础工具。通用 Agent 与 Seedance Managed Agent 在未找到基础工具集配置时会回退为启用全部基础工具，并使用 `always_allow`；如需限制工具范围，请显式配置 `agent_toolset_20260916`，将 `default_config.enabled` 设为 `false`，再逐项启用必要工具。Codex Agent 与 DeepSeek Harness Agent 的内置工具由运行时提供，不适用该回退规则；需要平台搜索工具时，请显式配置 `agent_toolset_20261001`。详细行为请参见 [核对默认工具范围](https://www.volcengine.com/docs/82379/2553719#tool-defaults-and-boundaries) 。

### 启用全部基础工具

如果 Agent 需要使用全部基础执行能力，挂载 `agent_toolset_20260916`，并显式启用工具集和权限策略：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/agents \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "代码助理",
    "model": {
      "id": "doubao-seed-2-1-pro-260628"
    },
    "tools": [
      {
        "type": "agent_toolset_20260916",
        "default_config": {
          "enabled": true,
          "permission_policy": {
            "type": "always_allow"
          }
        }
      }
    ]
  }'
```

### 关闭部分工具

如果 Agent 不应访问网页，可以保持工具集启用，再通过 `configs` 关闭 `web_fetch` 和 `web_search`：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/agents \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "离线文档助理",
    "model": {
      "id": "doubao-seed-2-1-pro-260628"
    },
    "tools": [
      {
        "type": "agent_toolset_20260916",
        "default_config": {
          "enabled": true,
          "permission_policy": {
            "type": "always_allow"
          }
        },
        "configs": [
          {
            "name": "web_fetch",
            "enabled": false
          },
          {
            "name": "web_search",
            "enabled": false
          }
        ]
      }
    ]
  }'
```

### 只启用必要工具

如果 Agent 只需要读取和检索沙箱文件，先将工具集整体关闭，再显式启用 `read`、`glob` 和 `grep`：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/agents \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "只读审查 Agent",
    "model": {
      "id": "doubao-seed-2-1-pro-260628"
    },
    "tools": [
      {
        "type": "agent_toolset_20260916",
        "default_config": {
          "enabled": false,
          "permission_policy": {
            "type": "always_ask"
          }
        },
        "configs": [
          {
            "name": "read",
            "enabled": true,
            "permission_policy": {
              "type": "always_allow"
            }
          },
          {
            "name": "glob",
            "enabled": true,
            "permission_policy": {
              "type": "always_allow"
            }
          },
          {
            "name": "grep",
            "enabled": true,
            "permission_policy": {
              "type": "always_allow"
            }
          }
        ]
      }
    ]
  }'
```

这种配置适合代码审查和资料检索等只读任务。

### 设置权限策略

`always_allow` 表示工具调用无需业务应用确认，`always_ask` 表示执行前暂停 Session，等待业务应用确认。权限策略不改变工具执行方。建议在请求中显式配置工具集的默认策略，并通过 `configs[].permission_policy` 覆盖风险更高的单个工具。

权限策略的完整配置方式请参见 [工具权限策略](https://ark.volcengine.com/region:cn-beijing/docs/tool-permission-policy)。

## 验证和处理工具调用

创建或更新 Agent 后，按以下顺序验证配置是否生效：

1. **查询 Agent 配置**：调用 [查询智能体详情](https://ark.volcengine.com/region:cn-beijing/docs/get-agent-api)，检查响应中的 `tools` 是否符合预期；使用 MCP 工具时，同时检查 `mcp_servers`。

2. **刷新 Session 配置**：创建新 Session，或调用 [升级会话](https://ark.volcengine.com/region:cn-beijing/docs/upgrade-session-api) 升级现有 Session。已创建的 Session 不会自动使用 Agent 的新版本。

3. **触发工具调用**：发送一条能够触发目标工具的测试任务。

4. **检查事件闭环**：检查 Session 事件，确认工具调用、执行结果和最终回复已经形成闭环。

以下以查询订单状态并整理结果为例说明主要事件流。具体事件取决于工具的执行方和权限策略。

### 处理云环境工具调用

云环境中，方舟侧负责执行基础工具和 MCP 工具。下图展示 Agent 发起调用、按需等待业务应用确认并返回结果的过程。`always_allow` 会直接执行工具；`always_ask` 会先暂停 Session，由业务应用允许或拒绝。

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/managed-tool-event-sequence.svg)

#### 自动执行

使用 `always_allow` 时，方舟侧直接执行工具并返回结果：

- **基础工具**：调用事件为 `agent.tool_use`，结果事件为 `agent.tool_result`。

- **MCP 工具**：调用事件为 `agent.mcp_tool_use`，结果事件为 `agent.mcp_tool_result`。

同一轮可能调用多个工具。使用 `tool_use_id` 或 `mcp_tool_use_id` 将每个结果与对应调用配对，不要只依赖事件到达顺序。

#### 读取过长的工具结果

云环境中，Session 具备沙箱读写能力时，内置工具或 MCP 工具返回的可恢复纯文本若过长，方舟会把完整结果保存在当前 Session 的沙箱文件中，并在 `agent.tool_result` 或 `agent.mcp_tool_result` 的文本块中返回摘要，避免完整结果反复占用模型上下文。

客户端将 `content` 作为普通工具结果展示或记录即可。摘要中的路径只供当前 Session 中的 Agent 使用；任务依赖省略内容时，Agent 会根据该路径使用 `read` 或 `grep` 继续读取。客户端无需处理该路径。

这项处理只适用于云环境中可恢复的纯文本结果。可恢复要求 Session 具备沙箱读写能力；自托管 Environment、非纯文本结果、Session 不具备沙箱读写能力、Agent 无法继续读取，或上游没有提供可恢复内容时，事件保留工具原本可见的结果。

#### 确认后执行

基础工具或 MCP 工具使用 `always_ask` 时，Session 会暂停并等待业务应用确认：

1. Session 返回 `agent.tool_use` 或 `agent.mcp_tool_use`。

2. Session 返回 `session.status_idle`，其中 `stop_reason.type=requires_action`，`stop_reason.event_ids` 列出需要处理的调用事件。

3. 业务应用发送 `user.tool_confirmation`，通过 `tool_use_id` 指定调用事件，并将 `result` 设置为 `allow` 或 `deny`。

4. 所有需要处理的确认事件处理完成后，Session 返回 `session.status_running`。允许调用的工具继续执行，拒绝结果交给 Agent 调整后续处理。

   > **说明**

   > 处理确认结果：拒绝调用时，可以通过 `deny_message` 把原因回传给 Agent。Agent 会根据拒绝原因选择其他工具、降级处理，或向最终用户说明无法继续执行。

   > 在 `requires_action` 阶段，先处理 `stop_reason.event_ids` 中的全部确认事件，不要用新的 `user.message` 替代确认。`always_allow`、`always_ask` 及覆盖规则请参见 [工具权限策略](https://ark.volcengine.com/region:cn-beijing/docs/tool-permission-policy)。

### 处理自托管工具调用

自托管环境按工具类型分配执行方：

| 工具类型                                                    | 执行方                     | 结果处理                                          |
| ----------------------------------------------------------- | -------------------------- | ------------------------------------------------- |
| 主 Agent 的 `bash`、`read`、`write`、`edit`、`glob`、`grep` | 企业 Worker 和企业 Sandbox | Worker 通过 `user.tool_result` 回传结果           |
| `web_fetch`、`web_search`                                   | 方舟侧                     | 方舟将结果写入 Session 事件流                     |
| 多模态工具                                                  | 方舟侧                     | 方舟将图片、视频或其他工具结果写入 Session 事件流 |
| MCP 工具                                                    | 方舟侧                     | 方舟通过 `agent.mcp_tool_result` 返回结果         |
| 自定义工具                                                  | 业务应用                   | 业务应用通过 `user.custom_tool_result` 回传结果   |

上述六个企业侧工具只支持主 Agent。子 Agent 不会通过企业 Worker 执行这些工具。

以下流程只适用于主 Agent 的六个企业侧工具：

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/self-hosted-tool-event-sequence.svg)

1. Session 返回 `agent.tool_use`，下发 Bash 或文件工具调用。

2. Session 返回 `session.status_idle`，其中 `stop_reason.type=requires_action`。

3. Worker 获取对应的 Work，并在企业 Sandbox 中执行工具。

4. Worker 通过 `user.tool_result` 回传结果。`tool_use_id` 必须填写对应的 `agent.tool_use.id`。工具执行失败时，将 `is_error` 设为 `true`，并在 `content` 中返回失败说明。

5. 所有待处理结果回传后，Session 返回 `session.status_running`，Agent 根据工具结果继续处理任务。

Worker 执行期间持续调用 Heartbeat 维持 Work 租约；完整的 Poll、Acknowledge、Heartbeat 和执行环境配置流程请参见 [配置并运行自托管环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-self-hosted-environment)。

### 处理自定义工具调用

自定义工具由业务应用执行，事件闭环如下：

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/custom-tool-event-sequence.svg)

1. Session 返回 `agent.custom_tool_use`，其中包含工具名称、输入参数和调用事件 ID。

2. Session 返回 `session.status_idle`，其中 `stop_reason.type=requires_action`，`stop_reason.event_ids` 列出待处理的调用事件。

3. 业务应用根据工具名称和输入参数执行对应操作。

4. 业务应用发送 `user.custom_tool_result`，并将调用事件 ID 原样填入 `custom_tool_use_id`。如果同一轮存在多个待处理调用，需要分别回传结果。

5. 所有待处理结果回传后，Session 返回 `session.status_running`，Agent 根据工具结果继续处理任务。

完整接入示例请参见 [Custom Tool 使用教程](https://ark.volcengine.com/region:cn-beijing/docs/managed-agent-custom-tool-tutorial)。所有工具事件的字段结构请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

## 更新工具配置

更新 Agent 可以使用的工具时，`tools` 使用整体替换语义。为避免误取消其他可用工具，按照以下步骤读取、合并并写回完整 `tools` 数组：

1. **读取当前配置**：调用 [查询智能体详情](https://ark.volcengine.com/region:cn-beijing/docs/get-agent-api)，获取最新 `version` 和完整 `tools` 数组。

2. **合并工具数组**：在本地副本中保留不需要修改的工具，只调整目标工具。

3. **提交更新**：调用 [更新智能体](https://ark.volcengine.com/region:cn-beijing/docs/update-agent-api)，同时提交当前 `version` 和合并后的完整 `tools` 数组。

4. **核对结果**：再次查询 Agent，确认版本号和工具配置已经更新。

5. **验证调用**：创建新 Session，或升级现有 Session 后验证工具调用。

更新请求中 `tools` 的取值语义如下：

| 取值          | 配置结果                                                                                                                                                                                                         | 使用建议                               |
| ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| 省略或 `null` | 保留当前 `tools` 配置。                                                                                                                                                                                          | 只修改其他 Agent 字段时使用。          |
| 空数组 `[]`   | 只清空已保存的 `tools` 配置，不会关闭主 Agent 的基础工具。通用 Agent 与 Seedance Managed Agent 运行时仍会回退为启用全部基础工具，并使用 `always_allow`；Codex Agent 与 DeepSeek Harness Agent 不适用该回退规则。 | 如需限制基础工具，改用显式工具集配置。 |
| 非空数组      | 使用请求中的数组整体替换当前配置。                                                                                                                                                                               | 先读取并合并所有需要保留的工具。       |

## 排查工具问题

先根据 Session 事件流定位中断点，再执行对应检查：

- **未出现目标工具的调用事件**：核对 Agent 配置、Session 版本和任务触发条件。

- **出现 ** **`stop_reason.type=requires_action`**：根据阻塞事件类型回传确认或工具结果。

- **工具结果包含错误**：根据调用 ID 定位输入、权限或执行环境。

- **出现 ** **`session.error`**：根据错误类型和重试状态决定等待、修正后重试或创建新 Session。

- **工具可以执行但权限范围过大**：核对文件、网络和凭据隔离边界。

### 核对配置、版本和触发条件

如果事件流中没有出现 `agent.tool_use`、`agent.mcp_tool_use` 或 `agent.custom_tool_use`，按以下顺序检查：

1. 查询 Agent，确认目标工具或工具集已经保存。MCP 工具还需要检查 `mcp_servers`。

2. 确认当前 Session 使用的 Agent 版本；Agent 更新不会自动影响已创建的 Session。

3. 按工具类型核对配置与触发条件。

4. 使用相同的明确测试任务比较新旧 Session，避免把任务差异误判为版本问题。

| 工具类型                                        | 配置检查                                                                                                                                                                                                             | 任务触发条件                                                                                                     |
| ----------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| 基础工具（通用 Agent、Seedance Managed Agent）  | `tools` 中包含 `type: "agent_toolset_20260916"`；根据 `default_config.enabled` 和 `configs` 的覆盖结果确认目标工具已启用。                                                                                           | 测试任务明确要求读取实际文件、执行命令或访问网页，并提供文件路径、命令目标或检索主题。纯文本问答不要求调用工具。 |
| 平台工具（Codex Agent、DeepSeek Harness Agent） | `tools` 中包含 `type: "agent_toolset_20261001"`；根据 `default_config.enabled` 和 `configs` 的覆盖结果确认 `web_search`、`web_fetch` 已启用。Codex 与 DeepSeek Harness 的内置工具由运行时提供，不在 `tools` 中配置。 | 测试任务明确要求访问网页或检索公开信息。                                                                         |
| MCP 工具                                        | `mcp_servers[].name` 与 `tools[].mcp_server_name` 一致；根据 `default_config` 和 `configs` 确认目标 MCP 工具已启用。                                                                                                 | 测试任务明确要求访问对应外部系统，并提供项目、记录或其他业务标识。                                               |
| 自定义工具                                      | `tools` 中包含 `type: "custom"`，并保存了正确的 `name`、`description` 和 `input_schema`。`description` 需要说明适用条件。                                                                                            | 测试任务明确要求执行该业务操作，并提供 `input_schema` 中的必需信息。                                             |

Agent 会根据任务内容和工具说明判断是否调用工具。单次未调用不能直接证明配置无效；应先使用明确要求目标能力的测试任务复现。

#### 核对默认工具范围

以下行为适用于通用 Agent 与 Seedance Managed Agent 的平台内置工具集；Codex Agent 与 DeepSeek Harness Agent 的内置工具由运行时提供，不适用上述回退规则。主 Agent 与子 Agent 在未配置基础工具集时采用不同的运行时行为：

| 配置                                                 | 主 Agent                                            | 子 Agent                                                   | 建议                                 |
| ---------------------------------------------------- | --------------------------------------------------- | ---------------------------------------------------------- | ------------------------------------ |
| 省略 `tools`、传 `[]`，或只配置其他工具类型          | 回退为启用全部基础工具，权限策略为 `always_allow`。 | 不提供基础工具；Session 启用的 Memory 工具不受此规则影响。 | 不依赖省略行为，显式配置基础工具集。 |
| 配置 `agent_toolset_20260916`，省略 `default_config` | 服务端保存 `enabled=true` 和 `always_allow`。       | 按相同配置提供基础工具。                                   | 在请求中显式写出启用状态和权限策略。 |
| 配置 `default_config.enabled=false`，再逐项启用      | 只提供 `configs` 中显式启用的工具。                 | 只提供 `configs` 中显式启用的工具。                        | 需要最小工具集时使用。               |

判断子 Agent 是否实际执行工具时，以子线程中的 `agent.tool_use` 和 `agent.tool_result` 为准。System Prompt 或最终回复中声称已执行工具，不代表运行环境实际提供或执行了该工具。

#### 核对默认权限策略

权限策略存在以下默认分支：

| 配置                                                | 基础工具                                    | MCP 工具                                    |
| --------------------------------------------------- | ------------------------------------------- | ------------------------------------------- |
| 整个 `default_config` 省略                          | 服务端保存 `always_allow`。                 | 服务端保存 `always_allow`。                 |
| 已提供 `default_config`，但省略 `permission_policy` | 运行时使用 `always_allow`。                 | 运行时使用 `always_ask`。                   |
| 显式配置 `permission_policy`                        | 使用配置的 `always_allow` 或 `always_ask`。 | 使用配置的 `always_allow` 或 `always_ask`。 |

### 处理 requires_action

Session 返回 `stop_reason.type=requires_action` 时，先读取 `stop_reason.event_ids`，再根据每个阻塞事件的类型执行对应操作：

| 阻塞事件                                 | 场景                                                                                            | 处理方式                                                                                                                                                                               |
| ---------------------------------------- | ----------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `agent.tool_use` 或 `agent.mcp_tool_use` | 云环境中的工具使用 `always_ask`。                                                               | 发送 `user.tool_confirmation`，将阻塞事件 ID 填入 `tool_use_id`，并设置 `allow` 或 `deny`。确认 MCP 调用时也使用 `tool_use_id`；`mcp_tool_use_id` 仅用于关联 `agent.mcp_tool_result`。 |
| `agent.tool_use`                         | 自托管环境中的主 Agent 调用 `bash`、`read`、`write`、`edit`、`glob` 或 `grep`，由 Worker 执行。 | Worker 完成执行后发送 `user.tool_result`，使用 `tool_use_id` 关联调用；失败时设置 `is_error: true` 并返回错误说明。                                                                    |
| `agent.custom_tool_use`                  | 业务应用执行自定义工具。                                                                        | 发送 `user.custom_tool_result`，使用 `custom_tool_use_id` 关联调用；失败时设置 `is_error: true` 并返回错误说明。                                                                       |

同一轮可能包含多个阻塞事件。处理 `stop_reason.event_ids` 中的全部事件后，Session 才会恢复运行。不要用新的 `user.message` 代替确认或工具结果。

### 排查工具结果错误

工具结果包含错误时，先关联对应的调用事件，再定位执行方：

- **`agent.tool_result`**：通过 `tool_use_id` 检查原始工具输入，再核对文件路径、Environment 权限、网络策略和执行日志。

- **`agent.mcp_tool_result`**：通过 `mcp_tool_use_id` 检查原始工具输入，再核对 MCP 工具启用状态、凭据和 Server 返回信息。

- `user.tool_result` 或 `user.custom_tool_result`：检查业务应用或 Worker 的执行日志，确认 `is_error`、`content` 和调用 ID 与实际结果一致。

工具结果尚未处理完成时，不要重复发送原始任务，否则同一工具可能重复执行。

### 处理 Session 错误

`session.error` 不一定由工具配置引起。先读取 `error.type`、`error.message` 和 `error.retry_status.type`，并结合错误前的最后一个事件定位问题。

| 重试状态    | 处理方式                                                                           |
| ----------- | ---------------------------------------------------------------------------------- |
| `retrying`  | 服务端正在自动重试。继续消费事件，不要重复发送任务。                               |
| `exhausted` | 当前轮次的重试次数已用尽。等待 Session 恢复为 `idle`，修正输入或配置后再发送任务。 |
| `terminal`  | Session 将进入 `terminated`，不能继续发送事件。修正配置后创建新 Session。          |

如果错误发生在 MCP 调用阶段，按错误类型继续检查：

- `mcp_authentication_failed_error`：检查 MCP Server 的鉴权配置、Session 引用的 Vaults 和凭据有效性。

- **`mcp_connection_failed_error`**：检查 MCP Server URL、网络连通性和服务状态。

修正 MCP 配置后，更新 Agent，并创建新 Session 或升级现有 Session。如果 `error.type` 不是 MCP 相关类型，且错误前没有工具调用事件，优先排查模型调用或 Session 运行问题，不要把所有 `session.error` 都归因于工具。事件字段和其他错误类型请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

### 核对文件和网络隔离

> **说明**

> 关闭 `write`、`edit`、`web_fetch` 或 `web_search` 不等于完成强隔离。`read`、`glob` 和 `grep` 仍可能访问敏感文件；如果 Agent 仍可使用 `bash`，或者 Environment 允许不受限联网，命令仍可能读取或修改文件并访问网络。需要强隔离时，同时收敛基础工具、Environment 文件和网络策略，以及外部凭据权限。

<a id="doc-2553720"></a>

---

## 工具权限策略

> 来源：[https://docs.volcengine.com/docs/82379/2553720?lang=zh](https://docs.volcengine.com/docs/82379/2553720?lang=zh)

工具权限策略用于控制 Agent 发起工具调用时，是自动执行，还是暂停等待业务应用确认。

当前权限策略只作用于服务端执行的工具：

- 内置工具集 `agent_toolset_20260916`

- 多模态工具集 `agent_toolset_multimodal_20260825`

- MCP 工具集 `mcp_toolset`

## 权限策略类型

| 策略           | 说明                                       |
| -------------- | ------------------------------------------ |
| `always_allow` | 工具调用自动执行，不需要人工确认。         |
| `always_ask`   | 工具调用前暂停，等待业务应用确认后再继续。 |

权限策略的默认值取决于是否提供整个 `default_config`：

| 配置                                              | 内置工具集                                    | MCP 工具集                                    |
| ------------------------------------------------- | --------------------------------------------- | --------------------------------------------- |
| 省略整个 `default_config`                         | 服务端保存 `enabled=true` 和 `always_allow`。 | 服务端保存 `enabled=true` 和 `always_allow`。 |
| 提供 `default_config`，但省略 `permission_policy` | 运行时使用 `always_allow`。                   | 运行时使用 `always_ask`。                     |
| 显式配置 `permission_policy`                      | 使用配置的策略。                              | 使用配置的策略。                              |

为了让 Agent 回显和运行时行为可直接核对，建议始终显式配置 `default_config.enabled` 和 `default_config.permission_policy`。

## 为整个工具集设置权限策略

你可以在 `default_config.permission_policy` 中为整个工具集配置统一策略。

下面的示例把内置工具集的默认策略改成 `always_ask`：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/agents \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "谨慎执行 Agent",
    "model": {
      "id": "doubao-seed-2-1-pro-260628"
    },
    "tools": [
      {
        "type": "agent_toolset_20260916",
        "default_config": {
          "enabled": true,
          "permission_policy": {
            "type": "always_ask"
          }
        }
      }
    ]
  }'
```

不要只传 `default_config.enabled` 而省略 `permission_policy`。内置工具和 MCP 工具对空策略采用不同的运行时默认值。

## 为单个工具覆盖权限策略

除了为整个工具集设置默认策略外，你还可以在 `configs` 中对单个工具做更细粒度的覆盖。

下面的示例保留内置工具集默认自动执行，但要求 `bash` 每次执行前都先确认：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/agents \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "命令审慎 Agent",
    "model": {
      "id": "doubao-seed-2-1-pro-260628"
    },
    "tools": [
      {
        "type": "agent_toolset_20260916",
        "default_config": {
          "enabled": true,
          "permission_policy": {
            "type": "always_allow"
          }
        },
        "configs": [
          {
            "name": "bash",
            "enabled": true,
            "permission_policy": {
              "type": "always_ask"
            }
          }
        ]
      }
    ]
  }'
```

这种覆盖关系适合把大部分低风险工具保持自动执行，只对高风险工具额外加一道确认。

## 为 MCP 工具集设置权限策略

下面的示例将可信 MCP Server 的工具集显式设置为 `always_allow`，便于直接核对自动执行范围：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/agents \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "GitHub 协作 Agent",
    "model": {
      "id": "doubao-seed-2-1-pro-260628"
    },
    "mcp_servers": [
      {
        "type": "url",
        "name": "github",
        "url": "https://mcp.example.com/github"
      }
    ],
    "tools": [
      {
        "type": "agent_toolset_20260916",
        "default_config": {
          "enabled": true,
          "permission_policy": {
            "type": "always_allow"
          }
        }
      },
      {
        "type": "mcp_toolset",
        "mcp_server_name": "github",
        "default_config": {
          "enabled": true,
          "permission_policy": {
            "type": "always_allow"
          }
        }
      }
    ]
  }'
```

> **说明**

> 只有在确认 MCP Server 及其暴露工具都可信时，才将策略显式设置为 `always_allow`。如果 MCP Server 后续新增工具，工具集级的自动放行策略也会作用于新增工具。

## 使用建议

- 对只读工具，可以优先考虑 `always_allow`。

- 对会修改文件、执行命令或访问外部系统的工具，建议优先考虑 `always_ask`。

- 对 MCP 工具，建议先按最小权限原则收敛 `configs`，再决定是否自动放行。

工具集配置以及 `user.tool_confirmation` 对应的运行时事件流，详见 [Tools](https://ark.volcengine.com/region:cn-beijing/docs/tools)。如果你要管理 MCP Server 及其工具，详情请参见 [MCP](https://ark.volcengine.com/region:cn-beijing/docs/mcp)。

<a id="doc-2553721"></a>

---

## 配置云环境

> 来源：[https://docs.volcengine.com/docs/82379/2553721?lang=zh](https://docs.volcengine.com/docs/82379/2553721?lang=zh)

Agent 在沙箱中执行任务。沙箱预装哪些语言运行时和软件、能否访问外网、产物存到哪里，都由环境配置决定。创建 Session 时指定环境配置，平台按它启动 Session 的内置沙箱；也可以直接创建独立沙箱实例，再绑定到 Session。

Managed Agents 的运行方式分云托管和自托管两种：本页只介绍云托管环境。在云托管环境内，环境配置按来源再分自定义环境和预置环境。如果你需要在企业基础设施中执行工具或访问内网资源，选择自托管环境，详情请参见 [自托管环境概述](https://ark.volcengine.com/region:cn-beijing/docs/self-hosted-environment-overview)。

## 核心概念

**环境配置（Environment）** 是 Agent 运行环境的可复用模板，定义镜像类别、依赖包、出网策略和产物存储。来源有两种：自定义环境（`env-` 开头，完全可编辑）和预置环境（`env_preset_` 开头，只读，由平台维护）。

**沙箱实例（Sandbox Instance）** 是按环境配置创建的实际运行资源，决定实际占用的 CPU、内存、磁盘和文件系统。形态有两种：Session 内置沙箱随 Session 自动创建和回收；独立沙箱实例（`sbi-`）由你管理生命周期，可在多个 Session 之间共享文件或从快照恢复。

**Session** 是 Agent 任务的运行载体，在多次交互中维护对话历史、保留沙箱状态，允许 Agent 跨轮次记住之前做过的事情。

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/environment-concepts-v4.svg)

### 环境配置与 Session 的关系

- 多个 Session 可以引用同一个环境配置，但每个 Session 都会启动独立的内置沙箱，文件系统状态彼此隔离。

- 自定义环境更新后原地生效，不做版本化管理；更新后的配置只对后续新建或升级的 Session 生效。频繁更新时建议在业务侧记录变更，以便追溯某个 Session 使用的是哪一版配置。预置环境有版本号，创建沙箱实例时可固定版本。

- 更新或归档自定义环境后，已有 Session 继续使用创建时保存的配置；归档后不能再用它创建新 Session。

- 需要让已有 Session 使用更新后的 Environment 配置时，调用 [升级会话](https://ark.volcengine.com/region:cn-beijing/docs/upgrade-session-api) 更新环境配置。

- 删除自定义环境前，必须先删除所有关联 Session（包括已终止和已归档的 Session）。

## 环境配置的两种来源

环境配置有两种来源：自定义环境和预置环境。

| 来源       | 标识               | 配置自由度                                                 |
| ---------- | ------------------ | ---------------------------------------------------------- |
| 自定义环境 | `env-` 开头        | 完全可编辑：镜像类别、沙箱规格、依赖包、出网策略、产物存储 |
| 预置环境   | `env_preset_` 开头 | 只读：镜像、依赖和网络等环境配置不可编辑                   |

使用场景：

- 任务正好落在平台预置的场景里：运行和调试代码、网页访问与自动化、音视频和图像处理、数据分析和可视化、飞书文档生成。选对应的预置环境即可，见 [使用预置环境](https://www.volcengine.com/docs/82379/2553721#use-preset-environment)。

- 预置场景不满足需求，比如要固定依赖版本、自定义出网白名单或操作桌面软件：创建自定义环境，按需配置镜像、依赖、网络和存储。

## 使用预置环境

不需要自定义配置时，直接用预置环境的 ID 作为 `environment_id`，平台按该预置环境启动沙箱，无需先创建环境配置。预置环境 ID 可在控制台**环境**页面的**环境配置 \> 预置环境**页签查看。

预置环境的只读指环境配置本身不可编辑；创建实例或 Session 时的覆写方式见 [使用环境配置](https://www.volcengine.com/docs/82379/2553721#use-environment)。

| 预置环境 ID                | 用途             | 说明                                                                 |
| -------------------------- | ---------------- | -------------------------------------------------------------------- |
| `env_preset_code-runner`   | 代码执行         | 预装 Python、Node.js、Go 等运行时，适合命令执行、脚本运行和代码调试  |
| `env_preset_browser-ops`   | 浏览器操作       | 预装 Chromium 及浏览器自动化依赖，适合网页访问、页面解析和自动化任务 |
| `env_preset_media-studio`  | 多媒体处理       | 预装 FFmpeg、图像处理库等，适合音视频转换、图像处理                  |
| `env_preset_data-analysis` | 数据分析         | 预装 pandas、numpy、matplotlib 等数据科学库，适合数据处理和可视化    |
| `env_preset_feishu-office` | 通用办公（飞书） | 预装飞书文档处理相关依赖，适合文档生成和办公自动化                   |

每个预置环境包含一套完整的运行配置：镜像类别（`config.template_id` 为 `base` 或 `browser`）、规格、预装包和网络等。

> **说明**

> 用 `template_id` 指定预置环境模板时，可同时传入 `template_version` 固定版本；用 `environment_id` 传入预置环境 ID 时使用当前最新已发布配置，不能传 `template_version`。

## 创建自定义环境

可以通过控制台或 [创建 Environment API](https://ark.volcengine.com/region:cn-beijing/docs/create-environment-api) 创建自定义环境。创建时按需配置以下内容：

- **运行方式**：选择云托管环境。

- **镜像类别**：选择 `base`（基础命令行）或 `browser`（浏览器自动化）。

- **沙箱规格**：选择云沙箱的 CPU 和内存规格。未选择时默认使用 `1x`。

- **预装包**：配置预构建阶段安装的系统包和语言依赖。

- **构建脚本**：配置依赖安装后执行的脚本，用于提前下载依赖、编译项目或生成缓存。

- **环境变量**：配置注入沙箱进程的非敏感键值对。

- **产物存储**：可选。需要长期保留 Agent 产物时，选择自己的 TOS 目录；不选择时使用方舟公共 TOS。

> **说明**

> 创建 Environment 时使用清晰且唯一的名称，便于区分开发、测试和生产等不同用途。

### 使用 API 创建环境

直接指定配置创建 Environment：

```bash
environment=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/environments" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<'EOF'
{
  "name": "<ENVIRONMENT_NAME>",
  "config": {
    "type": "cloud",
    "networking": {
      "type": "unrestricted"
    },
    "template_id": "browser",
    "spec": "4x",
    "packages": {
      "pip": ["pandas"],
      "apt": ["curl"]
    },
    "build_script": "python -c \"import pandas; print('prebuild ready')\"",
    "env": {
      "MY_KEY_0": "value_0",
      "MY_KEY_1": "value_1"
    }
  }
}
EOF
)

ENVIRONMENT_ID=$(jq -er '.id' <<<"$environment")

echo "Environment ID: $ENVIRONMENT_ID"
```

创建 Environment 的主要配置项如下：

- **`name`**：Environment 名称，在当前项目内需要唯一。

- **`description`**：Environment 的说明信息。

- **`config.type`**：运行环境类型，云托管环境取值为 `cloud`。

- **`config.networking.type`**：沙箱的出站网络访问策略。`unrestricted` 不限制访问目标，但仍受平台通用安全拦截策略约束；`limited` 只允许访问显式配置的域名和平台运行必需的网络规则。

- **`config.template_id`**：云环境的镜像类别。`base` 为默认镜像，适合常规命令行和代码执行任务；`browser` 预置浏览器运行依赖，适合需要访问网页或执行浏览器自动化的任务。镜像能力差异，详情请参见 [环境模板](https://ark.volcengine.com/region:cn-beijing/docs/cloud-sandbox-reference#environment-templates)。

- **`config.spec`**：云沙箱规格。未配置时默认使用 `1x`。`1x`、`2x`、`4x`、`8x` 分别对应 2、4、8、16 vCPU，每个 vCPU 搭配 2 GiB 内存。可选规格与资源映射，详情请参见 [沙箱规格](https://ark.volcengine.com/region:cn-beijing/docs/cloud-sandbox-reference#sandbox-specs)。

- **`config.packages`**：在预构建阶段安装系统包和语言依赖。配置后，使用该 Environment 的 Session 可以直接使用这些依赖，无需重复安装。依赖版本可以显式锁定，未指定版本时安装最新版本。

  | 字段    | 包管理器           | 示例                                        |
  | ------- | ------------------ | ------------------------------------------- |
  | `apt`   | 系统包（apt\-get） | `"ffmpeg"`                                  |
  | `cargo` | Rust（cargo）      | `"ripgrep@14.0.0"`                          |
  | `gem`   | Ruby（gem）        | `"rails:7.1.0"`                             |
  | `go`    | Go modules         | `"golang.org/x/tools/cmd/goimports@latest"` |
  | `npm`   | Node.js（npm）     | `"express@4.18.0"`                          |
  | `pip`   | Python（pip）      | `"pandas==2.2.0"`                           |

- **`config.env`**：注入沙箱进程的环境变量。需要让 Agent 读取非敏感业务参数时配置，例如时区或服务地址。

- **`config.build_script`**：推荐优先使用。在 `config.packages` 安装完成后执行，用于提前下载依赖、编译项目或生成后续 Session 可复用的文件；脚本会参与沙箱快照预热。

- **`config.tos`**：Agent 最终产物的 TOS 存储位置。需要长期保留 Agent 生成的报告、文件或代码时配置；不配置时产物使用方舟公共 TOS。

> **说明**

> `config.networking`、`config.template_id`、`config.spec`、`config.packages`、`config.build_script`、`config.env` 和 `config.tos` 仅适用于 `cloud` 类型的 Environment。创建或更新自托管环境时，只传 `config.type: self_hosted`。

> **说明**

> 服务端会校验完整 `config` 的大小。创建或更新后的配置超过当前上限时，接口返回 HTTP 400 `InvalidParameter`，错误信息中会给出允许的最大字节数。更新接口按合并后的完整配置校验。

### 为 Session 准备依赖和构建内容

创建 Environment 时，可以提前准备多个 Session 都会使用的依赖和构建产物。

根据内容是否需要在多个 Session 中重复使用，选择 `config.packages` 或 `config.build_script`。

| 你的需求                                                                  | 建议配置              | 使用效果                                                                       |
| ------------------------------------------------------------------------- | --------------------- | ------------------------------------------------------------------------------ |
| 让每个 Session 都能直接使用同一批系统包、语言依赖或固定版本工具。         | `config.packages`     | 使用该 Environment 创建的 Session 可以直接使用这些依赖，无需再次运行安装命令。 |
| 编译项目、下载基础模型文件或生成缓存，并让后续 Session 继续使用这些内容。 | `config.build_script` | 脚本在依赖安装完成后执行，生成的文件、缓存和构建产物可以被后续 Session 使用。  |

> **说明**

> 依赖安装、编译、下载和缓存生成优先使用 `config.packages` 和 `config.build_script`，避免每次启动 Session 重复安装或构建。

### 配置出网策略

云环境支持两种出网策略。选择策略时，先判断 Agent 的工具执行是否需要访问任意公网目标，还是只需要访问少量固定域名。

| 策略           | 适用场景                                                                         | 关键配置                                                                                |
| -------------- | -------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| `unrestricted` | 沙箱需要访问多个不固定的公网目标，例如通用网页抓取、临时下载资源或调试外部 API。 | 只需要设置 `config.networking.type` 为 `unrestricted`。                                 |
| `limited`      | 沙箱只应该访问固定外部服务，例如企业 API、指定对象存储域名或固定回调地址。       | 设置 `config.networking.type` 为 `limited`，并在 `allowed_hosts` 中列出允许访问的域名。 |

创建限定出网的云环境时，参考以下示例：

```bash
environment=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/environments" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<'EOF'
{
  "name": "<ENVIRONMENT_NAME>",
  "config": {
    "type": "cloud",
    "networking": {
      "type": "limited",
      "allowed_hosts": [
        "api.example.com",
        "*.example-cdn.com"
      ],
      "allow_package_managers": true
    },
    "packages": {
      "pip": ["requests"]
    }
  }
}
EOF
)

ENVIRONMENT_ID=$(jq -er '.id' <<<"$environment")

echo "Environment ID: $ENVIRONMENT_ID"
```

限定出网策略包含以下配置项：

- `allowed_hosts`：允许沙箱直接访问的外部域名列表，最多 64 个域名。只支持裸域名或最左侧通配符域名，例如 `api.example.com`、`*.example-cdn.com`。不要填写 URL、端口、路径、查询参数、IP 地址或 `localhost`。

- `allow_package_managers`：是否额外允许包管理器访问平台配置的软件源域名。开启后，沙箱可以为 `apt`、`cargo`、`gem`、`go`、`npm`、`pip` 依赖访问对应软件源；关闭或省略时，`packages` 不会自动放行外部软件源。

  > **说明**

  > `limited` 是失败关闭策略。省略 `allowed_hosts` 且未开启 `allow_package_managers` 时，沙箱不会额外放行外部域名。更新 Environment 后，只有之后创建或升级的 Session 使用新策略，已有 Session 继续使用创建时冻结的配置。

### 配置产物存储

需要将产物长期保存在自己的 TOS Bucket 时，为 Environment 配置 `config.tos`；继续使用方舟公共 TOS 时，省略该字段。`config.tos` 控制平台将 outputs 产物注册到 Files API 时使用的持久化位置，不等同于 `resources` 中 `type: tos` 的沙箱挂载目录。

> **说明**

> `config.tos` 只决定产物存储位置。需要在沙箱中读取或写入 TOS 目录时：未绑定独立沙箱实例的 Session 使用 `resources[type=tos]`；绑定独立沙箱实例的 Session 在创建实例时通过 `config_overrides.mounts` 挂载。详见 [配置实例级 TOS 挂载](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview#configure-instance-tos-mounts)。

| 你的配置            | 产物位置                                                                                                                                                    | 你需要做什么                                                                     |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| 不配置 `config.tos` | 方舟公共 TOS                                                                                                                                                | 在平台 TTL 到期前下载所需文件。删除 Session 时，平台会清理默认存储中的关联产物。 |
| 配置 `config.tos`   | 你的 TOS Bucket。平台从 outputs 目录注册产物时，Files API 写入前缀为 `{prefix}outputs/{env-id}/{session-id}/`；最终对象路径以响应中的 `tos.object_key` 为准 | 在 TOS 中管理对象生命周期。删除 Session 不会删除 Bucket 中的对象。               |

将产物写入自己的 TOS Bucket 时，需要满足以下条件：

- 目标 Bucket 已在方舟项目中完成授权，详情请参见 [用户对象存储（TOS）授权](https://ark.volcengine.com/region:cn-beijing/docs/project-configuration#tos-authorization)。

- Bucket 与 Managed Agents 服务须部署在同一地域，跨地域 Bucket 会在预检查阶段被拒绝。

- `bucket` 和 `prefix` 必须同时提供，不能只配置其中一个字段。

- `prefix` 使用相对路径，例如 `ark-files/`。Prefix 无需预先创建。

- 平台从 outputs 目录注册产物时，会在该前缀后追加 `outputs/{env-id}/{session-id}/` 作为 Files API 写入前缀。最终对象路径以响应中的 `tos.object_key` 为准，通常还会包含 `ark_processed/{file_id}/{file_type}/{filename}`。

- 直接调用 Files API 并传入 `tos[prefix]` 时，不会追加 Environment ID 或 Session ID，但 Files API 仍会在该前缀下生成服务侧处理目录。

更新 Environment 的 `config.tos` 时，传入的配置会整体替换现有配置，必须同时提供 `bucket` 和 `prefix`；当前接口不支持清空已配置的 `tos`。以下示例演示创建带产物存储的 Environment，以及为后续 Session 更新存储位置：

```Bash
# Create an environment that stores outputs in your TOS bucket.
environment=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/environments" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<'EOF'
{
  "name": "<ENVIRONMENT_NAME>",
  "config": {
    "type": "cloud",
    "networking": {
      "type": "unrestricted"
    },
    "tos": {
      "bucket": "<TOS_BUCKET>",
      "prefix": "ark-files/"
    }
  }
}
EOF
)

ENVIRONMENT_ID=$(jq -er '.id' <<<"$environment")
echo "Environment ID: $ENVIRONMENT_ID"
# Example output: Environment ID: env-20260723142038-xxxxx

# Replace the output storage configuration for future sessions.
updated_environment=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/environments/$ENVIRONMENT_ID" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<'EOF'
{
  "config": {
    "tos": {
      "bucket": "<NEW_TOS_BUCKET>",
      "prefix": "new-prefix/"
    }
  }
}
EOF
)

jq '{id, tos: .config.tos}' <<<"$updated_environment"
# Example output:
# {
#   "id": "env-20260723142038-xxxxx",
#   "tos": {"bucket": "<NEW_TOS_BUCKET>", "prefix": "new-prefix/"}
# }
```

> **说明**

> 先更新 Environment，再创建需要使用新存储配置的 Session。已有 Session 继续使用创建时的存储配置，不会自动切换到新的 Bucket 或 `prefix`。

## 环境构建

`config.packages` 中配置的依赖包和 `config.build_script` 中的构建脚本，都会在预构建阶段执行并生成沙箱**快照**。后续创建沙箱实例时直接基于快照启动（热启动），避免每次启动都重复安装依赖。

> 快照是一种预先构建好的沙箱镜像，用于加速沙箱实例的启动。平台根据快照内容的稳定性，自动决定快照的有效期：

- **静态快照**：仅包含固定版本依赖（如 `pandas==2.2.0`）、未配置 `config.build_script`。此类快照内容稳定，有效期为**最后一次使用时间 + 120 小时**。

- **动态快照**：包含 `latest` 版本依赖或配置了 `config.build_script`。此类快照**创建后 24 小时自动过期**，到期后下一个实例首次创建时为冷启动，平台自动生成新快照。

执行异步构建时，传入自定义环境 ID 或预置环境 ID：

```Bash
curl -sS -X POST "https://ark.cn-beijing.volces.com/api/v3/environments/$ENVIRONMENT_ID/builds" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Idempotency-Key: $(uuidgen)"
```

受理后通过 [查询构建历史](https://ark.volcengine.com/region:cn-beijing/docs/list-environment-builds-api) 跟踪进度，直到状态变为 `succeeded` 或 `failed`。失败不会撤销此前成功的构建结果。

构建成功后，后续创建实例时传入相同的 `environment_id`，平台自动使用构建好的镜像。

> **说明**

> 出网策略为 `limited` 的环境不支持预构建：自动构建会被跳过，手动构建返回 400 `InvalidParameter.LimitedNetworkSnapshotUnsupported`。加入 `allowed_hosts` 或开启 `allow_package_managers` 不能改变该限制。

## 使用环境配置

环境配置创建后，有两种使用方式：创建 Session 时按环境启动内置沙箱，或创建独立沙箱实例并绑定到 Session。

### 在 Session 中使用

创建 Session 时传入 `environment_id`，即可使用该环境配置的运行配置和产物存储配置。Session 的内置沙箱随 Session 自动创建和回收。

```bash
session=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "agent": "$AGENT_ID",
  "environment_id": "$ENVIRONMENT_ID",
  "title": "Quickstart session"
}
EOF
)

SESSION_ID=$(jq -er '.id' <<<"$session")

echo "Session ID: $SESSION_ID"
```

如果只有某次任务需要使用不同的运行配置，可以在创建 Session 时使用 Environment 覆写，覆盖依赖包、环境变量和产物存储等，不需要修改可复用的环境配置。详情请参见 [覆写 Environment 配置（可选）](https://ark.volcengine.com/region:cn-beijing/docs/start-session#override-environment-config)。

### 创建独立沙箱实例

需要自己管理沙箱生命周期、在多个 Session 之间共享文件或从快照恢复时，创建独立沙箱实例。把环境配置 ID（自定义环境或预置环境）传给 `environment_id`：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{
    "name": "analysis-workspace",
    "environment_id": "env_preset_code-runner",
    "ttl_seconds": 3600
  }'
```

独立沙箱实例支持 `config_overrides`（环境变量、出网策略、运行规格、TOS 挂载）和 `ttl_seconds`、`expiration_policy` 等实例级参数。创建、绑定 Session 和生命周期管理的完整流程见 [配置沙箱实例](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview)。

## 管理环境

预置环境只读，不能更新、归档或删除。本节的列出、查看、更新、归档和删除操作都针对自定义环境。

```bash
# List environments
environments=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/environments" \
    -H "Authorization: Bearer $ARK_API_KEY"
)

# Retrieve a specific environment
environment=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/environments/$ENVIRONMENT_ID" \
    -H "Authorization: Bearer $ARK_API_KEY"
)

# Update environment name, description, and prebuild config
environment=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/environments/$ENVIRONMENT_ID" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<'EOF'
{
  "name": "<UPDATED_ENVIRONMENT_NAME>",
  "description": "<UPDATED_ENVIRONMENT_DESC>",
  "config": {
    "spec": "8x",
    "build_script": "python -c \"print('updated prebuild')\""
  }
}
EOF
)

# Archive an environment while retaining its configuration
environment=$(
  curl -sS --fail-with-body \
    "https://ark.cn-beijing.volces.com/api/v3/environments/$ENVIRONMENT_ID/archive" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{}'
)

# Delete an environment (only if no sessions reference it)
curl -sS --fail-with-body -X DELETE \
  "https://ark.cn-beijing.volces.com/api/v3/environments/$ENVIRONMENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

更新 Environment 时，可以修改名称、描述和运行配置。字段规则和生效范围，详情请参见 [更新环境](https://ark.volcengine.com/region:cn-beijing/docs/update-environment-api)。

不再希望新 Session 使用某个 Environment，但仍需保留配置供查询时，选择 [归档环境](https://ark.volcengine.com/region:cn-beijing/docs/archive-environment-api)。

确定不再保留 Environment 时，先删除所有关联 Session（包括 `status` 为 `terminated` 或已归档的 Session），再 [删除环境](https://ark.volcengine.com/region:cn-beijing/docs/delete-environment-api)。Environment 仍有关联的未删除 Session 时，删除请求返回 HTTP 400 `InvalidAction`；删除操作不可撤销。

归档只改变 Environment 配置的可用性，不会迁移或备份云沙箱、方舟公共 TOS 中的临时产物，以及你自己的 TOS Bucket 中的对象。已有 Session 继续使用创建时保存的环境配置。

## 预置运行时

云沙箱默认包含常见语言运行时、数据库和工具。需要确认具体内置版本、目录用途或完整清单时，详情请参见 [云沙箱参考](https://ark.volcengine.com/region:cn-beijing/docs/cloud-sandbox-reference)。

<a id="doc-2553722"></a>

---

## 云沙箱参考

> 来源：[https://docs.volcengine.com/docs/82379/2553722?lang=zh](https://docs.volcengine.com/docs/82379/2553722?lang=zh)

本文介绍 Managed Agents 云端沙箱的环境模板、资源规格、预安装编程语言、数据库和常用工具（Utilities），便于在配置环境或评估任务依赖时快速参考。

云端沙箱运行在方舟提供的隔离 Linux 容器中。运行时、数据库客户端和常用命令行工具已预安装，Agent 可以直接使用。

> 本文中规格描述适用于 `cloud` 类型的 Environments。

## 环境模板

创建云环境时，可以通过 `config.template_id` 选择镜像类别（`base` 或 `browser`），未配置时默认使用 `base`。这里的取值是镜像类别，不是预置环境 ID；预置环境的选择见 [使用预置环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment#use-preset-environment)。

| 用户场景                                                 | 推荐模板  | 模板说明                                                                                                |
| -------------------------------------------------------- | --------- | ------------------------------------------------------------------------------------------------------- |
| 执行代码、处理文件、处理数据或调用命令行工具。           | `base`    | 基础云沙箱模板，预置常见语言运行时、数据库客户端和命令行工具。                                          |
| 访问网页、解析页面、检查前端页面或执行浏览器自动化任务。 | `browser` | 浏览器任务模板，在基础能力上预置 Chromium、Playwright、`playwright-cli`、浏览器系统依赖和常用中文字体。 |

`browser` 模板包含 `base` 模板的基础能力，并额外提供浏览器任务所需的运行依赖。下表列出两种模板的能力差异。镜像中的系统包和补丁版本会随平台维护更新。

| 能力           | `base`                                                                                    | `browser`                                                                   |
| -------------- | ----------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| 基础语言运行时 | 预置 Python、Node.js、Go、Rust、Java、Ruby、PHP 和 C/C++ 构建工具。                       | 与 `base` 一样。                                                            |
| 包管理工具     | 预置 pip、uv、npm、yarn、pnpm、go modules、cargo、maven、gradle、bundler、gem、composer。 | 与 `base` 一样。                                                            |
| 数据库能力     | 预置 SQLite、本地数据库客户端和连接外部数据库所需的常用客户端工具。                       | 与 `base` 一样。                                                            |
| 命令行工具     | 预置 git、curl、wget、jq、归档压缩工具、远程访问工具、构建工具、搜索工具和文本处理工具。  | 与 `base` 一样。                                                            |
| 文档和媒体处理 | 预置音视频、图片、Office 文档、PDF、OCR 和 LaTeX 命令行工具及中英文字体。                 | 与 `base` 一样。                                                            |
| 浏览器运行依赖 | 未预装。                                                                                  | 预置 Chromium、Playwright、`playwright-cli`、浏览器系统依赖和常用中文字体。 |

> **说明**

> 模板不包含业务代码依赖、私有源依赖和大体积资源。任务依赖这些内容、固定版本工具或其他浏览器自动化框架时，通过 `config.packages` 或 `config.build_script` 安装。

## 编程语言

预装常见编程语言及其对应的包管理工具，可直接用于脚本执行、项目构建和依赖安装。

| 编程语言 | 版本    | 包管理工具      |
| -------- | ------- | --------------- |
| Python   | 3.12+   | pip, uv         |
| Node.js  | 20+     | npm, yarn, pnpm |
| Go       | 1.25+   | go modules      |
| Rust     | 1.77+   | cargo           |
| Java     | 21+     | maven, gradle   |
| Ruby     | 3.3+    | bundler, gem    |
| PHP      | 8.3+    | composer        |
| C/C++    | GCC 13+ | make, cmake     |

## 数据库

默认提供轻量数据库和数据库客户端，适合本地数据处理，或连接外部数据库/实例。

| 数据库            | 描述                                    |
| ----------------- | --------------------------------------- |
| SQLite            | 已预安装，可立即使用                    |
| PostgreSQL 客户端 | 用于连接外部数据库的 `psql` 客户端。    |
| Redis 客户端      | 用于连接外部 Redis 实例的 `redis-cli`。 |

- SQLite 可在本地使用。

- 数据库服务器，例如 PostgreSQL 和 Redis，默认不在沙箱环境中运行。沙箱提供用于连接的客户端工具。

## Utilities 工具

内置多类常用工具，覆盖系统操作、开发构建、文件搜索、进程查看和文本处理等场景。

### 系统工具

| 工具                  | 描述                                     |
| --------------------- | ---------------------------------------- |
| `git`                 | 版本控制。                               |
| `curl`, `wget`        | HTTP 客户端。                            |
| `jq`                  | JSON 处理。                              |
| `tar`, `zip`, `unzip` | 归档、压缩与解压工具。                   |
| `ssh`, `scp`          | 远程访问与文件传输工具（需要启用网络）。 |
| `tmux`, `screen`      | 终端多路复用工具。                       |

### 开发工具

| 工具             | 描述             |
| ---------------- | ---------------- |
| `make`, `cmake`  | 构建系统。       |
| `ripgrep` (`rg`) | 快速文件搜索。   |
| `tree`           | 目录结构可视化。 |
| `htop`           | 进程监控。       |

### 文本处理

| 工具                 | 描述                 |
| -------------------- | -------------------- |
| `sed`, `awk`, `grep` | 流式文本处理工具。   |
| `vim`, `nano`        | 文本编辑器。         |
| `diff`, `patch`      | 文件比较与补丁工具。 |

### 文档和媒体处理

| 工具                                       | 描述                                                            |
| ------------------------------------------ | --------------------------------------------------------------- |
| `ffmpeg`, `ffprobe`                        | 转换音视频格式，并读取媒体流和编码信息。                        |
| ImageMagick（`convert`, `identify`）       | 转换、处理图片，并读取图片尺寸和格式信息。                      |
| Pandoc、LibreOffice                        | 通过命令行或 headless 模式转换常见文档、演示文稿和电子表格。    |
| Poppler（`pdftotext`, `pdftoppm`）、`qpdf` | 提取 PDF 文本、将 PDF 页面转换为图片，以及检查或处理 PDF 结构。 |
| Tesseract                                  | 识别英语和简体中文图片中的文字。                                |
| `pdflatex`, `xelatex`, `latexmk`           | 编译中英文 LaTeX 文档。                                         |
| Noto CJK、DejaVu、Liberation               | 为文档转换、排版和图片渲染提供常用中英文字体。                  |

> **说明**

> 文档转换工具以命令行或 headless 模式运行，沙箱不提供桌面环境。ImageMagick 保留 PDF 和 PostScript 安全限制；需要提取 PDF 文本或将页面转换为图片时，使用 Poppler 工具。沙箱不预装 Docker CLI 或 Docker daemon。

## 沙箱规格

以下为云端沙箱的基础规格和可选资源规格，可用于评估运行时资源和网络能力。

| 属性     | 具体配置         |
| -------- | ---------------- |
| 操作系统 | Ubuntu 22.04 LTS |
| 架构     | x86_64 (amd64)   |
| 磁盘空间 | 约 10 GiB        |
| 网络     | 默认开启         |

创建云环境时，可以通过 `config.spec` 选择 CPU 和内存规格。未配置时默认使用 `1x`。

| **config.spec** | CPU     | 内存   |
| --------------- | ------- | ------ |
| `1x`            | 2 vCPU  | 4 GiB  |
| `2x`            | 4 vCPU  | 8 GiB  |
| `4x`            | 8 vCPU  | 16 GiB |
| `8x`            | 16 vCPU | 32 GiB |

## 关键目录及 Agent 权限

云端沙箱的文件系统按用途划分为**工作区**、**挂载目录**和**临时目录**三类。挂载目录 `/mnt` 下进一步区分只读的知识与资源（Memory、Skills、上传文件）和读写的产出与存储（Outputs、Storage）。Agent 通过标准文件工具访问这些目录，权限由平台强制约束。

> **说明**

> 未绑定独立沙箱实例时，Session 可以通过 `resources` 使用 `/mnt/session/uploads` 和 `/mnt/session/storage`。绑定独立实例后，`/mnt/session/storage` 不再由 Session `resources` 提供；TOS 挂载路径由实例的 `mount_path` 决定，详见 [配置实例级 TOS 挂载](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview#configure-instance-tos-mounts)。

### 目录布局

```text
/
├── workspace/                # 工作区，读写，Agent 的主要工作目录
│   └── AGENTS.md             # System Prompt，只读
├── mnt/                      # 挂载目录
│   ├── memory/               # Agent Memory，只读，见 persistent-memory
│   ├── skills/               # Agent Skills，只读，见 skills
│   └── session/
│       ├── uploads/          # 用户上传文件挂载目录，只读，见 upload-and-mount-files
│       ├── outputs/          # Agent 产出目录，读写，通过 Files API 注册和下载
│       └── storage/          # 通过 Session resources 挂载的 TOS 目录，读写
└── tmp/                      # 临时目录，读写
```

### 目录权限

| 目录                   | 用途                                                                                                                                                                                                         | Agent 读权限 | Agent 写权限 |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------ | ------------ |
| `$HOME`                | 用户 Home                                                                                                                                                                                                    | ◉            | ◉            |
| `/workspace`           | 工作区，Agent 的主要工作目录<br><br>**注意**：`/workspace/AGENTS.md`（System Prompt）为 read\-only 权限。                                                                                                    | ◉            | ◉            |
| `/mnt`                 | 挂载目录                                                                                                                                                                                                     | ◉            | ◉            |
| `/mnt/memory`          | Agent Memory 目录，参见 [Memory](https://ark.volcengine.com/region:cn-beijing/docs/persistent-memory)                                                                                                        | ◉            | ◯            |
| `/mnt/skills`          | Agent Skills 目录，参见 [Skills](https://ark.volcengine.com/region:cn-beijing/docs/skills)                                                                                                                   | ◉            | ◯            |
| `/mnt/session/uploads` | Files API 上传文件挂载目录，参见 [上传并挂载文件](https://ark.volcengine.com/region:cn-beijing/docs/upload-and-mount-files)                                                                                  | ◉            | ◯            |
| `/mnt/session/outputs` | Agent 产出目录。写入这里的文件会注册到 Files API；需要将产物写入自己的 TOS Bucket 时，为 Environment 配置 `config.tos`                                                                                       | ◉            | ◉            |
| `/mnt/session/storage` | Session 的 TOS 资源挂载目录。绑定独立实例时不适用，TOS 改为实例级挂载，详见 [配置实例级 TOS 挂载](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview#configure-instance-tos-mounts) | ◉            | ◉            |
| `/tmp`                 | 临时目录                                                                                                                                                                                                     | ◉            | ◉            |
| 其它任意路径           | ◯                                                                                                                                                                                                            | ◯            | ◯            |

### 区分产物存储与 TOS 资源挂载

`/mnt/session/outputs` 和 `/mnt/session/storage` 都可能关联 TOS，但用途不同：

| 能力                 | 沙箱路径               | 用途                                                                                                                                      |
| -------------------- | ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| Environment 产物存储 | `/mnt/session/outputs` | Agent 写入最终交付物。不配置 `config.tos` 时使用方舟公共 TOS；需要写入自己的 TOS Bucket 时配置该字段。Agent 使用的沙箱路径不变。          |
| Session TOS 资源     | `/mnt/session/storage` | 将已有 TOS 对象作为 Session 输入或共享数据挂载到沙箱，通过 `resources` 配置。仅适用于未绑定独立实例的 Session；绑定实例后改用实例级挂载。 |

Environment 产物存储的配置方法，详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment#configure-output-storage)。

### 使用规则

Agent 在沙箱中读写文件时应遵循以下规则，避免误改只读资源或将中间产物遗留到用户可见目录：

- **主要工作目录**：使用 `/workspace` 存放项目文件、中间构建产物、脚本执行结果等 Agent 的主要工作内容。

- **读取用户输入**：从 `/mnt/session/uploads` 读取用户通过 Files API 上传的文件；该目录只读，如需修改，请在 `/workspace` 或 `/mnt/session/outputs` 下创建派生文件。

- **写入最终产物**：将需要回传给用户的最终交付物写入 `/mnt/session/outputs`；写入此目录的文件会注册到 Files API，并按 Environment 或 Session 覆写指定的位置存储。

- **跨 Session 复用数据**：未绑定独立实例时，通过 Session `resources` 将 TOS 目录挂载到 `/mnt/session/storage`。绑定独立实例时，在创建实例时通过 `config_overrides.mounts` 挂载 TOS 目录，所有绑定该实例的 Session 共享同一份挂载。

- **临时文件**：使用 `/tmp` 存放临时缓存和命令中间结果；生命周期随 Session。

- **只读挂载**：不要修改 `/mnt/memory`、`/mnt/skills`、`/mnt/session/uploads`；这些目录承载 Agent 的记忆、能力和用户输入资源。

- **产物路径回报**：如生成了最终交付文件，在最终响应中告知用户对应的文件路径。

<a id="doc-2880649"></a>

---

## 配置 CUA 桌面环境

> 来源：[https://docs.volcengine.com/docs/82379/2880649?lang=zh](https://docs.volcengine.com/docs/82379/2880649?lang=zh)

CUA（Computer Use Agent）让 Agent 像人一样使用一台云端电脑：看到桌面画面、点击、输入、打开应用和浏览器。办公编辑、图像设计、跨应用操作这类只有图形界面才能完成的任务，可以用 CUA 交给 Agent。

CUA 桌面沙箱在标准沙箱实例上增加桌面能力，复用环境配置、实例生命周期、网络、存储和权限。你可以让自建 Agent 控制每一步动作，或直接把自然语言目标交给平台托管执行。

> **说明**

> 此为邀测能力，如需使用，提交 [测试申请工单](https://console.volcengine.com/auth/login?redirectURI=%2Fworkorder%2Fcreate%3Fstep%3D2%26SubProductID%3DP00001166)。

## 选择使用方式

| 你的目标               | 典型场景                               | 推荐方式        | 是否需要自建 Agent |
| ---------------------- | -------------------------------------- | --------------- | ------------------ |
| 自己控制每一步桌面动作 | 自建 Agent 做网页自动化、操作桌面软件  | 桌面操作（MCP） | 是                 |
| 直接给自然语言目标     | 批量处理表格、生成报告、跨应用整理数据 | CUA 任务执行    | 否                 |

两种方式可以组合：例如先用 MCP 完成几步固定操作，再提交 CUA 任务处理剩余部分。下文先讲准备工作，再按两种方式展开。

## 准备工作

使用 CUA 前需要完成三步：创建 CUA 环境、创建沙箱实例、等待桌面就绪。

### 创建 CUA 环境

CUA 桌面能力通过 Environment 的镜像类别开启，和 `base`、`browser` 一样是 `config.template_id` 的一个取值。CUA 镜像只在**自定义环境**中可选，预置环境不提供，使用前需先创建选择 `computer` 或 `windows-aio` 镜像的自定义环境。

| 镜像类别      | 操作系统 | 适用场景                                           | 规格                                        |
| ------------- | -------- | -------------------------------------------------- | ------------------------------------------- |
| `computer`    | Linux    | Linux 桌面软件、浏览器自动化                       | 4C8G / 8C16G / 16C32G（`2x` / `4x` / `8x`） |
| `windows-aio` | Windows  | Windows 专属软件，如 Windows 版 WPS、飞书、VS Code | 4C8G / 8C16G / 16C32G（`2x` / `4x` / `8x`） |

两种镜像预装的桌面软件不同，完整清单见 [云沙箱参考](https://ark.volcengine.com/region:cn-beijing/docs/cloud-sandbox-reference#environment-templates)。

创建 CUA 环境时：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/environments" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "cua-demo",
    "config": {
      "type": "cloud",
      "template_id": "computer",
      "spec": "2x",
      "cua": {"model_ref": "<model_ref>"}
    }
  }'
```

> **说明**

- > CUA 镜像只支持 `2x`、`4x`、`8x` 规格，默认 `2x`，不支持 `1x`。具体可用的规格以实际创建时可选规格为准。

- > `config.cua.model_ref` 指定后续 CUA 任务的默认模型，保存的是模型引用，不保存 API Key 或凭据。填写查询 CUA 可用模型列表接口返回的 `items[].model_ref` 原样值，不同环境格式可能不同（例如 `ark-ma/deepseek-v4-flash`）；省略时使用平台默认模型。

- > 通过该 Environment 创建沙箱实例时，默认模型会冻结到实例配置；更新 Environment 不影响已有实例。

- > 预装软件清单和镜像能力差异，见 [云沙箱参考](https://ark.volcengine.com/region:cn-beijing/docs/cloud-sandbox-reference#environment-templates)。

### 创建沙箱实例

用 CUA 环境的 `environment_id` 创建独立沙箱实例，返回的 `sbi-` 开头 ID 就是后续所有桌面接口使用的 `sandbox_id`：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{
    "name": "cua-demo",
    "environment_id": "env-cua-demo",
    "ttl_seconds": 3600
  }'
```

需要为这个实例单独指定 CUA 模型时，在创建时传入 `config_overrides.cua.model_ref`；省略时继承环境的默认模型。

Session 要使用桌面时，创建 Session 时通过 `sandbox.sandbox_id` 绑定这个实例。实例仍然是独立沙箱实例，Session 不拥有它的生命周期。后续示例中的 `$SANDBOX_ID` 指创建实例返回的 `sbi-` 开头 ID。

### 等待桌面就绪

沙箱实例运行中，不代表桌面已经可以操作。创建实例后先查询实例详情，检查 `desktop_readiness`：

```Bash
# 查看桌面整体状态和各服务状态
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  | jq '.desktop_readiness'
```

等待桌面就绪后再调用桌面接口：

```Bash
while :; do
  STATUS=$(curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    | jq -r '.desktop_readiness.status // "unknown"')
  echo "desktop_readiness=$STATUS"
  [ "$STATUS" = "ready" ] && break
  sleep 5
done
```

- `desktop_readiness.status` 为 `ready` 时桌面可以操作；`unavailable` 表示桌面暂时不可用；`unknown` 表示服务状态尚未确定。

- `desktop_readiness.services` 列出服务名称：`display`（显示）、`screenshot`（截图）、`input`（输入）、`computer_mcp`（桌面 MCP）。当前各服务状态可能返回 `unknown`，以整体 `status` 为准。

- 实例状态和桌面状态分开判断，不要用实例的 `status` 代替桌面就绪状态。

## 桌面操作（MCP）

获得 CUA 沙箱实例后，可以通过桌面 MCP 端点调用环境信息、终端、文件、截图、键鼠、UI 和浏览器工具。端点是标准 Streamable HTTP MCP 传输：

| 动作     | 方法     | 说明                                                                     |
| -------- | -------- | ------------------------------------------------------------------------ |
| 发送消息 | `POST`   | 发送 MCP JSON\-RPC 消息，包括 `initialize`、`tools/list` 和 `tools/call` |
| 订阅事件 | `GET`    | 以 SSE 订阅服务端消息流，携带已建立的 `Mcp-Session-Id`                   |
| 关闭会话 | `DELETE` | 关闭 MCP 传输会话，不影响沙箱实例                                        |

```Bash
# 初始化 MCP 会话，响应头返回 Mcp-Session-Id
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Accept: application/json, text/event-stream" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"my-client","version":"0.1.0"}}}'

# 发送 JSON-RPC 消息
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Accept: application/json, text/event-stream" \
  -H "Content-Type: application/json" \
  -H "Mcp-Session-Id: $SESSION_ID" \
  -d '{"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "computer_screenshot", "arguments": {}}}'
```

也可以直接用支持 Streamable HTTP 的 MCP 客户端连接这个 URL，由客户端完成 `initialize`、`tools/list` 和 `tools/call` 握手。首次 `initialize` 的响应头会返回 `Mcp-Session-Id`，后续请求需要携带。

工具清单和参数 schema 通过 `tools/list` 获取，不同镜像支持的工具不同。同一桌面同时只允许一个有效输入方（人工或 Agent），MCP 连接到期后需重新建立。

截图、鼠标和键盘工具共用几个参数：`point` 是截图坐标，`frame_ref` 是截图画面引用，拖拽用 `start_point` 和 `end_point`，`key` 是按键或组合键（如 `ctrl s`），`text` 是输入文本。

### 环境与文件

| 工具名                                                            | 功能                                                                                             |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| `environment_describe`                                            | 查看操作系统、用户、工作目录、显示器、资源和支持的工具。提交任务前建议先调用，确认路径和 shell。 |
| `environment_software`                                            | 查看已安装软件及版本。                                                                           |
| `environment_takeover`                                            | 人工接管桌面控制权；接管后 Agent 的旧输入失效。                                                  |
| `environment_release`                                             | 归还桌面控制权，Agent 重新观察桌面后继续。                                                       |
| `terminal`                                                        | 在客机执行命令，返回 stdout、stderr 和退出码。                                                   |
| `process`                                                         | 查看和管理客机进程。                                                                             |
| `read_file`、`write_file`、`search_files`、`patch`、`export_file` | 读取、写入、搜索、修改和导出客机文件。                                                           |
| `execute_code`                                                    | 执行代码片段，语法和返回值以 `tools/list` 返回的 schema 为准。                                   |
| `computer_batch`                                                  | 批量执行桌面动作，具体参数以 schema 为准。                                                       |

### 截图

| 工具名                | 功能             | 主要参数                                              |
| --------------------- | ---------------- | ----------------------------------------------------- |
| `computer_screenshot` | 截取当前桌面画面 | 可选 `window_ref`，指定只截某个窗口；省略时截整个桌面 |

截图是模型判断下一步操作的基础。先看画面，再决策。

### 鼠标

坐标基于最近一次 `computer_screenshot` 返回的画面，原点为截图左上角。

| 工具名                  | 功能       | 主要参数                                |
| ----------------------- | ---------- | --------------------------------------- |
| `computer_click`        | 左键单击   | `point`、`frame_ref`                    |
| `computer_double_click` | 左键双击   | `point`、`frame_ref`                    |
| `computer_right_click`  | 右键单击   | `point`、`frame_ref`                    |
| `computer_middle_click` | 中键单击   | `point`、`frame_ref`                    |
| `computer_triple_click` | 左键三击   | `point`、`frame_ref`                    |
| `computer_move_to`      | 移动鼠标   | `point`、`frame_ref`                    |
| `computer_drag`         | 拖拽       | `start_point`、`end_point`、`frame_ref` |
| `computer_mouse_down`   | 按下鼠标键 | `point`、`frame_ref`                    |
| `computer_mouse_up`     | 松开鼠标键 | `point`、`frame_ref`                    |
| `computer_scroll`       | 滚轮       | `point`、方向、滚动量                   |

### 键盘

| 工具名              | 功能         | 主要参数             |
| ------------------- | ------------ | -------------------- |
| `computer_key`      | 按键或组合键 | `key`（如 `ctrl s`） |
| `computer_hold_key` | 持续按住     | 按实际 schema        |
| `computer_type`     | 输入文本     | `text`               |
| `computer_wait`     | 等待         | 按实际 schema        |

### 结构化 UI

读取桌面 UI 元素树（应用、窗口、控件），直接定位按钮和输入框，不依赖截图坐标。

| 类别     | 作用                                                                                       | 工具名                                                                                                                                                                                                                                                                  |
| -------- | ------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 窗口管理 | 列出应用和窗口，激活指定窗口                                                               | `computer_ui_list_apps`、`computer_ui_list_windows`、`computer_ui_activate_window`                                                                                                                                                                                      |
| 元素查找 | 读取元素树、按条件搜索、读取值/属性/焦点、等待元素出现                                     | `computer_ui_inspect`、`computer_ui_search`、`computer_ui_get_value`、`computer_ui_get_properties`、`computer_ui_get_focused`、`computer_ui_wait_for`                                                                                                                   |
| 控件操作 | 按元素引用点击、双击、右键、移动、悬停、拖拽、设置值、聚焦、滚动、滚动到可见、调用默认动作 | `computer_ui_click`、`computer_ui_double_click`、`computer_ui_right_click`、`computer_ui_move_to`、`computer_ui_hover`、`computer_ui_drag`、`computer_ui_set_value`、`computer_ui_focus`、`computer_ui_scroll`、`computer_ui_scroll_into_view`、`computer_ui_invoke` 等 |

### 浏览器

直接操作沙箱中的 Chrome，不需要通过桌面截图定位。

| 类别     | 作用                                                                   | 工具名                                                                                                                                                                                                                   |
| -------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 页面管理 | 列出、新建、切换、关闭标签页，打开指定网址                             | `browser_list_pages`、`browser_new_page`、`browser_select_page`、`browser_close_page`、`browser_navigate_page`                                                                                                           |
| 网页读取 | 读取 DOM 快照或页面截图                                                | `browser_take_snapshot`（DOM 快照）、`browser_take_screenshot`                                                                                                                                                           |
| 网页交互 | 点击、填表、输入、按键、悬停、滚动、拖拽、上传文件、处理弹窗、等待条件 | `browser_click`、`browser_fill`、`browser_fill_form`、`browser_type_text`、`browser_press_key`、`browser_hover`、`browser_scroll`、`browser_drag`、`browser_upload_file`、`browser_handle_dialog`、`browser_wait_for` 等 |

## CUA 任务

不自己写 Agent Loop，把自然语言目标提交给平台，平台自动循环执行截图→推理→操作→回传。任务接口返回统一封装：业务字段在 `data` 中，`data.invocation_id` 是任务 ID，后续查询、等待、回答、取消和获取产物都把它作为任务 ID 使用。

### 提交任务

桌面工作目录因镜像而异。提交任务前可以先通过 MCP 的 `environment_describe` 查看 `working_directory`，或直接在任务里使用相对路径；Linux 桌面通常是 `/root/Desktop/workspace`。

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua/v1/tasks" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{
    "objective": "打开工作目录下的 input.xlsx，汇总各 Sheet 数据并保存为 summary.xlsx",
    "model_ref": "<model_ref>",
    "wait_ms": 0
  }'
```

| 参数               | 必填 | 说明                                                       |
| ------------------ | ---- | ---------------------------------------------------------- |
| `objective`        | 是   | 自然语言任务目标                                           |
| `Idempotency-Key`  | 是   | 幂等键，也可改用 body `idempotency_key`，二选一            |
| `model_ref`        | 否   | CUA 模型引用，省略使用实例默认模型                         |
| `wait_ms`          | 否   | 本次请求等待毫秒数，`0` 表示异步受理并立即返回，最大 60000 |
| `disable_ask_user` | 否   | 禁止任务提问，设为 `true` 后不会进入 `needs_input`         |
| `context_id`       | 否   | 连续上下文 ID                                              |
| `artifact_checks`  | 否   | 产物校验列表，按路径校验 sha256，最多 8 项                 |

### 任务阶段

| 阶段          | 说明                                 |
| ------------- | ------------------------------------ |
| `in_progress` | 执行中                               |
| `needs_input` | 等待你的输入或确认                   |
| `completed`   | 成功完成，可获取结果和产物           |
| `failed`      | 执行失败，`diagnostics` 包含诊断信息 |
| `cancelled`   | 已取消                               |

### 查询和等待

```Bash
# 查询当前阶段
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua/v1/tasks/$TASK_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

# 长轮询等待阶段变化
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua/v1/tasks/$TASK_ID/watch" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"wait_ms": 3000}'
```

`outcome` 为 `in_progress` 时可以继续等待；`needs_input` 时回答任务；终态时直接使用返回结果。任务进入终态后，也可以用 `GET /v1/tasks/$TASK_ID/result` 获取结果。

### 回答和取消

```Bash
# 回答任务的提问
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua/v1/tasks/$TASK_ID/answer" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{"answer": "保存为 summary.xlsx"}'

# 取消任务（不需要请求体）
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua/v1/tasks/$TASK_ID/cancel" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -X POST
```

取消是异步的：响应中的 `cancel_requested` 表示请求已受理，用查询或等待接口确认任务进入 `cancelled`。取消不销毁沙箱实例。

### 获取产物

```Bash
# 产物列表
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua/v1/tasks/$TASK_ID/artifacts" \
  -H "Authorization: Bearer $ARK_API_KEY"

# 按产物 ID 下载
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua/v1/artifacts/$ARTIFACT_ID/content?task_id=$TASK_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  --output result.zip
```

产物列表中的每个产物含 `id`、`name`（可选）、`mime_type`（可选）和 `content_url`（带鉴权的下载地址）。`content_url` 可以直接请求，也可以按产物 ID 重新下载。

### 端到端示例

把提交、等待、读取结果和下载产物串成一个最小闭环。示例依赖 `curl` 和 `jq`：

```Bash
CUA="https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua/v1"

# 1. 提交任务，wait_ms=0 表示异步受理
TASK_ID=$(curl -sS "$CUA/tasks" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{"objective": "打开浏览器，搜索北京今天的天气，把结果保存为 weather.md 并作为产物交付", "wait_ms": 0}' \
  | jq -er '.data.invocation_id')

# 2. 长轮询直到任务离开 in_progress
while :; do
  OUTCOME=$(curl -sS "$CUA/tasks/$TASK_ID/watch" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"wait_ms": 5000}' | jq -r '.data.outcome')
  echo "outcome=$OUTCOME"
  [ "$OUTCOME" != "in_progress" ] && break
done

# 3. 读取结果
curl -sS "$CUA/tasks/$TASK_ID/result" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  | jq '.data | {outcome, result}'

# 4. 下载全部产物
curl -sS "$CUA/tasks/$TASK_ID/artifacts" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  | jq -r '.data.artifacts[] | "\(.id)\t\(.name)"' \
  | while IFS=$'\t' read -r ARTIFACT_ID ARTIFACT_NAME; do
      curl -sS --get "$CUA/artifacts/$ARTIFACT_ID/content" \
        --data-urlencode "task_id=$TASK_ID" \
        -H "Authorization: Bearer $ARK_API_KEY" \
        -H "Accept: application/octet-stream" \
        --output "./${ARTIFACT_NAME}"
    done
```

如果等待返回 `needs_input`，先调用回答接口，再继续等待；返回 `failed` 或 `cancelled` 时，读取 `diagnostics` 定位原因。

### 连续上下文

多个任务之间保持对话历史，模型知道前面的操作做了什么。

```Bash
# 创建上下文
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua/v1/contexts" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"title": "数据处理工作流"}'

# 在上下文中提交任务
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/cua/v1/contexts/$CONTEXT_ID/tasks" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{"objective": "读取 survey.csv，统计各选项占比"}'
```

上下文管理接口：

- 列出上下文：`GET /v1/contexts`

- 查询详情：`GET /v1/contexts/$CONTEXT_ID`

- 追加备注：`POST /v1/contexts/$CONTEXT_ID/notes`

- 查看时间线：`GET /v1/contexts/$CONTEXT_ID/timeline`

上下文固定属于一个沙箱实例，不能跨实例使用。

### 独立调用

不绑定上下文的单次调用使用 `POST /v1/invocations`，参数与提交任务基本一致，但不支持 `context_id` 和 `artifact_checks`。调用返回的 `invocation_id` 用调用接口查询、回答和取消；需要连续对话历史时，改用连续上下文和上下文任务接口。

## 模型管理

**模型引用（** **`model_ref`** **）** 是平台模型目录中的模型标识，例如 `ark-ma/deepseek-v4-flash`（以模型列表返回值为准）。创建环境配置或实例时只校验格式（1～256 个字符），模型是否可用在提交任务时由平台校验。

### 查询可用模型

任一 CUA 桌面实例创建后，可以查询当前可用的模型引用：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/models" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

响应字段：

- `items`：模型列表。

- `default_model_ref`：实例默认模型。

- `catalog_revision`：目录版本。

- `next_cursor`：下一页游标，没有更多数据时为 null。

创建环境配置时可以先省略 `model_ref`，实例按平台默认模型运行；需要指定其他模型时，从列表取 `model_ref` 填入环境配置或实例覆写。

### 修改实例默认模型

创建实例时可覆盖环境默认模型（`config_overrides.cua.model_ref`）；已创建的实例也可热修改，更新时传 `cua` 对象，其中 `model_ref` 填模型引用：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cua": {"model_ref": "<model_ref>"}}'
```

修改后，后续不指定 `model_ref` 的任务使用新的默认模型。更新实例不影响 Environment 配置。

<a id="doc-2664204"></a>

---

## 自托管环境概述

> 来源：[https://docs.volcengine.com/docs/82379/2664204?lang=zh](https://docs.volcengine.com/docs/82379/2664204?lang=zh)

本文介绍方舟 Managed Agents 自托管环境（Self\-hosted Environment）的适用场景、工作原理和能力边界，帮助你判断是否应该选择自托管环境。

## 什么是自托管环境

自托管环境将 Agent 的工具执行、文件系统和网络放在企业自己的基础设施，而方舟继续托管模型推理、Agent 编排、Session 管理与事件流。

在当前工具体系中，迁移到企业 Worker 的执行能力是主 Agent 的 `bash`、`read`、`write`、`edit`、`glob` 和 `grep`。Web、MCP、多模态工具和自定义工具的执行方不随 Environment 类型变化。

**方舟负责**：

- 模型推理与 Agent 编排

- Session 生命周期管理

- 事件流持久化与实时推送

- Work Queue 的生成与调度

**企业负责**：

- 部署 Worker 进程，轮询并执行 Work Item

- 提供 Sandbox 执行环境（容器、VM 或物理机）

- 管理企业侧工具使用的文件系统、网络策略和内部资源访问

- 控制镜像、计算资源和审计

自托管环境继续使用方舟托管的 Agent 编排、Session 生命周期和事件协议，但执行面能力与云环境不同。自托管 Session 不支持通过 `resources` 挂载 Files、Memory Store 或 TOS 对象，也不能通过 Environment 配置依赖包、环境变量、网络策略和产物存储。相关输入、运行时配置与产物转存需要由企业在 Worker 与 Sandbox 中自行准备和管理。

## 适用场景

以下场景适合使用自托管环境：

- **敏感代码或文件不能进入平台云沙箱**：数据合规要求企业代码、密钥或内部文件不离开企业控制范围。

- **Agent 需要访问企业内网 API、数据库或代码仓库**：工具调用需要访问仅在企业内网可达的服务，无法通过公网暴露。

- **企业需要控制镜像、网络策略和计算资源**：对 Agent 执行环境有定制化要求，需要指定操作系统、预装工具或网络白名单。

- **企业已有容器、Kubernetes 或 MicroVM 基础设施**：希望复用现有集群调度、监控和日志体系。

## 不适用场景

以下场景不建议使用自托管环境：

- **希望零运维、按需自动拉起 Sandbox**：云环境由方舟全托管，无需企业部署和维护 Worker。

- **不具备安全隔离工具执行的能力**：自托管环境要求企业自行实现 Sandbox 隔离，否则 Agent 可能越权访问主机资源。

- **仅需调用少量外部业务函数**：如果工具只是调用企业已有的 HTTP API，优先考虑 [Custom Tool](https://ark.volcengine.com/region:cn-beijing/docs/tools) 或 [MCP](https://ark.volcengine.com/region:cn-beijing/docs/mcp)，无需部署 Worker。

## 与云环境的区别

| 维度                        | 云环境                                                    | 自托管环境                                                     |
| --------------------------- | --------------------------------------------------------- | -------------------------------------------------------------- |
| 主 Agent 的 Bash 和文件工具 | 方舟云沙箱执行                                            | 企业 Worker 在企业 Sandbox 中执行                              |
| Web、MCP 和多模态工具       | 方舟侧执行                                                | 方舟侧执行                                                     |
| 自定义工具                  | 业务应用执行                                              | 业务应用执行                                                   |
| Sandbox 生命周期            | 方舟管理                                                  | 企业管理                                                       |
| 企业 Sandbox 的文件与网络   | 不适用                                                    | 企业策略仅约束 Worker 执行的工具                               |
| 依赖包与环境变量            | 通过 Environment 配置                                     | 企业自行管理                                                   |
| Session 资源                | 可以通过 `resources` 挂载 Files、Memory Store 或 TOS 对象 | 不支持通过 `resources` 挂载；输入文件由企业执行面准备          |
| 产物存储                    | 可以通过 `config.tos` 配置                                | 不支持通过 `config.tos` 配置；产物持久化与转存由企业执行面负责 |
| Worker                      | 不需要                                                    | 需要部署                                                       |
| 工具调用结果                | 进入方舟控制面                                            | 进入方舟控制面                                                 |
| 运维责任                    | 方舟为主                                                  | 企业负责执行面                                                 |

## 工作原理

方舟控制面与企业执行面的协作流程如下：

1. 业务应用通过 Session API 创建 Session 并发送用户消息。

2. 方舟控制面完成模型推理，生成工具调用并写入 Work Queue。

3. 企业 Worker 轮询 Environment 的 Work Queue，领取 Work Item。

4. 主 Agent 调用 `bash`、`read`、`write`、`edit`、`glob` 或 `grep` 时，Worker 在企业 Sandbox 中执行并回传结果。

5. 主 Agent 调用 Web、MCP 或多模态工具时，方舟完成执行；Agent 调用自定义工具时，业务应用完成执行。

6. 工具结果进入方舟控制面，驱动下一轮推理。

7. 任务结束后，Worker 清理执行环境，继续轮询下一个 Work Item。

   > **说明**

   > 工具调用和工具结果会经过方舟控制面，Agent 编排和模型推理仍在方舟侧完成。自托管只改变主 Agent 的 Bash 和文件工具的执行位置，不改变 Web、MCP、多模态和自定义工具的执行方。详情请参见 [自托管环境安全说明](https://ark.volcengine.com/region:cn-beijing/docs/self-hosted-environment-security) 。

## 核心对象

| 对象            | 说明                                                                                                           |
| --------------- | -------------------------------------------------------------------------------------------------------------- |
| **Environment** | Agent 运行时配置，`type` 为 `self_hosted` 时表示自托管环境。定义执行位置，不包含依赖包、环境变量和网络策略配置 |
| **Worker**      | 企业部署的进程，负责轮询 Work Queue、维持心跳，并执行主 Agent 的 Bash 和文件工具                               |
| **Work Item**   | 方舟为每个需要工具执行的 Session 生成的任务项，包含 Session 执行所需信息                                       |
| **Session**     | 在 Environment 中运行的 Agent 实例，用于执行具体任务。Work ID 与 Session ID 一致                               |
| **Events**      | 应用与 Agent 之间交换的原子消息，涵盖用户消息、工具调用、工具结果与状态更新                                    |

## 一次任务如何运行

一次自托管任务由业务应用、方舟控制面和企业 Worker 共同完成。业务应用负责发起任务和执行自定义工具，方舟负责模型推理、Agent 编排与任务调度，Worker 负责在企业 Sandbox 中执行主 Agent 的 Bash 和文件工具。

业务应用发起任务后，方舟生成 Work Item。Worker 领取 Work Item 并通过 ACK 完成认领。各执行方随后处理工具调用，并将结果回传方舟。Agent 根据结果继续推理或结束任务。

1. **业务应用发起任务**：业务应用调用 [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api) 接口，创建绑定自托管 Environment 的 Session。随后调用 [发送会话事件](https://ark.volcengine.com/region:cn-beijing/docs/send-event-api) 接口，发送 `user.message` 事件。方舟收到事件后，开始本轮 Agent 编排与模型推理。

2. **方舟生成待执行的 Work**：方舟控制面为当前 Session 生成 Work Item，并将其写入该 Environment 的 Work Queue。Work Item 用于把 Session 的执行任务交给企业 Worker。

3. **Worker 领取并认领 Work**：Worker 调用 [长轮询拉取待执行 Work](https://ark.volcengine.com/region:cn-beijing/docs/poll-work-api) 接口，从 Work Queue 领取 Work Item。随后调用 [认领 Work](https://ark.volcengine.com/region:cn-beijing/docs/acknowledge-work-api) 接口（ACK），确认由当前 Worker 执行。ACK 成功后，Worker 调用 [流式获取会话事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api) 接口订阅对应的 Session Events，并调用 [续租 Work](https://ark.volcengine.com/region:cn-beijing/docs/record-work-heartbeat-api) 接口发送心跳（Heartbeat），保持 Work 租约有效。

4. **各执行方处理工具调用**：主 Agent 调用 `bash`、`read`、`write`、`edit`、`glob` 或 `grep` 时，Worker 在企业 Sandbox 中执行；调用 Web、MCP 或多模态工具时，由方舟执行；调用自定义工具时，由业务应用执行。

5. **工具结果驱动下一轮推理**：各执行方将工具结果回传给方舟。方舟把结果交给主 Agent，继续模型推理。后续如果产生新的工具调用，各执行方继续按上一步的边界处理。

6. **任务结束并清理执行环境**：上述过程持续到 Session 进入 `idle` 或终态。Worker 随后完成 Work Item，清理本次任务使用的企业 Sandbox，并继续轮询下一个 Work Item。

## 数据与责任边界

自托管环境只改变部分工具的执行位置，模型推理和事件处理仍在方舟控制面。以下是关键数据流向：

| 数据         | 是否进入方舟控制面 | 是否留在企业环境 | 说明                                                               |
| ------------ | ------------------ | ---------------- | ------------------------------------------------------------------ |
| 用户消息     | 是                 | 可选保留         | 业务应用发送的消息会持久化在方舟事件流中                           |
| 工具调用参数 | 是                 | 部分             | Worker 只接收主 Agent 的 Bash 和文件工具调用                       |
| 工具结果     | 是                 | 可保留           | 企业 Worker、业务应用或方舟返回的结果会驱动下一轮推理              |
| 企业文件原件 | 默认不上传         | 是               | 文件读取结果可能包含文件内容，回传前应按数据策略过滤               |
| 命令执行进程 | 否                 | 是               | Bash 等命令由企业主机执行                                          |
| 网络请求     | 取决于工具类型     | 按工具类型决定   | Bash 发起的请求由企业控制；Web、MCP 和多模态工具的请求由方舟侧发起 |

> **说明**

> 自托管不等于所有业务数据均留在企业环境。工具调用和工具结果会经过方舟控制面；Web、MCP 和多模态工具也由方舟侧执行。需要限制数据出域时，关闭不符合数据边界要求的工具，并在 Worker 或业务应用侧过滤工具结果中的敏感信息。详情请参见 [自托管环境安全说明](https://ark.volcengine.com/region:cn-beijing/docs/self-hosted-environment-security) 。

## 支持的 Worker 能力

- Ark Runtime SDK（Go、Python、Java），支持出站长轮询（Poll）领取 Work Item

- 常驻 Worker 模式（`EnvironmentWorker`），适用于长期运行的 Worker 主机

- 每 Session 独立 Sandbox 模式（`HandleItem`），适用于 Kubernetes 每 Session 一个 Pod

- 心跳续租（Heartbeat），默认 TTL 300 秒

- **未认领 Work 回收（Reclaim）** ：参数 `reclaim_older_than_ms` 是认领超时阈值，单位为毫秒。Worker 拉取 Work 后超过该时间仍未认领时，其他 Worker 可再次获取该 Work。

  > **说明**

  > 该参数只用于设置未认领 Work 的认领超时阈值。Work 被认领后，不受该参数影响。Worker 心跳中断时，服务端会在租约到期并经过 60 秒宽限期后将 Work 状态更新为 `stopped`，且不会将该 Work 自动分配给其他 Worker。认领该 Work 的原 Worker 使用与 Ack 一致的非空 Worker ID 恢复心跳时，可以将因租约到期停止的 Work 直接恢复为 `active`。

## 管理 Environment 生命周期

如果不再希望新 Session 使用某个自托管 Environment，但仍需保留配置供查询，调用 [归档环境](https://ark.volcengine.com/region:cn-beijing/docs/archive-environment-api)：

```Bash
curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/environments/<ENVIRONMENT_ID>/archive" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

归档只改变方舟侧 Environment 配置的可用性，方舟仍保留配置供查询。企业侧 Worker、Sandbox、文件、日志和产物不会被复制、迁移或备份，归档操作也不会停止 Worker 或清理企业侧资源。

归档后，该 Environment 不能再更新，也不能用于创建新 Session，但已有 Session 会继续使用创建时保存的环境配置，并按原 Worker 协议完成任务。删除该 Environment 前，必须先删除所有关联 Session。

<a id="doc-2664205"></a>

---

## 配置并运行自托管环境

> 来源：[https://docs.volcengine.com/docs/82379/2664205?lang=zh](https://docs.volcengine.com/docs/82379/2664205?lang=zh)

本文介绍如何从零配置自托管环境（Self\-hosted Environment），选择 Go、Python 或 Java SDK 启动 Worker，并完成一次完整的 Session 工具执行。

## 你将完成什么

- 在控制台创建 `self_hosted` 类型的环境

- 为每个 Worker 配置独立的实例 ID

- 为 Worker 配置并安全保存 API Key

- 选择 Go、Python 或 Java SDK，在企业主机启动 Worker

- 创建绑定自托管环境的 Session

- 发送用户消息，让主 Agent 在企业主机执行 Bash 和文件工具

- 验证工具执行结果、Session 终态和 Worker 状态

## 核心概念

| 概念               | 说明                                                                                                                                            |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| **Environment**    | Agent 运行时配置，`type` 为 `self_hosted` 时表示自托管环境                                                                                      |
| **Worker**         | 企业部署的进程，轮询 Work Queue，并在企业 Sandbox 中执行主 Agent 的 `bash`、`read`、`write`、`edit`、`glob` 和 `grep`                           |
| **Work Item**      | 自托管环境中，方舟为需要工具执行的 Session 生成的任务项，Work ID 与 Session ID 一致                                                             |
| **Worker 实例 ID** | 标识认领和执行 Work 的 Worker 实例。Ack 与 Heartbeat 使用同一个非空 ID 时，原 Worker 可以恢复因心跳租约到期而停止的 Work                        |
| **API Key**        | Worker 和业务应用调用方舟接口时使用的鉴权凭证。Worker 使用的 API Key 权限取决于所属账号、项目和凭证策略，不会自动限制为只能访问某个 Environment |

## 工作流程

以下是自托管环境端到端的工作流程：

1. 企业管理员创建自托管 Environment，并为 Worker 准备 API Key。

2. 企业运维人员在企业主机启动 Worker，Worker 开始轮询 Work Queue。

3. 业务应用使用业务 API Key 创建 Session，建立事件流后发送用户消息。

4. 方舟控制面生成 Work Item，Worker 领取并 Ack。

5. 主 Agent 调用 `bash`、`read`、`write`、`edit`、`glob` 或 `grep` 时，Worker 在企业 Sandbox 中执行并回传结果。

6. 主 Agent 调用 Web、MCP 或多模态工具时，方舟完成执行；Agent 调用自定义工具时，业务应用完成执行。

7. 工具结果驱动下一轮推理。

8. 重复步骤 5\-7，直到 Session 进入 `idle` 或终态。

9. Worker 完成 Work Item，继续轮询。

   > **说明**

   > 自托管 Environment 不会把所有工具迁移到 Worker。企业 Sandbox 的文件和网络策略只约束 Worker 执行的六个工具，不约束方舟侧执行的 Web、MCP 和多模态工具。

## 前置条件

开始前，请确认以下条件已满足：

- 已开通 Managed Agents 服务，并已创建 Agent（参见 [快速入门](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-code)）

- 准备一台企业管理的 Linux 主机或隔离容器，具备以下条件：

  - `/bin/bash` 可用

  - `/workspace` 目录可写

  - 已选择一种 Ark Runtime SDK，并按对应仓库 README 准备运行环境：[Go](https://github.com/volcengine/ark-runtime-go) 、 [Python](https://github.com/volcengine/ark-runtime-python) 或 [Java](https://github.com/volcengine/ark-runtime-java)

- Worker 主机能够通过出站 HTTPS 访问方舟 API（`https://ark.cn-beijing.volces.com/api/v3`），无需开放入站端口

- 业务应用所在主机已安装 `curl` 7.76 或更高版本，并已安装 `jq`

- 准备业务 API Key（用于创建 Session，由业务应用持有）

- 准备 Worker 使用的方舟 API Key，由 Worker 主机持有

> **注意**

> 当前没有仅能访问指定 Environment 的独立 Worker 凭证。Worker 使用标准方舟 API Key 访问 Work Queue，实际权限取决于该 API Key 所属账号、项目和凭证策略。不要把 `MA_ENVIRONMENT_ID` 误认为鉴权范围限制。

> 建议为业务应用和 Worker 分配不同的 API Key，并分别保存在 Secret Manager 中。Worker API Key 的权限不会自动限制为单个 Environment。独立凭证便于单独轮换和吊销，但不能替代账号和项目级权限控制。

## 第 1 步：创建自托管环境

在控制台的 [Environments](https://ark.volcengine.com/region:cn-beijing/managed-agents/environments) 页面或使用 API 创建自托管环境。

使用 API 创建环境：

```Bash
export ARK_API_KEY="<BUSINESS_API_KEY>"

ENVIRONMENT_RESPONSE=$(curl --fail-with-body -sS https://ark.cn-beijing.volces.com/api/v3/environments \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "my-self-hosted-env",
    "description": "自托管环境，用于执行企业内部工具",
    "config": {
      "type": "self_hosted"
    }
  }') &&
ENVIRONMENT_ID=$(printf '%s\n' "$ENVIRONMENT_RESPONSE" | jq -er \
  '.id | select(type == "string" and startswith("env-"))') &&
export ENVIRONMENT_ID &&
printf 'Environment ID: %s\n' "$ENVIRONMENT_ID"
```

> **说明**

> 自托管环境的 `config` 必须将 `type` 设为 `self_hosted`。依赖包（`packages`）、环境变量（`env`）和网络策略（`networking`）由企业自行管理，不在 Environment 配置中定义。更新自托管环境时，可以修改名称、描述和元数据，不支持修改运行配置；请求包含 `config.networking` 时返回 HTTP 409 `Conflict`，包含其他不允许的运行配置字段时返回 HTTP 400 `InvalidParameter`。字段规则详情请参见 [更新环境](https://ark.volcengine.com/region:cn-beijing/docs/update-environment-api)。

响应示例：

```Plain Text
{
  "id": "env-yyyyMMddHHmmss-a1b2****e5",
  "type": "environment",
  "name": "my-self-hosted-env",
  "config": {
    "type": "self_hosted"
  },
  "created_at": "2026-08-22T04:00:00Z"
}
```

命令会从响应中读取 `id`，确认它以 `env-` 开头，再写入 `ENVIRONMENT_ID`。如果请求返回 HTTP 4xx/5xx、响应不是合法 JSON，或响应中没有有效 ID，后续命令不会执行。

## 第 2 步：配置 Worker API Key

为 Worker 准备一个可访问当前账号和项目中 Managed Agents 资源的方舟 API Key。API Key 的创建方法，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/docs/manage-api-keys)。

> **注意**

> Worker 使用的是标准方舟 API Key，不是 Environment 专用凭证。不要假设该 Key 只能 Poll 或 Ack 当前 Environment 的 Work Item。应通过独立项目、独立 API Key、Secret Manager 和 Worker 侧网络策略限制风险范围。

在 Worker 主机上，把步骤 1 得到的 `ENVIRONMENT_ID` 写入 `MA_ENVIRONMENT_ID`，再配置 Worker API Key：

```bash
export MA_ENVIRONMENT_ID="<ENVIRONMENT_ID>"
export MA_WORKER_ID="worker-prod-a-01"
export MA_WORKDIR="/workspace"
export ARK_API_KEY="<WORKER_API_KEY>"
# Optional: set ARK_BASE_URL only when overriding the SDK default endpoint.
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
```

将 `ARK_API_KEY` 设置为 Worker 使用的方舟 API Key。SDK 会使用 `MA_ENVIRONMENT_ID` 定位 Work Queue，并在 Ack 和 Heartbeat 请求中使用 `MA_WORKER_ID` 标识当前 Worker。为每个 Worker 实例设置独立且稳定的非空 ID，不要让多个实例共享同一个 ID。

当 Work 因心跳租约到期进入 `stopped` 后，只有认领该 Work 的原 Worker 能携带相同的 `MA_WORKER_ID` 通过 Heartbeat 将其直接恢复为 `active`。该过程不会将 Work 重新排队，也不会转交其他 Worker。未设置 Worker ID，或 Work 因其他原因停止时，不能通过 Heartbeat 恢复。

## 第 3 步：准备 Worker 主机

在企业 Linux 主机上创建工作目录，并选择一种 SDK 安装。各 SDK 的运行环境和安装方式以官方仓库 README 为准：

- [Ark Runtime Go SDK](https://github.com/volcengine/ark-runtime-go)

- [Ark Runtime Python SDK](https://github.com/volcengine/ark-runtime-python)

- [Ark Runtime Java SDK](https://github.com/volcengine/ark-runtime-java)

```bash
mkdir -p /workspace
cd /workspace

cat > /workspace/input.csv <<'CSV'
department,requests,resolved
sales,120,114
support,95,91
operations,80,79
CSV

test -s /workspace/input.csv
```

该固定输入用于步骤 5 的首次工具调用。`test` 返回状态码 `0`，表示文件已创建且内容非空。

**Go**

按照 Go SDK 仓库 README 安装：

```bash
go mod init self-hosted-worker
go get github.com/volcengine/ark-runtime-go@latest
```

> **说明**

> Self\-hosted Worker 从 Ark Runtime Go SDK v0.5.0 开始提供。如果提示 `arkruntime/lib/environments` 包不存在，请升级到最新稳定版。

**Python**

按照 Python SDK 仓库 README 安装：

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install --upgrade arkruntime
```

> **说明**

> Self\-hosted Worker 从 Ark Runtime Python SDK 0.5.0 开始提供。如果提示 `No module named 'arkruntime.selfhosted'`，请升级到最新稳定版。

**Java**

按照 Java SDK 仓库 README，在 Maven 项目的 `pom.xml` 中添加依赖：

```xml
<dependency>
  <groupId>com.volcengine</groupId>
  <artifactId>ark-runtime</artifactId>
  <version>VERSION</version>
</dependency>
```

> **说明**

> 从 [Maven Central](https://central.sonatype.com/artifact/com.volcengine/ark-runtime) 获取最新稳定版本，并将 `VERSION` 替换为该版本号。Self\-hosted Worker 从 Ark Runtime Java SDK 0.5.0 开始提供；如果提示 `package com.volcengine.ark.runtime.selfhosted does not exist`，请确认版本不低于 0.5.0。

检查以下条件：

- `/bin/bash` 可用且 Worker 进程有执行权限

- `/workspace` 目录可读写

- 出站 HTTPS 可达 `https://ark.cn-beijing.volces.com/api/v3`

- 准备 Agent 需要访问的企业文件或内部服务

## 第 4 步：启动常驻 Worker

使用 SDK 启动 `EnvironmentWorker`。以下示例会持续 Poll Work Queue，领取 Work Item 后在 `MA_WORKDIR` 下为每个 Session 创建独立工作目录。

**Go**

创建 `main.go`：

```go
package main

import (
    "context"
    "log"
    "os"
    "os/signal"
    "syscall"

    "github.com/volcengine/ark-runtime-go/arkruntime"
    "github.com/volcengine/ark-runtime-go/arkruntime/lib/environments"
)

func main() {
    apiKey := os.Getenv("ARK_API_KEY")
    baseURL := os.Getenv("ARK_BASE_URL")
    envID := os.Getenv("MA_ENVIRONMENT_ID")
    workdir := os.Getenv("MA_WORKDIR")
    if apiKey == "" || envID == "" {
        log.Fatal("ARK_API_KEY and MA_ENVIRONMENT_ID are required")
    }
    if workdir == "" {
        workdir = "/workspace"
    }

    clientOptions := make([]arkruntime.ConfigOption, 0, 1)
    if baseURL != "" {
        clientOptions = append(clientOptions, arkruntime.WithBaseUrl(baseURL))
    }
    client := arkruntime.NewClientWithApiKey(apiKey, clientOptions...)
    worker := environments.NewEnvironmentWorkerForClient(client, environments.EnvironmentWorkerOptions{
        EnvironmentID: envID,
        WorkerID:      os.Getenv("MA_WORKER_ID"),
        Workdir:       workdir,
    })

    log.Printf("worker starting for environment %s", envID)
    ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
    defer stop()
    if err := worker.Run(ctx); err != nil {
        log.Fatalf("worker exited with error: %v", err)
    }
}
```

**Python**

创建 `worker.py`：

```python
import os
import signal
import sys

from arkruntime import Ark
from arkruntime.selfhosted import ClientAPI, EnvironmentWorker, EnvironmentWorkerOptions


def required_env(name):
    value = os.environ.get(name, "")
    if not value:
        raise RuntimeError(f"{name} is required")
    return value


client_options = {"api_key": required_env("ARK_API_KEY")}
if os.environ.get("ARK_BASE_URL"):
    client_options["base_url"] = os.environ["ARK_BASE_URL"]

client = Ark(**client_options)

worker = EnvironmentWorker(
    ClientAPI(client),
    EnvironmentWorkerOptions(
        environment_id=required_env("MA_ENVIRONMENT_ID"),
        worker_id=os.environ.get("MA_WORKER_ID", ""),
        workdir=os.environ.get("MA_WORKDIR", "/workspace"),
    ),
)

print(f"worker starting for environment {os.environ['MA_ENVIRONMENT_ID']}", file=sys.stderr)
for sig in (signal.SIGINT, signal.SIGTERM):
    signal.signal(sig, lambda _signum, _frame: worker.close())

try:
    worker.run()
finally:
    worker.close()
    client.close()
```

**Java**

在 Maven 项目的 `src/main/java/` 目录下创建 `SelfHostedWorkerExample.java`：

```java
import com.volcengine.ark.runtime.selfhosted.EnvironmentWorker;
import com.volcengine.ark.runtime.selfhosted.SelfHostedClient;

public class SelfHostedWorkerExample {
    public static void main(String[] args) {
        String environmentId = requiredEnv("MA_ENVIRONMENT_ID");
        String workerId = System.getenv("MA_WORKER_ID");
        String workdir = envOrDefault("MA_WORKDIR", "/workspace");

        SelfHostedClient.Builder clientBuilder = new SelfHostedClient.Builder()
                .apiKey(requiredEnv("ARK_API_KEY"));
        String baseUrl = System.getenv("ARK_BASE_URL");
        if (baseUrl != null && !baseUrl.isEmpty()) {
            clientBuilder.baseUrl(baseUrl);
        }

        SelfHostedClient client = clientBuilder.build();

        EnvironmentWorker worker = new EnvironmentWorker(
                client,
                new EnvironmentWorker.Options()
                        .environmentId(environmentId)
                        .workerId(workerId)
                        .workdir(workdir));

        System.out.printf("worker starting for environment %s%n", environmentId);
        Runtime.getRuntime().addShutdownHook(new Thread(worker::close, "ark-self-hosted-worker-shutdown"));
        try {
            worker.run();
        } finally {
            worker.close();
        }
    }

    private static String requiredEnv(String name) {
        String value = System.getenv(name);
        if (value == null || value.isEmpty()) {
            throw new IllegalArgumentException(name + " is required");
        }
        return value;
    }

    private static String envOrDefault(String name, String defaultValue) {
        String value = System.getenv(name);
        return value == null || value.isEmpty() ? defaultValue : value;
    }
}
```

启动 Worker：

**Go**

```bash
go mod tidy
go run main.go
```

**Python**

```bash
python worker.py
```

**Java**

```bash
mvn -q exec:java -Dexec.mainClass=SelfHostedWorkerExample
```

期望日志输出：

```Plain Text
worker starting for environment env-yyyyMMddHHmmss-a1b2****e5
polling work queue...
```

`EnvironmentWorker` 会持续 Poll Work Queue，队列为空时保持等待，不产生 Session。回到控制台 Environment 详情页，Worker 连接状态应显示为"在线"。

> **说明**

> 如果 Worker 仍显示"未连接"，优先检查：

- > `MA_ENVIRONMENT_ID` 是否正确

- > Worker 主机上的 `ARK_API_KEY` 是否为当前账号和项目下有效的方舟 API Key

- > 如设置了 `ARK_BASE_URL`，确认地址与当前方舟地域一致

- > Worker 主机系统时间是否准确（偏差过大导致签名失败）

- > 出站 HTTPS 是否可达 `https://ark.cn-beijing.volces.com/api/v3`

## 第 5 步：创建 Session，建立事件流并发送任务

### 5.1 创建 Session

回到步骤 1 使用的业务应用终端，用业务 API Key 创建 Session。不要在生产环境复用 Worker API Key：

```Bash
export ARK_API_KEY="<BUSINESS_API_KEY>"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
export AGENT_ID="<AGENT_ID>"

: "${ENVIRONMENT_ID:?Run step 1 to create an Environment first}" &&
: "${AGENT_ID:?Set AGENT_ID to an existing Agent ID}" &&
SESSION_RESPONSE=$(curl --fail-with-body -sS https://ark.cn-beijing.volces.com/api/v3/sessions \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$(jq -n \
    --arg agent "$AGENT_ID" \
    --arg environment_id "$ENVIRONMENT_ID" \
    '{agent: $agent, environment_id: $environment_id}')") &&
SESSION_ID=$(printf '%s\n' "$SESSION_RESPONSE" | jq -er \
  '.id | select(type == "string" and startswith("sesn-"))') &&
export SESSION_ID &&
printf 'Session ID: %s\n' "$SESSION_ID"
```

将 `<AGENT_ID>` 替换为已创建的 Agent ID。命令直接使用步骤 1 保存的 `ENVIRONMENT_ID`，并把 Session ID 写入 `SESSION_ID`。请求失败或响应中没有有效 ID 时，后续命令不会执行。

响应示例：

```Plain Text
{
  "id": "sesn-yyyyMMddHHmmss-a1b2****e5",
  "status": "idle",
  "environment_id": "env-yyyyMMddHHmmss-a1b2****e5"
}
```

### 5.2 订阅 Session 事件流

在另一个终端中，通过 [流式获取会话事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api) 建立 SSE 连接：

```Bash
curl -N "https://ark.cn-beijing.volces.com/api/v3/sessions/$SESSION_ID/events/stream" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Accept: text/event-stream"
```

等待服务端返回 `: ready` 后，再发送用户消息。SSE 只推送连接建立后产生的事件；如果先发送消息，业务应用会遗漏已产生的事件。

### 5.3 发送首个事件启动 Agent

仅创建 Session 不会触发任务。通过 [发送会话事件](https://ark.volcengine.com/region:cn-beijing/docs/send-event-api) 提交第一条 `user.message` 事件后，方舟才会生成 Work Item 并将其写入自托管 Environment 的 Work Queue：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [{
      "type": "user.message",
      "content": [{
        "type": "text",
        "text": "读取 /workspace/input.csv，生成汇总报告并写入 /workspace/output.md"
      }]
    }]
  }'
```

> **说明**

> 发送消息后，Session 从 `idle` 进入 `running`，方舟为本轮执行生成 Work Item 并写入 Environment 的 Work Queue。业务应用不直接创建 Work Item，也不调用 Work API。

## 第 6 步：验证执行结果

### 6.1 Worker 侧

Worker 日志中应看到以下关键事件：

```text
work claimed: work_id=sesn-yyyyMMddHHmmss-a1b2****e5
session started: session_id=sesn-yyyyMMddHHmmss-a1b2****e5
tool call: bash, command=cat /workspace/input.csv
tool call: write, path=/workspace/output.md
session completed: session_id=sesn-yyyyMMddHHmmss-a1b2****e5
work completed: work_id=sesn-yyyyMMddHHmmss-a1b2****e5
```

确认 `/workspace/output.md` 已生成，内容符合预期。

### 6.2 业务应用侧

在步骤 5.2 建立的 SSE 连接中，确认收到以下事件：

```text
user.message          读取 /workspace/input.csv，生成汇总报告
agent.tool_use        bash: cat /workspace/input.csv
agent.tool_result     (bash 执行结果)
agent.tool_use        write: /workspace/output.md
agent.tool_result     (write 执行结果)
agent.message         已完成，汇总报告保存至 /workspace/output.md
session.status_idle
```

### 6.3 控制台侧

在 Environment 详情页确认：

| 页面       | 预期结果                                                                                                                                                                               |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 概览       | Worker 在线，执行期间 `running` 数量增加，结束后回落                                                                                                                                   |
| Work Items | 可按 Session ID 找到本轮 Work Item。正常完成时，状态依次变为 `queued`、`starting`、`active` 和 `stopped`；原 Worker 恢复因租约到期而停止的 Work 时，状态从 `stopped` 直接变为 `active` |

## 生产部署方式

### 常驻 Worker

适用于 VM、独立容器或已有隔离节点直接执行。`EnvironmentWorker.run()` / `EnvironmentWorker.Run()` 管理完整生命周期：Poll、Ack、Heartbeat、企业侧工具执行、结果回传和 Work Complete。

需要扩容时，优先启动多个 Worker 进程或 Pod，并为每个实例设置独立的 `MA_WORKER_ID`。不要让多个 Worker 共享同一个 Session 工作目录。

### 每 Session 独立 Sandbox

适用于 Kubernetes 每 Session 一个 Pod。Poller 负责领取 Work Item 并创建 Pod，Pod 内调用 SDK 的 `HandleItem` / `handle_item` 负责该 Work Item 的完整生命周期。

```go
poller := environments.NewWorkPollerForClient(ctx, client, environments.WorkPollerOptions{
    EnvironmentID: envID,
})

for poller.Next() {
    work := poller.Current()
    workID := getWorkID(work)
    workerID := "worker-" + workID
    createPod(work, map[string]string{
        "MA_WORK_ID":        workID,
        "MA_ENVIRONMENT_ID": envID,
        "MA_SESSION_ID":     workID,
        "MA_WORKER_ID":      workerID,
    })
}

workerID := os.Getenv("MA_WORKER_ID")
if workerID == "" {
    log.Fatal("MA_WORKER_ID is required")
}

worker := environments.NewEnvironmentWorkerForClient(client, environments.EnvironmentWorkerOptions{
    WorkerID: workerID,
    Workdir:  "/workspace",
})
worker.HandleItem(ctx, environments.HandleItemOptions{
    WorkID:        os.Getenv("MA_WORK_ID"),
    EnvironmentID: os.Getenv("MA_ENVIRONMENT_ID"),
    SessionID:     os.Getenv("MA_SESSION_ID"),
})
```

Poller 在创建 Pod 前从 Work Item 中读取 Work ID，生成 `MA_WORKER_ID`，并随 `MA_WORK_ID`、`MA_ENVIRONMENT_ID` 和 `MA_SESSION_ID` 一起注入 Pod。Pod 进程启动时必须校验 `MA_WORKER_ID` 非空，并把它传给 `EnvironmentWorker`。同一个 Work 的 Pod 进程重启或 Pod 重建时，继续使用原来的 `MA_WORKER_ID`；只有新的 Work 才生成新的 Worker ID。这样 Ack、Heartbeat 和租约恢复会落在同一个 Worker 身份上。

> **注意**

> Worker 使用的 API Key 应通过 Kubernetes Secret、Secret Manager 或等价机制挂载，不能明文写入 Pod Spec、镜像、工作目录或日志。Worker 在执行 `bash` 等 Agent 工具前，应清除包含凭证的环境变量。

## 运行与排障

| 现象                | 检查项                                                   | 处理方式                                                                                                                                                                      |
| ------------------- | -------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Worker 未连接       | API Key、Environment ID、网络                            | 检查 Worker 主机上的 `ARK_API_KEY` 是否有效且能访问当前账号和项目，确认出站 HTTPS 可达                                                                                        |
| Work 长时间排队     | Worker 在线状态、Worker 实例数量                         | 确认 Worker 在线，必要时增加 Worker 实例                                                                                                                                      |
| Heartbeat 返回 412  | `MA_WORKER_ID`、`expected_last_heartbeat`、Work 最新状态 | 确认 Ack 与 Heartbeat 使用同一个 Worker ID，并使用上一次响应中的 `last_heartbeat` 继续续租                                                                                    |
| Work 因租约到期停止 | `stop_reason`、`MA_WORKER_ID`、`lease_extended`          | 原 Worker 使用相同 ID 恢复心跳；响应为 `active` 且 `lease_extended=true` 时继续执行，否则停止当前任务并释放资源                                                               |
| 工具重复执行        | Worker 执行账本、工作目录是否持久化                      | 检查相同 Tool Call ID 是否直接复用已有结果。服务端对 Tool Result 的幂等处理只作用于结果回传，不能阻止 Worker 再次执行本地工具。执行状态无法确认时，不要自动重试有副作用的操作 |
| Session 无结果      | Work 与 Session Events 分别检查                          | 确认 Work 已被领取且处于 `active`，同时检查 Events 是否有错误事件                                                                                                             |

## 清理资源

确认产物已转存后，按依赖顺序清理：

```Bash
# 1. 停止 Worker（Ctrl+C 或 kill）
# 2. 确认没有运行中的 Work
# 3. 删除测试 Session
: "${SESSION_ID:?Run step 5.1 to create a Session first}" &&
: "${ENVIRONMENT_ID:?Run step 1 to create an Environment first}" &&
curl --fail-with-body -sS -X DELETE "https://ark.cn-beijing.volces.com/api/v3/sessions/$SESSION_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" &&
# 4. 删除测试 Environment
curl --fail-with-body -sS -X DELETE "https://ark.cn-beijing.volces.com/api/v3/environments/$ENVIRONMENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

> **注意**

> 只删除本次创建、且记录了精确 ID 的资源。切勿按名称模糊匹配批量删除：企业账号下资源可能被多人共享，误删不可恢复。

<a id="doc-2664206"></a>

---

## 自托管环境安全说明

> 来源：[https://docs.volcengine.com/docs/82379/2664206?lang=zh](https://docs.volcengine.com/docs/82379/2664206?lang=zh)

本文介绍自托管环境（Self\-hosted Environment）的安全责任模型、数据边界和最佳实践，帮助企业安全、平台和运维人员完成部署前安全评审。

## 安全责任模型

自托管环境采用**共享责任模型**：方舟负责控制面安全，企业负责执行面安全。

| 范围                  | 方舟责任                                          | 企业责任                                           |
| --------------------- | ------------------------------------------------- | -------------------------------------------------- |
| 模型推理与 Agent 编排 | 提供平台能力，保障推理链路安全                    | 配置和使用                                         |
| Work Queue 与事件流   | 服务端鉴权、传输加密、持久化                      | 安全保存凭证                                       |
| Worker 与 Sandbox     | 不负责企业侧运行环境                              | 部署、隔离、监控和运维                             |
| 企业网络与内部系统    | 不管理                                            | 配置访问权限，实施最小权限                         |
| 企业侧工具            | 下发主 Agent 的 Bash 和文件工具调用，接收执行结果 | 在 Worker 侧限制文件、命令、进程和网络权限         |
| 方舟侧工具            | 执行 Web、MCP 和多模态工具                        | 按数据边界要求选择和配置工具                       |
| 自定义工具            | 提供调用和结果事件                                | 在业务应用侧执行并限制实际权限                     |
| 凭证管理              | 校验调用方提供的方舟 API Key                      | 为业务应用和 Worker 分配、保存、轮换和吊销 API Key |

## 信任边界

自托管环境的信任边界位于方舟控制面与企业执行面之间：

- **方舟控制面**：托管模型推理、Agent 编排、Session 管理和事件流。Tool Call 和 Tool Result 会经过控制面。

- **企业 Worker**：部署在企业基础设施，轮询 Work Queue，并在企业 Sandbox 中执行主 Agent 的 `bash`、`read`、`write`、`edit`、`glob` 和 `grep`。

- **企业 Sandbox**：每个 Session 应使用独立的执行环境（容器、VM 或物理机上的隔离目录）。

- **方舟侧工具**：Web、MCP 和多模态工具由方舟侧执行，不受企业 Sandbox 的文件和网络策略约束。

> **说明**

> 自托管不等于所有业务数据均留在企业环境。工具调用和工具结果会经过方舟控制面；Web、MCP 和多模态工具也由方舟侧执行。需要限制数据出域时，关闭不符合数据边界要求的工具，并在 Worker 或业务应用侧过滤工具结果中的敏感信息。

## 数据如何流动

| 数据               | 是否进入方舟控制面 | 是否留在企业环境       | 说明                                                                   |
| ------------------ | ------------------ | ---------------------- | ---------------------------------------------------------------------- |
| 用户消息           | 是                 | 可选保留               | 业务应用发送的消息会持久化在方舟事件流中                               |
| 企业侧工具调用参数 | 是                 | Worker 接收            | Worker 只接收主 Agent 的 Bash 和文件工具调用                           |
| 方舟侧工具调用参数 | 是                 | 默认不进入企业 Sandbox | Web、MCP 和多模态工具由方舟侧执行                                      |
| 工具结果           | 是                 | 可保留                 | 企业 Worker、业务应用或方舟返回的结果会驱动下一轮推理                  |
| 企业文件内容       | 默认不上传         | 是                     | 文件读写在企业 Sandbox 本地完成                                        |
| 命令执行进程       | 否                 | 是                     | Bash 等命令由企业主机执行                                              |
| 网络请求           | 取决于工具类型     | 按工具类型决定         | Bash 发起的请求受企业策略约束；Web、MCP 和多模态工具的请求由方舟侧发起 |

## 凭证安全

### 凭证分离

业务应用和 Worker 当前都使用标准方舟 API Key。为缩小单个凭证的暴露面，建议分别分配独立 API Key：

| 凭证类型         | 用途                             | 持有者      | 权限范围                                                                |
| ---------------- | -------------------------------- | ----------- | ----------------------------------------------------------------------- |
| 业务应用 API Key | 创建 Session、发送消息、订阅事件 | 业务应用    | 取决于 API Key 所属账号、项目和凭证策略                                 |
| Worker API Key   | 轮询和处理 Work Item             | Worker 主机 | 取决于 API Key 所属账号、项目和凭证策略，不会自动限制为单个 Environment |

> **注意**

> Worker API Key 不是 Environment 专用凭证。`MA_ENVIRONMENT_ID` 只用于定位 Work Queue，不会缩小 API Key 的授权范围。API Key 泄露后，攻击者可能访问该凭证有权操作的其他方舟资源。不要把任何 API Key 放入 Agent 工作目录、工具进程环境或日志。

### 凭证保存

- 将业务应用和 Worker 使用的 API Key 分别保存到企业 Secret Manager（如 Kubernetes Secret、HashiCorp Vault 或等效服务）

- 不将 API Key 写入代码仓库、Docker 镜像、启动脚本正文、`/workspace` 目录或日志文件

- 为不同部署环境或 Worker 集群分配独立 API Key，便于单独轮换、吊销和审计

- 日志中只保留凭证尾号（如 `...a1b2`），不输出完整凭证

### 凭证轮换与吊销

- 按企业凭证策略定期轮换 Worker API Key

- 凭证泄露或人员离职时，立即吊销已有 API Key 并生成新 Key

- 轮换时先使用新 API Key 启动 Worker，确认在线后再吊销旧 Key 并停止旧 Worker

## Sandbox 隔离

每个 Session 应使用独立的执行环境，防止跨 Session 数据泄露和权限越界。

### 基本要求

- 每个 Session 使用独立的工作目录或 Sandbox

- 使用非 root 用户运行 Worker 和 Agent 工具

- 限制 CPU、内存、进程数和执行时间

- **不挂载以下目录到 Sandbox**：

  - Docker Socket（`/var/run/docker.sock`）

  - 宿主机根目录（`/`）

  - 凭证目录（如 `/etc/ark/`、`~/.aws/`）

  - 其他 Session 的工作目录

### 常驻 Worker 模式

如果使用常驻 Worker（`EnvironmentWorker`），确保 Worker 的根工作目录只用于 Agent 执行，并让 SDK 为每个 Session 创建独立子目录。需要扩容时，优先启动多个 Worker 进程或 Pod，并为每个实例设置独立的 `MA_WORKER_ID`。

不要让多个 Worker 共享同一个 Session 工作目录，也不要把凭证目录、宿主机系统目录或其他业务目录作为 Worker 工作目录。

### 每 Session 独立 Sandbox 模式

推荐使用 Kubernetes 每 Session 一个 Pod，每个 Pod 拥有独立的文件系统、网络命名空间和资源限制。

## 文件系统安全

Agent 通过 Bash 和文件工具访问企业文件系统，必须限制其可访问范围：

- 限制 Agent 可读写的根目录（如 `/workspace`），禁止访问 `/etc`、`/proc`、`/sys` 等系统目录

- **防止路径穿越**：校验文件路径不包含 `..` 或符号链接逃逸

- 限制文件类型和数量，防止 Agent 写入大量文件耗尽磁盘

- 自定义文件工具应重复执行路径校验，确保路径在允许范围内

- 任务结束后清理 Session 的临时数据

## 网络安全

自托管 Worker 仅需主动出站访问方舟 API，无需开放入站端口：

- Worker 主机只需出站 HTTPS 访问 `https://ark.cn-beijing.volces.com/api/v3`

- 如果主 Agent 需要通过 Bash 访问企业内网服务，配置最小权限的域名或地址白名单

- 防止 Bash 通过代理或隧道访问未授权网络

- 不把数据库管理凭证直接暴露给 Agent 的工具调用

> **说明**

> 企业网络策略只约束 Worker 和 Sandbox 发起的请求。`web_fetch`、`web_search`、MCP 和多模态工具由方舟侧执行，不会使用企业 Sandbox 的网络出口。评审数据出域风险时，需要单独检查这些工具的输入、凭据和结果。

## 工具执行安全

Worker 在企业侧执行主 Agent 的 `bash`、`read`、`write`、`edit`、`glob` 和 `grep`，建议实施以下控制：

- 校验工具名称和输入参数 Schema，拒绝未定义的 Tool Call

- 对高风险工具（如数据库写入、生产环境部署）增加人工审批或二次确认

- Worker 按 Tool Call ID 持久化执行状态和结果；重复收到同一调用时直接复用结果，不再次执行工具

- 区分只读操作与写操作，对写操作实施更严格的权限控制

- **限制 Shell 命令**：禁止 `sudo`、`chmod 777`、`rm -rf /` 等危险命令

- 清除包含凭证的环境变量后再执行 Agent 工具

> **说明**

- > **服务端幂等边界**：服务端对 Tool Result 的幂等处理只作用于结果回传，不能阻止 Worker 再次执行本地工具。Worker 要在执行前保存 Tool Call ID 和“执行中”状态，执行完成后保存结果；收到重复调用时，直接复用已有结果。

- > **执行状态未知**：如果 Worker 在工具已经执行、结果尚未保存时退出，恢复后无法确认发送邮件、写入数据库等副作用是否已经发生。不要自动重试这类调用，应把状态标记为未知，交由业务侧核对。

- > **执行账本持久化**：执行账本要放在 Worker 重启后仍能读取的存储中。Go SDK 的 `EnvironmentWorker` 会把账本写入 Worker 工作目录，因此该目录也要持久化。使用其他 SDK 或自定义 Worker 时，先确认当前版本是否提供等价机制；如果没有，需要自行实现。

## 日志与审计

### 建议记录

- Worker 启动、停止、异常退出

- Work Item 的 Poll、Ack、Heartbeat、Complete

- Tool Call 的名称、参数、执行时间和结果状态

- 鉴权失败事件

- 凭证轮换和吊销操作

日志中应关联以下标识，便于跨系统追踪：

- **`session_id`**：Session 标识

- **`work_id`**：Work Item 标识（与 Session ID 一致）

- **`environment_id`**：Environment 标识

- **`request_id`**：方舟 API 请求标识

### 禁止记录

- 完整凭证内容（只记录尾号）

- 用户消息的完整文本（如包含敏感信息）

- Tool Result 中的敏感数据（如数据库查询结果、内部 API 响应）

## Worker 失联与 Work 回收

### Heartbeat 机制

Worker 通过 Heartbeat 维持已认领 Work Item 的租约。默认 TTL 为 300 秒，Worker 应在 TTL 过期前续租。心跳中断时，Work 会在最近一次成功心跳的租约到期并经过 60 秒宽限期后进入 `stopped`。

服务端不会将已认领的 Work 自动分配给其他 Worker。若 Work 因租约到期停止，认领该 Work 的原 Worker 可以在 Ack 和 Heartbeat 请求中使用同一个非空 `Ark-Worker-ID`，通过后续 Heartbeat 将 Work 直接恢复为 `active`。该过程不会重新排队。匿名 Worker、其他 Worker，以及因其他原因停止的 Work 不能通过 Heartbeat 恢复。

### 回收未认领 Work

`reclaim_older_than_ms` 是 Work 的认领超时阈值，单位为毫秒。调用 Poll 接口时，使用该参数设置 Work 被拉取后等待认领的时间。Worker 需要在该时间内调用认领 Work 接口；超时仍未认领时，该 Work 保持 `queued`，其他 Worker 可以再次获取。

> **说明**

> 已认领的 Work 不受 `reclaim_older_than_ms` 影响。Worker 心跳中断后，服务端不会根据该参数将 Work 分配给其他 Worker。Worker 应检查每次 Heartbeat 响应中的 `state` 和 `lease_extended`；仅当响应为 `active` 且 `lease_extended` 为 `true` 时继续执行，否则立即停止并释放本地资源。

### 迟到 Tool Result

Work Item 进入 `stopped` 状态后，发送新的 Tool Result 会使 Work Item 重新进入 `queued` 状态，并继续驱动 Session。该行为由新的 Session 事件触发，不属于 Reclaim，也不是 Worker 失联后的自动接管。Session 进入 `terminated` 状态后不再接受 Tool Result，请求返回 403 `OperationDenied.SessionTerminated`。

## 上线前安全检查

部署自托管环境前，对照下表确认安全控制，并根据原因评估不满足项的风险。

| 检查项                                           | 原因                                                                                 |
| ------------------------------------------------ | ------------------------------------------------------------------------------------ |
| 业务应用与 Worker 分别使用独立 API Key           | 支持独立轮换、吊销和审计，避免 Worker 凭据变更同时影响业务应用。                     |
| 将 Worker API Key 的账号和项目权限纳入安全评审   | `MA_ENVIRONMENT_ID` 只定位 Work Queue，不会把 API Key 的权限限制到单个 Environment。 |
| 将 API Key 保存在 Secret Manager                 | 防止凭证进入代码仓库、镜像、工作目录或日志。                                         |
| 每个 Session 使用独立的工作目录或 Sandbox        | 防止不同 Session 读取或覆盖彼此的数据。                                              |
| 使用非 root 用户运行 Worker 和 Agent 工具        | 降低工具进程访问宿主机系统资源的风险。                                               |
| 将文件系统访问限制在允许范围内，并校验路径       | 防止路径穿越或符号链接逃逸导致 Agent 访问工作目录之外的文件。                        |
| 为网络访问配置最小权限，且不开放入站端口         | 限制 Agent 访问未授权网络，并减少 Worker 主机的暴露面。                              |
| 评审 Web、MCP 和多模态工具的数据边界             | 这些工具由方舟侧执行，不受企业 Sandbox 的网络和文件策略约束。                        |
| 按工具 Schema 校验名称和输入参数                 | 防止未定义或格式异常的 Tool Call 进入企业执行环境。                                  |
| 为高风险工具增加审批或二次确认                   | 防止 Agent 未经确认执行数据库写入、生产部署等高风险操作。                            |
| 持久化 Worker 执行账本，按 Tool Call ID 复用结果 | Worker 重试或重复收到调用时，不再执行发送消息、写入数据库等有副作用的操作。          |
| 对日志进行脱敏                                   | 防止日志泄露完整凭证、用户消息或 Tool Result 中的敏感数据。                          |
| Worker 收到停止信号后优雅退出并清理资源          | 避免本地任务在 Work 已停止后继续运行，并及时释放进程、文件和网络资源。               |
| 演练 Worker 失联停止和未认领 Work 回收           | 验证异常情况下的 Work 状态与文档描述一致，避免误将已认领 Work 当作可自动接管的任务。 |

## 安全边界

使用自托管环境时，需要明确以下安全边界：

- 方舟控制面不校验企业 Sandbox 的隔离程度，隔离责任完全在企业侧

- 方舟不监控企业 Worker 主机的安全状态（如系统漏洞、异常进程）

- 企业 Sandbox 的文件和网络策略不约束方舟侧执行的 Web、MCP 和多模态工具

- Tool Permission 等待期间，Worker 需持续维持 Heartbeat 等待用户审批

- 不支持企业自定义的审计日志格式和投递目标

<a id="doc-2856954"></a>

---

## 配置沙箱实例

> 来源：[https://docs.volcengine.com/docs/82379/2856954?lang=zh](https://docs.volcengine.com/docs/82379/2856954?lang=zh)

Session 内置沙箱在创建时自动准备，大多数任务这样就够了。但有些场景下你需要对沙箱实例有更多控制，比如每次 Session 启动都要重新装依赖等几分钟，或者跑完的任务环境想留着下次继续用。

**独立沙箱实例**就是解决这个问题的：你创建的沙箱实例，你自己管理它的生命周期，创建、暂停、恢复、销毁，都由你做主。

不同场景的推荐方式如下：

| 场景                                                        | 推荐方式                                                                                                                          | 为什么                                            |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| 任务跑完即弃，不需要保留环境                                | Session 内置沙箱                                                                                                                  | 无需管理，平台自动回收                            |
| 依赖安装耗时，希望后续启动更快                              | 先做 [环境构建](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment#environment-builds)，再创建沙箱实例 | 构建一次，后续秒级启动                            |
| 多个 Session 共用实例文件系统和运行状态，或任务之间保留环境 | 独立沙箱实例                                                                                                                      | 多 Session 绑定同一实例；暂停保留磁盘，恢复继续用 |
| 想查看 CPU、内存、磁盘用量                                  | 独立沙箱实例                                                                                                                      | 查询资源指标                                      |

## 核心概念

### 沙箱实例的来源：环境配置

沙箱实例从**环境配置**创建，创建时通过 `environment_id` 指定来源。环境配置有两种：**自定义环境**（`env-` 开头，你创建的）和**预置环境**（`env_preset_` 开头，平台提供、只读）。

| 来源       | 说明                                                                                                                       |
| ---------- | -------------------------------------------------------------------------------------------------------------------------- |
| 自定义环境 | 你创建的环境配置，可编辑全部配置；创建实例时可覆写环境变量、出网策略、沙箱规格和 TOS 挂载（`config_overrides`）            |
| 预置环境   | 平台提供的只读环境，镜像和依赖固定；创建实例时同样支持 `config_overrides`，控制台只提供沙箱规格、生命周期和 TOS 挂载的选项 |

使用自定义环境时，适合已经调好了规格、网络、依赖和存储的场景，需要先 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。想快速开始、不关心自定义依赖时，直接用预置环境创建实例即可。

创建实例时也可以传 `template_id`，用于兼容已有接入；新增接入建议统一使用 `environment_id`。

### 沙箱实例与 Session 的关系

沙箱实例创建后，MA Session 可以绑定它。绑定后 Agent 在 Session 中执行的命令和工具都跑在这个沙箱实例里。

多个 Session 可以绑定同一个沙箱实例，比如你的开发环境和测试环境共用一套依赖和文件。Session 归档或删除不影响沙箱实例，Session 只是"使用"沙箱实例，不拥有它。

> **说明**

> 空闲计时按"无活跃会话"计算：只要有一个绑定的 Session 还在活跃，沙箱实例就不会因超时暂停。

如果你想让 Session 自动管理沙箱，直接用 Session 内置沙箱即可，不需要先创建沙箱实例再绑定。

### 共用实例的资源边界

多个 Session 绑定同一个沙箱实例时，共用的是实例的文件系统和实例级 TOS 挂载；Skills、Vaults 和 Session 资源仍按 Session 生效。

| 资源                   | 归属                      | 共用实例时的行为                                                                                     |
| ---------------------- | ------------------------- | ---------------------------------------------------------------------------------------------------- |
| 实例文件系统           | 沙箱实例                  | 所有绑定该实例的 Session 读写同一份文件，平台不提供跨 Session 的文件隔离。                           |
| TOS 挂载               | 沙箱实例                  | 创建实例时通过 `config_overrides.mounts` 配置。所有绑定该实例的 Session 都可以访问这些挂载目录。     |
| Skills                 | Session 使用的 Agent 配置 | 每个 Session 按自己的 Agent 配置快照安装 Skills。共用实例不会让 Session 继承其他 Session 的 Skills。 |
| Vaults                 | Session                   | 通过 Session 的 `vault_ids` 绑定。共用实例不会自动共享 Vault 或其中的凭据。                          |
| Files API 文件、Memory | Session                   | 通过 Session `resources` 的 `file`、`memory_store` 类型绑定。绑定实例时不能传入 TOS 类型。           |

> **说明**

- > Skills 在 Session 初始化时安装到沙箱的 `/mnt/skills` 目录。多个 Session 共用实例时，同名 Skill 以最近一次安装的版本为准；不同名的 Skill 可以并存。

- > Vault 仍按 Session 绑定。需要为不同用户隔离凭据时，继续在创建 Session 时传入各自的 `vault_ids`。

- > 绑定实例后，Session 的 `resources` 不能用于 TOS 挂载。TOS 目录统一在创建实例时配置，详见 [配置实例级 TOS 挂载](https://www.volcengine.com/docs/82379/2856954#configure-instance-tos-mounts)。

Skills 的配置方法见 [Skills](https://ark.volcengine.com/region:cn-beijing/docs/skills)，Vault 的配置方法见 [使用 Vaults 认证](https://ark.volcengine.com/region:cn-beijing/docs/use-vaults-authentication)。

## 创建沙箱实例

以下示例使用 `$ARK_API_KEY` 保存 API Key，`https://ark.cn-beijing.volces.com/api/v3` 为服务地址。

预置环境 ID 形如 `env_preset_code-runner`，可在控制台的**预置环境**页签查看。以下示例直接使用预置环境创建沙箱实例：

```Bash
SANDBOX=$(curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{
    "name": "analysis-workspace",
    "environment_id": "env_preset_code-runner",
    "ttl_seconds": 3600
  }')

SANDBOX_ID=$(jq -er '.id' <<<"$SANDBOX")
echo "Sandbox ID: $SANDBOX_ID"
```

创建是异步操作。轮询直到 `status` 为 `ready`：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

如果用自定义环境创建：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{
    "name": "data-pipeline",
    "environment_id": "env-xxxxxxxx",
    "ttl_seconds": 7200,
    "expiration_policy": "pause"
  }'
```

### 选择沙箱运行时（runtime）

创建沙箱实例时可以通过 `runtime` 指定沙箱运行时，省略时默认为 `loop`：

| **runtime**    | 对应智能体类型                     | 说明                               |
| -------------- | ---------------------------------- | ---------------------------------- |
| `loop`（缺省） | 通用 Agent、Seedance Managed Agent | 由平台内置引擎执行的沙箱实例。     |
| `codex`        | Codex Agent                        | 运行 Codex 的沙箱实例。            |
| `dsh`          | DeepSeek Harness Agent             | 运行 DeepSeek Harness 的沙箱实例。 |

绑定独立沙箱实例的 Session，其 Agent 的智能体类型需要与实例的 `runtime` 一致：通用 Agent 与 Seedance Managed Agent 绑定 `loop`，Codex Agent 绑定 `codex`，DeepSeek Harness Agent 绑定 `dsh`。

### 配置实例级 TOS 挂载

需要在多个 Session 之间共享同一批 TOS 数据时，在创建沙箱实例时通过 `config_overrides.mounts` 挂载 TOS 目录。挂载属于实例，所有绑定该实例的 Session 都可以访问。

`config_overrides.mounts` 最多支持 5 条挂载。每条挂载包含以下字段：

| 字段         | 必填 | 说明                                                                                                                           |
| ------------ | ---- | ------------------------------------------------------------------------------------------------------------------------------ |
| `type`       | 否   | 固定为 `tos`，省略时按 `tos` 处理。                                                                                            |
| `mount_id`   | 是   | 挂载 ID，用于区分同一实例的多个挂载。1～64 个字符，支持字母、数字、下划线和连字符，首字符必须是字母或数字。                    |
| `mount_path` | 是   | 容器内的挂载路径，必须是标准的完整目录路径，例如 `/mnt/data`。不能包含 `..`、`//` 或换行等不可见字符，不能与其他挂载路径嵌套。 |
| `bucket`     | 是   | TOS Bucket 名称，需与实例接入地域一致。                                                                                        |
| `prefix`     | 否   | 挂载对象前缀，必须是相对目录。省略时挂载 Bucket 根目录；未以 `/` 结尾时服务端自动补齐。                                        |
| `region`     | 是   | TOS 区域，例如 `cn-beijing`，必须与实例接入地域一致。                                                                          |
| `access`     | 是   | `read_only` 或 `read_write`。只读挂载要求前缀已存在；读写挂载要求有写入权限。                                                  |

> **说明**

- > 实例的客户 TOS 挂载只来自创建时的 `config_overrides.mounts`。省略时，实例没有客户 TOS 挂载。

- > 同一实例内不能重复使用 `mount_id` 或 `mount_path`，也不能配置父子嵌套的挂载路径。

以下示例在创建实例时挂载一个只读 TOS 目录：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{
    "name": "shared-analysis",
    "environment_id": "env_preset_code-runner",
    "ttl_seconds": 7200,
    "config_overrides": {
      "mounts": [
        {
          "mount_id": "dataset",
          "mount_path": "/mnt/data",
          "bucket": "my-bucket",
          "prefix": "datasets/2026/",
          "region": "cn-beijing",
          "access": "read_only"
        }
      ]
    }
  }'
```

创建后，可以通过查询实例详情确认实际生效的挂载配置。绑定到该实例的 Session 可以在 `mount_path` 指定的目录中读取或写入 TOS 对象，具体取决于 `access`。

TOS 在 Managed Agents 中有三种不同用法，按用途选择：

| 能力             | 配置位置                       | 用途                                                                   |
| ---------------- | ------------------------------ | ---------------------------------------------------------------------- |
| 产物存储         | Environment 的 `config.tos`    | Agent 产物注册到 Files API 时写入自有 TOS Bucket。                     |
| Session TOS 资源 | Session `resources[type=tos]`  | 未绑定独立沙箱实例的 Session 挂载 TOS 目录到 `/mnt/session/storage/`。 |
| 实例级 TOS 挂载  | 实例 `config_overrides.mounts` | 独立沙箱实例挂载 TOS 目录，所有绑定该实例的 Session 可访问。           |

产物存储与 TOS 挂载的区别，详见 [配置产物存储](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment#configure-output-storage)。

## 绑定到 Session

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "agent-xxxxxxxx",
    "sandbox": {"sandbox_id": "sbi-xxxxxxxx"}
  }'
```

> **说明**

> 绑定独立沙箱实例时，`sandbox` 与 `environment`、`environment_id` 互斥；同时传入会返回 400 `InvalidParameter`。

> `resources` 中不能包含 TOS 类型。需要在实例中访问 TOS 时，在创建实例时通过 `config_overrides.mounts` 配置。`file` 和 `memory_store` 类型的资源仍可按普通 Session 的方式传入。

> **说明**

> 升级已有 Session 时，`sandbox` 不能与 `resources` 同时传入；升级接口的约束与创建接口不同，具体以升级接口为准。

## 沙箱实例的生命周期

创建沙箱实例后，它的状态会经历几个阶段。理解这些状态有助于判断实例当前能否使用、是否需要干预。

**逻辑状态**（`status`）描述实例在生命周期中的阶段：

- `restoring`：正在从快照恢复。

- `creating`：正在创建新实例。

- `ready`：已就绪，可以执行命令。

- `error`：创建或恢复失败。

- `deleting`：正在删除。

- `deleted`：已删除，不可恢复。

**物理运行状态**（`runtime_status`）描述实例的实时运行情况：

- `initializing`：正在启动。

- `running`：正常运行中。

- `pausing`：正在暂停。

- `paused`：已暂停。只保留磁盘文件，不保留进程和内存，已启动的程序和网络连接在恢复后不会自动续接。

- `resuming`：正在恢复。恢复同一实例 ID 和磁盘文件，重新启动运行服务。

- `failed`：运行异常。

- `deleting`：正在删除。

- `deleted`：已删除。

**到期控制**由两个可配置字段决定：

- **`ttl_seconds`**：沙箱实例无活跃会话后允许的最长空闲时间，单位秒。默认 86400（24 小时）。超时后按 `expiration_policy` 处理。

- **`expiration_policy`**：到期后做什么。`pause`（默认）暂停沙箱实例，保留磁盘；`delete` 删除实例及文件。

> **说明**

> 通过 `template_id` 创建的共享沙箱实例只支持 `pause` 到期策略；需要在到期后删除实例时，使用 `environment_id` 创建实例。

`ttl_seconds` 和 `expires_at` 互斥，要么设置相对空闲时长，要么设置绝对到期时间，只能选一个。删除沙箱实例不可恢复，需要保留状态时先创建快照。

## 管理沙箱实例

### 暂停与恢复

阶段性任务之间的空档期，暂停沙箱实例可以释放运行资源，同时保留磁盘文件。

暂停：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/pause" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{}'
```

恢复：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/resume" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{"ttl_seconds": 3600}'
```

恢复时传入 `ttl_seconds` 重新设置空闲时长，不传则沿用暂停前的值。

暂停只保留磁盘文件，已启动的程序和网络连接在恢复后不会自动续接，需要重新建立连接。

### 调整运行期限

修改 `ttl_seconds`（空闲超时秒数）或 `expiration_policy`（`pause` 暂停 / `delete` 删除），控制沙箱实例什么时候到期、到期后做什么。

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "ttl_seconds": 7200,
    "expiration_policy": "pause"
  }'
```

### 查询资源指标

任务变慢或怀疑资源不够时，查看沙箱实例的资源使用情况。

可查询的字段：`cpu_used_pct`（CPU 使用率百分比）、`cpu_count`（CPU 核数）、`mem_used` / `mem_total` / `mem_cache`（内存使用/总量/缓存）、`disk_used` / `disk_total`（磁盘使用/总量）、`timestamp` / `timestamp_unix`（采样时间）。

批量查询多个实例的最新采样（一次最多 100 个）：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/metrics?ids=sbi-aaaa&ids=sbi-bbbb" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

> **说明**

> `ids` 需要重复传参（如 `?ids=a&ids=b`）；逗号分隔会被当成一个 ID。

查询单个实例的时间序列，观察变化趋势：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID/metrics?start=1763596800&end=1763683200" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

### 删除沙箱实例

```Bash
curl -sS -X DELETE "https://ark.cn-beijing.volces.com/api/v3/sandbox_instances/$SANDBOX_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

仍在释放时返回 202 和实例对象；已释放时返回 204，无响应体。删除不可恢复。

## 快照

花时间调好了依赖和环境，想把这个状态保存下来以后直接复用，快照就是做这个的。它保存沙箱实例的磁盘内容，以后可以从快照创建新的沙箱实例，省去重复配置。

> **注意事项**：快照默认保留 180 天。快照不复制外部 TOS 内容，只冻结挂载声明，恢复时重新授权。暂停时正在运行的程序和网络连接不会保存到快照中，快照只保存磁盘文件。

创建快照：

```Bash
SNAPSHOT=$(curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_snapshots" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{
    "name": "analysis-baseline",
    "sandbox_instance_id": "'"$SANDBOX_ID"'"
  }')

SNAPSHOT_ID=$(jq -er '.id' <<<"$SNAPSHOT")
```

从快照恢复会创建新的沙箱实例，不修改原来的实例：

```Bash
curl -sS "https://ark.cn-beijing.volces.com/api/v3/sandbox_snapshots/$SNAPSHOT_ID/restore" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d '{
    "name": "analysis-restored",
    "ttl_seconds": 3600
  }'
```

## 常见问题

**Session 内置沙箱能转成独立沙箱实例吗？** 不能直接转换。如果你想在已有 Session 的基础上使用沙箱实例，需要先创建沙箱实例，再让新的 Session 绑定它。

**沙箱实例不绑定 Session 会怎样？** 按 `ttl_seconds` 在无活跃会话后自动暂停；`expiration_policy` 为 `delete` 时到期删除。

**已暂停的沙箱实例能查到指标吗？** 暂停后实例不产生新的资源采样数据，批量查询结果中可能没有该实例的数据，这不是异常情况。

**绑定实例后还能用 Session resources 挂载 TOS 吗？** 不能。绑定独立沙箱实例后，`resources` 中不能包含 TOS 类型；需要在创建实例时通过 `config_overrides.mounts` 配置。`file` 和 `memory_store` 类型仍可使用。

**多个 Session 共用实例时，Skills 和 Vault 会共享吗？** 不会。Skills 按每个 Session 使用的 Agent 配置安装，Vault 按每个 Session 的 `vault_ids` 绑定。共用的是实例文件系统和实例级 TOS 挂载。

<a id="doc-2856955"></a>

---

## 通过 E2B SDK 调用

> 来源：[https://docs.volcengine.com/docs/82379/2856955?lang=zh](https://docs.volcengine.com/docs/82379/2856955?lang=zh)

方舟独立沙箱兼容 E2B 协议。如果你已经在用 [E2B SDK](https://docs.e2b.dev)，替换 API Key 和域名，多数代码只需改鉴权和域名部分。迁移前请阅读下方的行为差异和支持范围。

## 推荐版本

请使用 E2B SDK 2.51.0 或更高版本，Python 要求 3.11 及以上。以下示例使用 2.63.0 验证。

```bash
pip install "e2b==2.63.0"
npm install e2b@2.63.0
```

## 鉴权与接入

只需要配置两个环境变量。`E2B_DOMAIN` 是方舟 E2B 兼容入口的域名，`E2B_API_KEY` 是从方舟控制台获取的 API Key。

```bash
export E2B_API_KEY="<方舟 API Key>"
export E2B_DOMAIN="e2b.ark.cn-beijing.volces.com"
```

## 步骤 1：创建或连接实例

`template` 参数接收方舟 Environment ID。可以是自定义环境（`env-` 开头），也可以是预置环境（`env_preset_` 开头，可在控制台的**预置环境**页签查看）。

Environment 的获取方式见下方 [Template](https://www.volcengine.com/docs/82379/2856955#template)。

**Python**

```python
from e2b import Sandbox

# 创建新实例。timeout 单位为秒，表示空闲多久后按到期策略处理（默认销毁，与原生一致）
sandbox = Sandbox.create(
    template="env-xxxxxxxx",
    timeout=3600,            # 空闲 1 小时后按到期策略处理
)

print(sandbox.sandbox_id)

# 连接已有实例（已暂停时自动恢复并开始计费；恢复为冷启动，原有进程不会自动续接）
sandbox = Sandbox.connect("sbi-xxxxxxxx")
```

**Node.js**

```javascript
import { Sandbox } from "e2b";

// Node.js 的超时参数为 timeoutMs，单位为毫秒
const sandbox = await Sandbox.create("env-xxxxxxxx", { timeoutMs: 3_600_000 });
console.log(sandbox.sandboxId);

// 连接已有实例
const existing = await Sandbox.connect("sbi-xxxxxxxx");
```

`timeout` 的计时规则和到期策略见 [行为差异](https://www.volcengine.com/docs/82379/2856955#behavior-differences)。

## 步骤 2：执行命令和读写文件

沙箱实例就绪后，通过 E2B SDK 在实例内执行命令、读写文件，就像操作本地环境一样。

**Python**

```python
# 执行命令，获取输出
result = sandbox.commands.run("python3 --version")
print(result.stdout)

# 写入文件
sandbox.files.write("/workspace/hello.txt", "hello from ark sandbox")

# 读取文件内容
content = sandbox.files.read("/workspace/hello.txt")
print(content)
```

**Node.js**

```javascript
// 执行命令
const result = await sandbox.commands.run("python3 --version");
console.log(result.stdout);

// 写入文件
await sandbox.files.write("/workspace/hello.txt", "hello from ark sandbox");

// 读取文件
const content = await sandbox.files.read("/workspace/hello.txt");
console.log(content);
```

## 步骤 3：管理实例生命周期

创建实例后，你可以暂停、恢复、重设到期时间或删除实例。

**Python**

```python
sandbox_id = sandbox.sandbox_id

# 重设到期时间（单位：秒）
sandbox.set_timeout(600)

# 暂停（只保留磁盘，不保留内存和进程）
sandbox.pause()

# 重新连接（已暂停时自动恢复并开始计费；恢复为冷启动，原有进程不会自动续接）
sandbox = Sandbox.connect(sandbox_id)

# 不再使用时释放
sandbox.kill()
```

**Node.js**

```javascript
const sandboxId = sandbox.sandboxId;

// 重设到期时间（单位：毫秒）
await sandbox.setTimeout(600_000);

// 暂停（只保留磁盘，不保留内存和进程）
await sandbox.pause();

// 重新连接（已暂停时自动恢复并开始计费；恢复为冷启动，原有进程不会自动续接）
const resumed = await Sandbox.connect(sandboxId);

// 释放
await resumed.kill();
```

## 兼容 API

方舟 E2B 兼容入口仅支持以下能力，其他 E2B 能力调用会返回 501。常见的不支持能力见 [暂不兼容](https://www.volcengine.com/docs/82379/2856955#unsupported-capabilities)。

### Sandbox

| Python                               | Node.js                             | 功能                                                                                    |
| ------------------------------------ | ----------------------------------- | --------------------------------------------------------------------------------------- |
| `Sandbox.create()`                   | `Sandbox.create()`                  | 创建实例，同步等待就绪                                                                  |
| `Sandbox.connect(id)`                | `Sandbox.connect(id)`               | 连接已有实例，已暂停时自动恢复并开始计费；恢复为冷启动                                  |
| `Sandbox.list()`                     | `Sandbox.list()`                    | 分页列出实例                                                                            |
| `Sandbox.kill(id)`                   | `Sandbox.kill(id)`                  | 终止并删除实例                                                                          |
| `sandbox.get_info()`                 | `sandbox.getInfo()`                 | 查询实例详情                                                                            |
| `sandbox.set_timeout(s)`             | `sandbox.setTimeout(ms)`            | 重设空闲超时。Python 单位秒，Node.js 单位毫秒                                           |
| `sandbox.pause(mode)`                | `sandbox.pause({mode})`             | 暂停。无论是否传 `mode`，都只保留磁盘；内存、进程和网络连接不会保留，恢复后需要重新启动 |
| `sandbox.kill()`                     | `sandbox.kill()`                    | 终止当前实例                                                                            |
| `sandbox.get_host(port)`             | `sandbox.getHost(port)`             | 获取应用端口访问地址。方舟仅支持 `49983` 端口；其他应用端口暂不支持（返回 404）         |
| `sandbox.get_metrics()`              | `sandbox.getMetrics()`              | 查询单实例指标                                                                          |
| `Sandbox.update_network(id, config)` | `Sandbox.updateNetwork(id, config)` | 更新实例网络配置                                                                        |

### 快照

| Python                        | Node.js                      | 功能     |
| ----------------------------- | ---------------------------- | -------- |
| `Sandbox.create_snapshot(id)` | `Sandbox.createSnapshot(id)` | 创建快照 |
| `Sandbox.list_snapshots()`    | `Sandbox.listSnapshots()`    | 快照列表 |
| `Sandbox.delete_snapshot(id)` | `Sandbox.deleteSnapshot(id)` | 删除快照 |

快照默认保留 180 天，不复制外部 TOS 内容。从快照恢复实例，将快照 ID 作为 `template` 传入 `Sandbox.create()`：

```python
sandbox = Sandbox.create(template="sbs-xxxxxxxx")
```

### Commands

| Python                          | Node.js                         | 功能         |
| ------------------------------- | ------------------------------- | ------------ |
| `sandbox.commands.run()`        | `sandbox.commands.run()`        | 执行命令     |
| `sandbox.commands.list()`       | `sandbox.commands.list()`       | 进程列表     |
| `sandbox.commands.kill(pid)`    | `sandbox.commands.kill(pid)`    | 终止进程     |
| `sandbox.commands.send_stdin()` | `sandbox.commands.sendStdin()`  | 向进程发输入 |
| `sandbox.commands.connect(pid)` | `sandbox.commands.connect(pid)` | 连接已有进程 |

### Filesystem

| Python                      | Node.js                    | 功能         |
| --------------------------- | -------------------------- | ------------ |
| `sandbox.files.list()`      | `sandbox.files.list()`     | 列目录       |
| `sandbox.files.exists()`    | `sandbox.files.exists()`   | 文件是否存在 |
| `sandbox.files.get_info()`  | `sandbox.files.getInfo()`  | 文件元数据   |
| `sandbox.files.read()`      | `sandbox.files.read()`     | 读取文件     |
| `sandbox.files.write()`     | `sandbox.files.write()`    | 写入文件     |
| `sandbox.files.remove()`    | `sandbox.files.remove()`   | 删除文件     |
| `sandbox.files.rename()`    | `sandbox.files.rename()`   | 移动/重命名  |
| `sandbox.files.make_dir()`  | `sandbox.files.makeDir()`  | 创建目录     |
| `sandbox.files.watch_dir()` | `sandbox.files.watchDir()` | 监听目录变化 |

### Git

支持 `sandbox.git` 的全部方法（要求沙箱镜像内已安装 git）：

| Python                 | Node.js                | 功能     |
| ---------------------- | ---------------------- | -------- |
| `sandbox.git.clone()`  | `sandbox.git.clone()`  | 克隆仓库 |
| `sandbox.git.status()` | `sandbox.git.status()` | 仓库状态 |
| `sandbox.git.add()`    | `sandbox.git.add()`    | 暂存文件 |
| `sandbox.git.commit()` | `sandbox.git.commit()` | 提交变更 |

### Template

`template` 参数接收 Environment ID 或快照 ID：

- **Environment ID**：自定义环境（`env-` 开头）或预置环境（`env_preset_` 开头）。仅 `type` 为 `cloud` 的 Environment 可用于创建沙箱实例。

- **快照 ID**（`sbs-` 开头）：通过快照列表获取，从快照恢复出一个新实例。

### 暂不兼容

以下 E2B 能力暂不支持，调用会返回 501：

- Code Interpreter（`e2b-code-interpreter` 包）：请改用 `sandbox.commands.run("python3 ...")` 执行代码。

- PTY 交互式终端：可使用 MA API 的 [获取沙箱终端](https://ark.volcengine.com/region:cn-beijing/docs/get-sandbox-terminal-api) 接口。

- Template Build SDK：模板构建

- Desktop SDK：桌面控制

- Volume 持久化存储卷

- Fork 沙箱分叉

- Secret / Webhook

- MCP（`mcp=` 参数、`get_mcp_url`）

- `volume_mounts=`、`iam=`、`secure=` 参数

- 命名快照（`createSnapshot(name=...)`）与严格暂停（`strict=true`）

> **说明**

> 内存暂停与热恢复不在支持范围内。传 `autoPauseMemory=true`、`memory=true` 或 `mode="full"` 时不会保留内存和进程，统一按文件系统暂停、文件系统快照或冷启动恢复执行。

## 与原生 E2B 的行为差异

| 项目         | 原生 E2B                   | 方舟独立沙箱                                                                  |
| ------------ | -------------------------- | ----------------------------------------------------------------------------- |
| 超时范围     | —                          | 60～604800 秒（7 天）；暂停态恢复省略时默认 300 秒                            |
| 超时计时规则 | 从现在开始计算的存活时长   | 业务空闲阈值（`ttl_seconds`），即无活跃会话后开始计时                         |
| 超时到期行为 | 销毁                       | 默认销毁（与原生一致），可通过 `lifecycle={"on_timeout": "pause"}` 配置为暂停 |
| 暂停与恢复   | 支持内存暂停和热恢复       | 只保留磁盘，恢复为冷启动；不保留内存、进程和网络连接                          |
| 暂停态查询   | 返回暂停方式               | 暂停态 `GET /sandboxes/{id}` 返回 `pauseMode="filesystem"`，表示只保留磁盘    |
| 快照         | 支持内存快照和文件系统快照 | 统一创建文件系统快照                                                          |
| 实例 ID      | —                          | 仅支持独立沙箱实例 ID（`sbi-` 开头），不支持 Session ID（返回 404）           |
| 默认工作目录 | `/home/user`               | `/root`（`/workspace` 同样存在且可写）                                        |

创建时传 `lifecycle` 配置超时到期策略：

```python
sandbox = Sandbox.create(
    template="env-xxxxxxxx",
    timeout=300,
    lifecycle={"on_timeout": "pause"},   # 超时后暂停，只保留磁盘
)
```

不传 `timeout` 时默认 300 秒。手动暂停时，省略 `mode` 或传 `mode="full"` 均按 `filesystem` 执行，只保留磁盘。

## 常见问题

### 常见错误码

E2B 兼容入口的 HTTP 错误码及处理方法：

| 状态码 | 常见原因                                                                                                                                                                                                                   | 解决方法                                                                                                                                                                                         |
| ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 400    | 参数非法或使用了暂不支持的参数，例如 `memory` 或 `autoPauseMemory` 不是布尔值、`autoResume.enabled=true`、`mcp`、`iam`、`volumeMounts`、`timeout` 超出 60～604800 秒、`templateID` 不是 `env_preset_*`、`env-*` 或 `sbs-*` | 检查请求参数是否在 [兼容 API](https://www.volcengine.com/docs/82379/2856955#compatible-apis) 范围内；暂停、恢复和快照无需显式传 `mode` 或 `on_resume`                                            |
| 401    | API Key 缺失、无效或凭据冲突                                                                                                                                                                                               | 确认 `E2B_API_KEY` 是在方舟控制台创建的有效 API Key                                                                                                                                              |
| 403    | 当前账号或 API Key 无对应项目或资源的访问权限，或使用了暂不支持的 JWT 凭据                                                                                                                                                 | 确认改用方舟 API Key，并检查账号或 IAM 对目标项目的访问权限                                                                                                                                      |
| 404    | 实例不存在、已销毁、不属于当前项目，传入的不是独立沙箱实例（如 Session ID），或访问了未放行的接口路径或应用端口（非 49983）                                                                                                | 检查 `sandboxId` 是否正确、实例是否已被删除，并确认接口在兼容清单内；自定义应用端口暂未开放                                                                                                      |
| 409    | 实例当前状态不允许该操作，例如对已暂停或已过期实例调用数据面、续期、改超时或网络、重复暂停；也可能是幂等键参数不一致或并发操作冲突                                                                                         | 已暂停实例先调用 `connect` 恢复；使用相同 `Idempotency-Key` 时确保参数一致，等待上一次操作完成后重试                                                                                             |
| 429    | 并发或配额超限                                                                                                                                                                                                             | 降低请求频率，或联系方舟技术支持调整配额                                                                                                                                                         |
| 501    | 调用了暂不支持的能力，例如模板管理或构建、沙箱事件查询、IP/CIDR 出网规则、`cpuCount` 覆盖、`strict=true` 暂停、命名快照，或从快照创建时覆盖环境变量、运行时或规格                                                          | 改用 [兼容 API](https://www.volcengine.com/docs/82379/2856955#compatible-apis) 中列出的能力，暂不支持的能力见 [暂不兼容](https://www.volcengine.com/docs/82379/2856955#unsupported-capabilities) |
| 504    | 创建、恢复、暂停或删除时等待最终状态超时                                                                                                                                                                                   | 稍后重试，或检查对应 Environment 的初始化配置与网络是否正常                                                                                                                                      |

### 方法不存在

请使用 [兼容 API](https://www.volcengine.com/docs/82379/2856955#compatible-apis) 中列出的方法。调用未列出的方法（如 `Sandbox.fork()`、`sandbox.pty.create()`）会报错。

### 如何从快照恢复实例

将快照 ID 作为 `template` 传入 `Sandbox.create()`：

```python
sandbox = Sandbox.create(template="sbs-xxxxxxxx")
```

恢复会创建新实例，不会修改原快照或原实例。

## 进一步了解

- **配置沙箱实例**：用 MA API 创建和管理实例，见 [配置沙箱实例](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview)。

- **配置 Environment**：见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

<a id="doc-2553723"></a>

---

## 启动 Session

> 来源：[https://docs.volcengine.com/docs/82379/2553723?lang=zh](https://docs.volcengine.com/docs/82379/2553723?lang=zh)

Session 是托管 Agent 的一次任务实例。Agent 在沙箱中执行任务，Session 在多次交互中维护对话历史、保留沙箱状态，允许 Agent 跨轮次记住之前做过的事情。

Session 的沙箱有两种来源：创建 Session 时指定环境配置（`environment_id`），平台按该环境启动内置沙箱，随 Session 自动创建和回收；也可以绑定已创建的独立沙箱实例（`sandbox.sandbox_id`），自己管理实例生命周期。

启动一个 Session 有两种方式：

1. **先创建，再发送首个事件**：创建 Session 时配置沙箱、绑定 Agent 与 Environment，此时 Agent **不**开始任何工作；随后通过 `user.message` 事件把任务交给 Agent，Session 进入 `running` 状态开始执行。

2. **创建时一并发送初始事件**：在创建请求中传入 `initial_events`，服务端在创建完成后按顺序投递事件并启动 Agent，无需再次调用发送事件接口。

创建 Session 时，Agent 和 Environment 都可以引用已有资源、引用并覆写，或直接内联创建（零资源创建）。

## 准备工作

开始前你需要：

- 具备 `ArkAgentDevAccess` 或更高权限的预设策略。按项目隔离权限时，需要具备 `ArkGlobalInitAccess` 和项目级 `ArkAgentDevAccess`，详情请参见 [使用 IAM 管理权限](https://ark.volcengine.com/region:cn-beijing/docs/use-iam-to-manage-permissions)。

- 已创建的 API Key，配置为环境变量 `ARK_API_KEY`，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)。仅有 `ArkAgentDevAccess` 权限的子账号无法创建 API Key，也无法查看 API Key 明文；使用这类账号时，请联系账号管理员获取可用的 API Key。

- 已创建的 Agent：详情请参见 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent)。

- 已创建的 Environment：详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

本章节示例的 Base URL 与鉴权方式详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

## 创建 Session

创建 Session 时，Agent 和 Environment 可分别选择以下输入方式，Agent 和 Environment 的输入方式互不影响：

| 输入方式                        | 常用场景                                            | 说明                                                                                         |
| ------------------------------- | --------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| 引用已有 Agent 和 Environment   | 已有可复用的 Agent 和 Environment，常规创建 Session | 直接使用已有资源，不修改原资源                                                               |
| 引用并覆写 Agent 和 Environment | 单次任务需要不同的模型、系统提示词、工具或环境依赖  | 以已有资源为基础，只修改本次 Session 的配置，不改原资源                                      |
| 内联创建 Agent 和 Environment   | 首次接入、动态创建 Agent，或暂无可用资源            | 随本次 Session 新建 Agent 和 Environment，删除 Session 不会删除新创建的 Agent 和 Environment |

Agent 可引用 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent) 创建的 Agent ID，形如 `agent-yyyyMMddHHmmss-a1b2****e5`。运行环境可按以下任一方式指定：

- **Environment ID**：可传 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment) 创建后的自定义环境 ID，形如 `env-yyyyMMddHHmmss-a1b2****e5`；也可传预置环境 ID，形如 `env_preset_code-runner`，可在控制台的**预置环境**页签查看。两者都通过请求体的 `environment_id` 传入；传入自定义环境 ID 时使用对应环境配置，传入预置环境 ID 时按平台预置配置解析，并冻结实际版本与配置。

- **独立沙箱实例 ID**：如需绑定已创建的独立沙箱实例，通过请求体的 `sandbox.sandbox_id` 传入；此时不能再传 `environment_id` 或 `environment`。`resources` 中不能包含 TOS 类型，TOS 挂载在创建实例时通过 `config_overrides.mounts` 配置；`file` 和 `memory_store` 类型的资源仍可使用。详见 [绑定到 Session](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview#bind-to-session) 和 [配置实例级 TOS 挂载](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview#configure-instance-tos-mounts)。

### 使用 Agent 最新版本（推荐入门）

Agent 是带版本的资源，以字符串形式传入 `agent` ID 时，Session 会用该 Agent 的**最新版本**启动。

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "agent-20260701120000-abcde",
    "environment_id": "env-20260701120000-fghij"
  }'
```

响应返回完整的 Session 记录，其中 `id` 字段（形如 `sesn-yyyyMMddHHmmss-a1b2****e5`）是后续所有操作的入口：

```json
{
  "id": "sesn-yyyyMMddHHmmss-a1b2****e5",
  "type": "session",
  "status": "idle",
  "environment_id": "env-yyyyMMddHHmmss-a1b2****e5",
  "agent": {
    "id": "agent-yyyyMMddHHmmss-a1b2****e5",
    "type": "agent",
    "version": 3
  },
  "created_at": "2026-06-29T10:00:00Z",
  "updated_at": "2026-06-29T10:00:00Z",
  "resources": [],
  "vault_ids": null
}
```

响应中 `status` 为 `idle`，表示 Session 已就绪等待首个事件。完整状态包括 `initializing`、`idle`、`running`、`rescheduling`、`upgrading`、`failed` 和 `terminated`。正常轮次结束后，Session 回到 `idle`；进入 `idle` 时，平台会保存沙箱状态快照，便于后续恢复。状态机与沙箱状态保留期详情请参见 [数据保留与删除影响](https://ark.volcengine.com/region:cn-beijing/docs/manage-session#checkpoint-retention)。

### 固定 Agent 版本（灰度发布场景）

当你需要把 Session 锁定到 Agent 的某个具体版本（用于回滚、灰度对比、产品定版）时，以对象形式传入 `agent`，显式指定 `version`：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": {"type": "agent", "id": "agent-20260701120000-abcde", "version": 1},
    "environment_id": "env-20260701120000-fghij"
  }'
```

固定版本后，即使该 Agent 后续发布了新版本，本 Session 仍按 `version: 1` 的行为运行。这让你可以分阶段灰度推出新版本，而不影响存量 Session 的行为一致性。

## 零资源创建 Session（可选）

账号下还没有可复用的 Agent 或 Environment，或本次调用希望一次创建可长期复用的 Agent 和 Environment 时，可以使用零资源创建：在[创建会话请求](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api)中直接提交 Agent 和 Environment 的创建配置。

内联创建时，本次请求会先创建 Agent 和 Environment，再创建 Session，并通过响应中的 `created_resources` 返回本次新建的资源 ID。

以下示例同时内联创建 Agent 和 Environment：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": {
      "name": "repo-reviewer",
      "model": {
        "id": "<MODEL_ID>"
      },
      "system": "Review the repository and report correctness risks."
    },
    "environment": {
      "name": "repo-review-runtime",
      "config": {
        "type": "cloud",
        "networking": {
          "type": "unrestricted"
        }
      }
    }
  }'
```

响应中的关键字段如下：

```json
{
  "id": "sesn-yyyyMMddHHmmss-a1b2****e5",
  "type": "session",
  "status": "idle",
  "agent": {
    "id": "agent-yyyyMMddHHmmss-a1b2****e5",
    "type": "agent",
    "version": 1
  },
  "environment_id": "env-yyyyMMddHHmmss-a1b2****e5",
  "created_resources": {
    "agent": {
      "id": "agent-yyyyMMddHHmmss-a1b2****e5",
      "version": 1
    },
    "environment": {
      "id": "env-yyyyMMddHHmmss-a1b2****e5"
    }
  }
}
```

内联创建遵循以下规则：

- **不要传引用字段**：内联创建的 `agent` 对象只包含创建配置，不传 `id`、`version`、`agent_id`、`agent_version` 或任何 `type` 字段；内联创建的 `environment` 对象只包含 `name` 和 `config`，不能同时传 `environment_id`。混用时请求会失败，具体错误码以服务端返回为准。

- **可以只创建一种资源**：Agent 和 Environment 可以分别选择内联创建、引用或覆写。只内联创建其中一种时，`created_resources` 只返回实际创建的子项。

- **常用可选字段**：`name` 和 `model` 必填；`system`、`tools`、`mcp_servers`、`skills` 可选。省略 `tools` 时，新 Agent 默认启用工具集 `agent_toolset_20260701`；传入 `[]` 时不启用任何工具。

- **新创建的 Agent 和 Environment 可长期复用**：可以在控制台、Agent 列表和 Environment 列表中查询，也可以用于创建其他 Session。删除本 Session 不会删除它们。

- **失败处理**：参数、权限、配额或 `initial_events` 校验失败时不会创建任何资源；创建过程中失败时，服务端会清理本次请求已创建的资源。非空 `initial_events` 已受理并启动智能体循环后，后续运行失败不会删除已创建的 Agent 和 Environment。

内联创建可以和 `initial_events` 组合，在一次请求中完成资源创建和任务提交。

## 创建时发送初始事件（可选）

如果任务在创建 Session 时已经明确，可以直接在请求中传入 `initial_events`，把创建 Session 和发送首个事件合并成一次调用。服务端会在 Session 创建成功后按请求顺序投递事件并启动智能体循环，无需再调用发送事件接口。

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "agent-20260701120000-abcde",
    "environment_id": "env-20260701120000-fghij",
    "initial_events": [
      {
        "type": "user.message",
        "content": [
          {"type": "text", "text": "分析产品材料，梳理需求边界并给出验收用例。"}
        ]
      }
    ]
  }'
```

`initial_events` 遵循以下规则：

- 数组，最多 50 条。省略或传入 `[]` 时按普通创建处理，Session 以 `idle` 状态创建。

- 当前只支持 `user.message`。工具结果、工具确认、中断这类事件都要基于会话中已经发生的交互，只能在会话启动后发送。`user.message` 的内容块与发送事件接口一致，可混合文本、图片、文档和视频，字段格式详见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

- 事件按请求顺序持久化。创建响应不回显 `initial_events`；需要确认事件是否已保存时，通过 [获取会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api) 查询。

- 传入非空 `initial_events` 后，创建响应中的 `status` 可能为 `running`，也可能因状态同步延迟仍为 `idle`。判断智能体是否已启动，以事件列表或后续查询到的会话状态为准。

- `running` 表示事件已受理并启动智能体循环，不表示任务已经完成。初始事件会被分批处理，也不等同于一条合并后的 `user.message`。

### 校验与失败处理

服务端在创建 Session 前会把初始事件全部校验一遍：只要有一条不合法，请求就会失败，不会创建 Session。以下情况都会返回 `InvalidParameter`：

- 事件数量超过 50 条。

- `type` 不是 `user.message`。

- 事件内容不符合发送事件接口的校验规则。

> **说明**

> 使用 `initial_events` 时，事件在创建请求处理过程中就开始投递，此时还无法获得 Session ID，也就无法提前建立 SSE 连接。若需要从第一轮开始完整接收实时事件流，请先创建 Session、再订阅事件流、最后发送首个事件；已经产生的事件可随时通过事件列表查询。

## 覆写 Agent 配置（可选）

大多数 Session 直接传入 Agent ID 或版本引用，沿用该版本的完整配置。只有当前任务需要不同的系统提示词、模型、工具、MCP 服务、技能、多智能体协作配置或上下文压缩策略时，才传入 `agent_with_overrides` 对象。

以下示例在本次 Session 中替换系统提示词和模型，将工具列表替换为内置工具集，并清空基础 Agent 的技能与 MCP 服务：

**Curl**

```Bash
session=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "agent": {
    "type": "agent_with_overrides",
    "id": "$AGENT_ID",
    "version": 1,
    "system": "你是一个代码审查助手，只报告可复现的问题并给出修改建议。",
    "model": {
      "id": "doubao-seed-2-2-turbo-261215"
    },
    "tools": [
      {
        "type": "agent_toolset_20260916",
        "name": "agent_toolset_20260916",
        "configs": [
          {
            "name": "bash",
            "enabled": true,
            "permission_policy": {
              "type": "always_allow"
            }
          }
        ],
        "default_config": {
          "enabled": false,
          "permission_policy": {
            "type": "always_allow"
          }
        }
      }
    ],
    "skills": [],
    "mcp_servers": []
  },
  "environment_id": "$ENVIRONMENT_ID",
  "title": "Session with agent configuration overrides"
}
EOF
)

SESSION_ID=$(jq -er '.id' <<<"$session")
echo "Session ID: $SESSION_ID"
```

Agent 覆写遵循以下规则：

- `agent.id` 指向基础 Agent；通过可选的 `agent.version` 指定基础版本，省略时使用最新版本。

- 省略的字段沿用基础 Agent 的配置。`model` 中省略的子字段也沿用基础 Agent 的对应配置。

- `system` 和 `model` 只修改当前 Session 的智能体快照，不创建 Agent 新版本，也不影响其他 Session。

- **工具与资源列表**：字段 `tools`、`mcp_servers` 和 `skills` 是完整列表覆写。传入非空数组时整体替换，传入 `[]` 时清空，省略时才沿用基础 Agent 的列表。

- **上下文管理策略**：字段 `context_management` 是完整列表覆写。省略或传 `null` 时沿用基础 Agent 版本的策略，传入一项时整体替换，传入 `[]` 时清除自定义策略并改用运行时默认行为。Session 响应可能展示平台当前默认压缩策略或默认阈值，当前默认阈值为 `192000` token；该展示值不写回 Session 快照。需要固定阈值时，在创建 Session 时显式传入 `compact_threshold`。

- **Multi Agent 配置**：字段 `multiagent` 是完整对象覆写。省略时沿用基础 Agent 的配置；提供时，`type` 固定为 `coordinator`，`agents` 最多包含 20 项，传入 `[]` 时清空子智能体列表。

- `multiagent.agents[].type` 仅支持 `agent`，填写当前账号和项目中的子 Agent ID，可通过 `version` 固定版本，省略版本时使用最新版本。

- 创建成功后，检查响应中的 `agent` 对象，确认本次 Session 实际保存的配置快照。

- 多智能体配置生效后，主 Agent 可把任务委派给子 Agent；平台为子 Agent 创建独立线程，并将子 Agent 的结果返回主线程。

> **注意**

> 覆写列表时，省略和清空含义不同：

- > 不要为了表示“不修改”而给 `tools`、`mcp_servers`、`skills` 或 `multiagent.agents` 传 `[]`。空数组会清空基础 Agent 的对应列表；不需要覆写时应省略该字段。

- > `context_management: []` 也不是关闭自动压缩，只会清除当前 Session 继承的自定义压缩策略，改用平台默认压缩策略。需要配置阈值和摘要指令时，详情请参见 [配置上下文压缩](https://ark.volcengine.com/region:cn-beijing/docs/context-compaction)。

## 覆写 Environment 配置（可选）

大多数 Session 直接传入 `environment_id`，沿用 Environment 的完整运行配置。只有当前任务需要不同的依赖包、环境变量或产物存储位置时，改用 `environment` 对象。

Environment 覆写遵循以下规则：

- `environment.id` 指向作为基础配置的 Environment。

- `environment.config.type` 必须与基础 Environment 的类型相同。

- `environment_id` 与 `environment` 允许同时提供，但同时提供时，`environment.id` 必须与 `environment_id` 相同，否则请求会被拒绝。

- 省略的 `config` 子字段沿用基础 Environment 的配置。提供的子字段只写入当前 Session 的环境快照，不修改原 Environment，也不影响之后创建的其他 Session。

### 覆写依赖包和环境变量

需要为单个 Session 增加依赖或注入任务专用变量时，覆写 `config.packages` 和 `config.env`：

**Curl**

```Bash
session=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "agent": "$AGENT_ID",
  "environment": {
    "type": "environment_with_overrides",
    "id": "$ENVIRONMENT_ID",
    "config": {
      "type": "cloud",
      "packages": {
        "pip": ["pyfiglet==1.0.2"]
      },
      "env": {
        "SESSION_PROFILE": "document-analysis"
      }
    }
  },
  "title": "Session with runtime configuration overrides"
}
EOF
)

SESSION_ID=$(jq -er '.id' <<<"$session")
echo "Session ID: $SESSION_ID"
```

- **`config.packages`**：配置当前 Session 启动时预装的 `pip`、`apt`、`npm`、`cargo`、`gem` 或 `go` 依赖。传入对象时整体替换基础 Environment 的依赖包配置；传入空对象 `{}` 时清空全部依赖。

- **`config.env`**：以字符串键值对配置当前 Session 的环境变量。传入对象时整体替换基础 Environment 的环境变量；传入空对象 `{}` 时清空全部环境变量。

> **说明**

> 这些字段用于覆写 `cloud` Environment 的托管运行环境。`self_hosted` Environment 的依赖和环境变量由企业 Worker 管理。

创建成功后，响应中的 `environment.type` 为 `environment_with_overrides`，`environment.overridden_fields` 列出本次实际覆写的 `config` 子字段。未使用覆写对象时，`environment.type` 为 `environment`，响应不返回 `overridden_fields`。

### 覆写产物存储

需要沿用 Environment 的产物存储配置时，在创建 Session 时传入 `environment_id`：

- Environment 未配置 `config.tos`：产物使用方舟公共 TOS。你需要在平台 TTL 到期前下载所需文件。

- Environment 已配置 `config.tos`：平台从 outputs 目录注册到 Files API 的产物，会写入你配置的 TOS Bucket。Files API 写入前缀为 `{prefix}outputs/{env-id}/{session-id}/`，最终对象路径以响应中的 `tos.object_key` 为准。

只有当前任务需要使用不同的 Bucket 或 `prefix` 时，改用 `environment` 对象创建 Session，并通过 `environment_with_overrides` 临时覆写 `config.tos`：

**Curl**

```Bash
session=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "agent": "$AGENT_ID",
  "environment": {
    "type": "environment_with_overrides",
    "id": "$ENVIRONMENT_ID",
    "config": {
      "type": "cloud",
      "tos": {
        "bucket": "<TOS_BUCKET>",
        "prefix": "session-outputs/"
      }
    }
  },
  "title": "Session with output storage override"
}
EOF
)

SESSION_ID=$(jq -er '.id' <<<"$session")
echo "Session ID: $SESSION_ID"
```

产物存储覆写遵循以下规则：

- `config.tos` 是原子配置。传非空对象时，`bucket` 和 `prefix` 必须同时提供。

- 省略 `config.tos` 时，产物使用 Environment 中配置的存储位置；传空对象 `{}` 时，本次 Session 的产物存入方舟公共 TOS。

> **说明**

> 无论沿用还是覆写存储配置，都让 Agent 将交付物写入 outputs 目录，例如 `/workspace/outputs/` 或 `/mnt/session/outputs/`。`config.tos` 覆写只影响 Files API 登记后的产物存储位置，不改变 `resources` 中 `type: tos` 的沙箱挂载目录。

## 通过 Vaults 注入终端用户凭据（可选）

如果 Agent 需要在 MCP 工具、CLI、SDK 等第三方调用中使用鉴权信息（详情请参见 [使用 Vaults 认证](https://ark.volcengine.com/region:cn-beijing/docs/use-vaults-authentication)），创建 Session 时通过 `vault_ids` 引用预存凭据。方舟会按凭据类型注入密钥。OAuth 凭据启用自动刷新后，方舟会在访问令牌临近过期时换取新令牌。

最简示例，把 Vaults（凭据保管库）挂到 Session：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "agent-20260701120000-abcde",
    "environment_id": "env-20260701120000-fghij",
    "vault_ids": ["vlt-20260701120000-pqrst"]
  }'
```

多个 Vaults 匹配规则、无匹配时的运行时行为、轮换与诊断，详情请参见 [使用 Vaults 认证](https://ark.volcengine.com/region:cn-beijing/docs/use-vaults-authentication)。

## 启动 Session：先订阅事件流，再发送第一个事件

> **说明**

> **未使用****`initial_events`****时，创建 Session 仅完成沙箱配置，不会启动任何工作。** 必须发送 `user.message` 事件，Agent 才会开始执行。

这种解耦设计让客户端可以先注入 Vaults 凭据、检查沙箱环境，再发送首个事件启动 Agent。需要实时接收本轮事件时，按以下顺序执行：

1. 打开 `GET /sessions/{session_id}/events/stream` 事件流。

2. 等待服务端返回 `: ready`，确认订阅已经建立。

3. 向 `POST /sessions/{session_id}/events` 提交一条 `user.message`。

4. 继续读取同一条事件流，直到收到 `session.status_idle` 或 `session.status_terminated`。

   > **说明**

   > SSE 只推送连接建立后产生的事件，不回放历史事件。如果先发送消息再建立连接，客户端可能漏掉已经产生的消息、工具调用或状态事件。

以下示例需要本地已安装 `curl` 和 `jq`：

**Curl**

```Bash
run_session_turn() (
  local session_id="$1"
  local user_text="$2"
  local stream_dir
  local stream_pipe=""
  local stream_error
  local stream_pid=""
  local stream_number=0
  local stream_ready=false
  local seen_ids_file
  local events_payload
  local turn_done=false
  local result_code=1
  local message_count=0
  local reconnect_count=0
  local max_reconnects="\\${ARK_MAX_SSE_RECONNECTS:-3}"
  local max_history_pages="\\${ARK_MAX_HISTORY_PAGES:-100}"
  local line
  local data

  : "\\${ARK_BASE_URL:?Set ARK_BASE_URL before calling run_session_turn}"
  : "\\${ARK_API_KEY:?Set ARK_API_KEY before calling run_session_turn}"
  : "\\${session_id:?Pass a Session ID as the first argument}"
  : "\\${user_text:?Pass a user message as the second argument}"
  command -v curl >/dev/null || {
    printf 'curl is required.\n' >&2
    return 1
  }
  command -v jq >/dev/null || {
    printf 'jq is required.\n' >&2
    return 1
  }
  [[ $max_reconnects =~ ^[0-9]+$ ]] || {
    printf 'ARK_MAX_SSE_RECONNECTS must be a non-negative integer.\n' >&2
    return 1
  }
  [[ $max_history_pages =~ ^[1-9][0-9]*$ ]] || {
    printf 'ARK_MAX_HISTORY_PAGES must be a positive integer.\n' >&2
    return 1
  }

  stream_dir=$(mktemp -d) || {
    printf 'Failed to create a temporary directory for the SSE stream.\n' >&2
    return 1
  }
  stream_error="$stream_dir/stream-error.log"
  seen_ids_file="$stream_dir/seen-event-ids"
  : >"$stream_error"
  : >"$seen_ids_file"

  stop_stream() {
    exec 3<&- || true
    if [[ -n $stream_pid ]] && kill -0 "$stream_pid" 2>/dev/null; then
      kill "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pid ]]; then
      wait "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pipe ]]; then
      rm -f "$stream_pipe"
    fi
    stream_pid=""
    stream_pipe=""
  }

  cleanup_stream() {
    stop_stream
    rm -rf "$stream_dir"
  }
  trap cleanup_stream EXIT

  start_stream() {
    stop_stream
    stream_number=$((stream_number + 1))
    stream_pipe="$stream_dir/events-$stream_number"
    stream_ready=false

    if ! mkfifo "$stream_pipe"; then
      printf 'Failed to create the SSE pipe at %s.\n' "$stream_pipe" >&2
      return 1
    fi

    curl -sS -N --fail-with-body --max-time 600 \
      "$ARK_BASE_URL/sessions/$session_id/events/stream" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      -H "Accept: text/event-stream" >"$stream_pipe" 2>>"$stream_error" &
    stream_pid=$!
    exec 3<"$stream_pipe"

    while IFS= read -r line <&3; do
      line=\\${line%$'\r'}
      if [[ $line == ": ready" ]]; then
        stream_ready=true
        break
      fi
    done

    if [[ $stream_ready != true ]]; then
      printf 'SSE stream closed before it was ready.\n' >&2
      if [[ -s $stream_error ]]; then
        tail -n 1 "$stream_error" >&2
      fi
      return 1
    fi
  }

  event_seen() {
    local event_id="$1"
    [[ -n $event_id ]] && grep -Fqx -- "$event_id" "$seen_ids_file"
  }

  remember_event() {
    local event_id="$1"
    if [[ -n $event_id ]] && ! event_seen "$event_id"; then
      printf '%s\n' "$event_id" >>"$seen_ids_file"
    fi
  }

  process_event() {
    local event_json="$1"
    local event_id
    local event_type
    local stop_reason
    local retry_status
    local pending_ids

    event_id=$(jq -r '.id // empty' <<<"$event_json" 2>/dev/null || true)
    if event_seen "$event_id"; then
      return 0
    fi
    remember_event "$event_id"

    event_type=$(jq -r '.type // empty' <<<"$event_json" 2>/dev/null || true)
    case "$event_type" in
      agent.message)
        jq -r '.content[]? | select(.type == "text") | .text' <<<"$event_json"
        message_count=$((message_count + 1))
        ;;
      agent.tool_use | agent.mcp_tool_use | agent.custom_tool_use)
        printf '[tool] %s\n' "$(jq -r '.name // .type' <<<"$event_json")"
        ;;
      session.error)
        retry_status=$(jq -r '.error.retry_status.type // empty' <<<"$event_json")
        printf '[error] %s: %s\n' \
          "$(jq -r '.error.type // "unknown_error"' <<<"$event_json")" \
          "$(jq -r '.error.message // "No error message returned."' <<<"$event_json")" >&2
        case "$retry_status" in
          retrying)
            printf '[session] The service is retrying automatically.\n' >&2
            ;;
          exhausted)
            printf '[session] Retries were exhausted for this turn.\n' >&2
            ;;
          terminal)
            printf '[session] The Session cannot continue after this error.\n' >&2
            ;;
          *)
            printf '[session] Unknown error retry status: %s\n' "$retry_status" >&2
            result_code=4
            turn_done=true
            ;;
        esac
        ;;
      session.status_rescheduled)
        printf '[session] The Session was rescheduled; continue waiting.\n' >&2
        ;;
      session.status_idle)
        stop_reason=$(jq -r '.stop_reason.type // empty' <<<"$event_json")
        case "$stop_reason" in
          end_turn)
            if ((message_count == 0)); then
              printf 'The turn ended without an agent.message event.\n' >&2
              result_code=5
            else
              printf '[session] end_turn\n' >&2
              result_code=0
            fi
            turn_done=true
            ;;
          requires_action)
            pending_ids=$(jq -r '.stop_reason.event_ids // [] | join(",")' <<<"$event_json")
            printf '[session] requires_action: %s\n' "$pending_ids" >&2
            result_code=2
            turn_done=true
            ;;
          retries_exhausted)
            printf '[session] retries_exhausted\n' >&2
            result_code=3
            turn_done=true
            ;;
          *)
            printf 'Unknown session.status_idle stop_reason: %s\n' "$stop_reason" >&2
            result_code=5
            turn_done=true
            ;;
        esac
        ;;
      session.deleted)
        printf '[session] deleted\n' >&2
        result_code=4
        turn_done=true
        ;;
      session.status_terminated)
        printf '[session] terminated\n' >&2
        result_code=4
        turn_done=true
        ;;
    esac
  }

  read_history() {
    local mode="$1"
    local page=""
    local page_count=0
    local response
    local event_json

    while :; do
      page_count=$((page_count + 1))
      if ((page_count > max_history_pages)); then
        printf 'History recovery exceeded %s pages.\n' "$max_history_pages" >&2
        return 1
      fi

      if [[ -n $page ]]; then
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc" \
          --data-urlencode "page=$page") || return 1
      else
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc") || return 1
      fi

      while IFS= read -r event_json; do
        [[ -n $event_json ]] || continue
        if [[ $mode == "seed" ]]; then
          remember_event "$(jq -r '.id // empty' <<<"$event_json")"
        else
          process_event "$event_json"
          [[ $turn_done == true ]] && break
        fi
      done < <(jq -c '.data[]?' <<<"$response")

      [[ $turn_done == true ]] && return 0
      page=$(jq -r '.next_page // empty' <<<"$response")
      [[ -n $page ]] || return 0
    done
  }

  if ! start_stream; then
    return 1
  fi

  # Mark existing history so reconnect recovery only emits this turn.
  if ! read_history seed; then
    printf 'Failed to read the Session history before sending the message.\n' >&2
    return 1
  fi

  events_payload=$(jq -n --arg text "$user_text" \
    '{events: [{type: "user.message", content: [{type: "text", text: $text}]}]}')

  curl -sS --fail-with-body \
    "$ARK_BASE_URL/sessions/$session_id/events" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$events_payload" >/dev/null || return 1

  while [[ $turn_done != true ]]; do
    while IFS= read -r line <&3; do
      line=\\${line%$'\r'}
      if [[ $line == ": server draining, reconnect" ]]; then
        break
      fi
      [[ $line == data:* ]] || continue
      data=\\${line#data:}
      data=\\${data# }
      process_event "$data"
      [[ $turn_done == true ]] && break
    done

    [[ $turn_done == true ]] && break
    if ((reconnect_count >= max_reconnects)); then
      printf 'SSE reconnect limit reached before the turn finished.\n' >&2
      return 1
    fi

    reconnect_count=$((reconnect_count + 1))
    printf '[session] Reconnecting SSE and recovering history (%s/%s).\n' \
      "$reconnect_count" "$max_reconnects" >&2

    # Open the replacement stream first, then recover the disconnect window.
    if ! start_stream; then
      return 1
    fi
    if ! read_history recover; then
      printf 'Failed to recover Session history after reconnecting.\n' >&2
      return 1
    fi
  done

  return "$result_code"
)
```

```bash
export ARK_API_KEY="<ARK_API_KEY>"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"

run_session_turn \
  "sesn-yyyyMMddHHmmss-a1b2****e5" \
  "列出当前工作目录中的文件。"
```

### 响应模型与下一步

发送事件后，Session 进入 `running` 状态。上面的示例会通过已建立的 SSE 流接收消息、工具调用和状态事件，并在会话进入 `idle` 或 `terminated` 后结束监听。事件字段与断线续传方式请参见 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)；若仅需轮询状态，可周期性 GET Session 详情，详情请参见 [管理 Session](https://ark.volcengine.com/region:cn-beijing/docs/manage-session)。

<a id="doc-2553724"></a>

---

## 管理 Session

> 来源：[https://docs.volcengine.com/docs/82379/2553724?lang=zh](https://docs.volcengine.com/docs/82379/2553724?lang=zh)

Session 创建后，你可以查询状态、筛选列表、更新标题和标签、升级运行配置，以及在任务结束后归档或永久删除 Session。需要释放运行资源但保留可查询记录时选择归档；确定不再需要记录时再删除。

> **说明**

> 创建 Session 与发送首个事件的方法，详情请参见 [启动 Session](https://ark.volcengine.com/region:cn-beijing/docs/start-session)。需要为 Session 生成分析报告、查看证据引用或继续追问时，详情请参见 [会话分析](https://ark.volcengine.com/region:cn-beijing/docs/session-analysis)。

## 准备工作

开始前你需要：

- 具备 `ArkAgentDevAccess` 或更高权限的预设策略。按项目隔离权限时，需要具备 `ArkGlobalInitAccess` 和项目级 `ArkAgentDevAccess`，详情请参见 [使用 IAM 管理权限](https://ark.volcengine.com/region:cn-beijing/docs/use-iam-to-manage-permissions)。

- 已创建的 API Key，配置为环境变量 `ARK_API_KEY`，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)。仅有 `ArkAgentDevAccess` 权限的子账号无法创建 API Key，也无法查看 API Key 明文；使用这类账号时，请联系账号管理员获取可用的 API Key。

- 已创建的 Agent：详情请参见 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent)。

- 已创建的 Environment：详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

本章节示例的 Base URL 与鉴权方式详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

## Session 状态机

| 状态           | 说明                                                                        |
| -------------- | --------------------------------------------------------------------------- |
| `idle`         | Agent 正在等待输入，例如用户消息或工具确认。普通新建的 Session 以该状态启动 |
| `running`      | Agent 正在执行任务                                                          |
| `terminated`   | Session 已终止，不再接收新事件                                              |
| `rescheduling` | 发生暂时性错误后，系统正在重新调度 Session                                  |
| `initializing` | Session 正在初始化运行环境或恢复资源                                        |
| `failed`       | Session 初始化或运行失败                                                    |
| `upgrading`    | Session 正在升级 Agent 或 Environment 运行配置                              |

这些状态及主要迁移关系如下：

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/session-resource-state-machine.svg)

状态迁移规律：

- Session 初始化或资源恢复完成后，状态从 `initializing` 变为 `idle`。

- Session 初始化或资源恢复失败后，状态从 `initializing` 变为 `failed`。

- 部分 `failed` 状态可由平台自动恢复为 `running`。恢复前不要删除或归档 Session；如果长时间保持 `failed`，可以新建 Session。

- 收到 `user.message` 或 `user.tool_confirmation` 等用户事件后，状态从 `idle` 变为 `running`。

- Agent 一轮工作结束（`end_turn`）或需要等用户输入时，状态从 `running` 变为 `idle`（`requires_action`，详情请参见 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)）。

- Session 运行期间出现暂时性错误时，状态从 `running` 变为 `rescheduling`。方舟会自动恢复并重新调度 Session。恢复完成后，状态变回 `running`，你无需介入。

- 服务端受理运行配置升级后，状态从 `idle` 变为 `upgrading`。升级完成或回滚后，状态恢复为 `idle`。

- Session 可因终止或不可恢复错误变为 `terminated`；处于 `upgrading` 时，需要等待升级完成或回滚恢复为 `idle` 后再处理终止。终止后不再接收事件，但记录与事件历史保留。

> **说明**

> Session 资源的状态值是 `rescheduling`；对应的 SSE 状态事件名是 `session.status_rescheduled`。调用查询接口或使用 `status` 参数过滤时，应传 `rescheduling`，不要传事件名中的 `rescheduled`。

## 选择获取方式

Session 详情接口只返回资源的最新状态、用量统计和配置快照。实时回复和历史事件由 Session Events API 承载：

| 需要获取的内容                              | 使用接口                                                                                | 返回内容和限制                                                                                                                                                             |
| ------------------------------------------- | --------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 实时接收 Agent 回复和状态；按需接收累计用量 | [流式获取会话事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api) | 通过 SSE（Server\-Sent Events）协议订阅 Session 实时事件。建立连接并等待 `: ready` 后，再发送事件。                                                                        |
| 已持久化的完整事件                          | [查询会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api)   | 用于历史事件查询和断线补查，不包含预览帧。子线程内部的完整执行过程通过 [查询线程事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-thread-events-api) 获取。 |
| 最新状态、累计用量和配置快照                | [查询会话详情](https://ark.volcengine.com/region:cn-beijing/docs/get-session-api)       | 返回智能体、运行环境、资源、状态和标签等信息，不包含 Agent 回复或完整事件历史。                                                                                            |

正常交互时，通过 SSE 实时接收 Agent 回复和状态；如需展示用量或记账，可读取 `session.usage` 累计用量快照。`GET /sessions/{session_id}/events` 仅用于历史事件查询和断线补查。不要只根据 `status=idle` 判断本轮成功。发送任务、接收回复和判断 `stop_reason` 的完整流程，详情请参见 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)。

## 检索 Session

通过 `GET /sessions/{session_id}` 查询 Session 的详细信息，包括智能体、会话运行环境、资源、状态、累计用量和标签等：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno \
  -H "Authorization: Bearer $ARK_API_KEY"
```

响应示例：

```Plain Text
{
  "id": "<SESSION_ID>",
  "status": "idle",
  "usage": {
    "active_seconds": 147.661,
    "cache_creation": {
      "ephemeral_5m_input_tokens": 8192
    },
    "cache_read_input_tokens": 271227,
    "input_tokens": 381008,
    "output_tokens": 7774,
    "server_tool_use": {
      "general_search_requests": 1,
      "visual_search_requests": 1,
      "web_fetch_requests": 0,
      "web_search_requests": 2
    }
  },
  "stats": {
    "active_seconds": 147.661,
    "duration_seconds": 1788.0
  },
  "agent": {
    "id": "<AGENT_ID>",
    "version": 1
  },
  "environment_id": "<ENVIRONMENT_ID>"
}
```

响应主要字段：

- **`id`**：Session ID。

- **`status`**：当前状态（见上表）。

- **`usage`**：Session 运行期间累计的运行时长、模型 token 和服务端搜索请求次数（详情请参见 [Session 事件流 § 跟踪用量](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)）。

  - `active_seconds` 是 Session 实际处于运行状态的累计秒数。每次 Session 从运行中（`running`）回到空闲（`idle`）或结束（`terminated`），系统才把这次运行的时长累加进去；Session 当前还在运行的时间暂不计入。

  - `input_tokens` 是所有模型请求的输入 token 总数，包含缓存读取和缓存写入的部分。

    - `cache_read_input_tokens` 是其中命中提示词缓存的部分。

    - `cache_creation.ephemeral_5m_input_tokens` 是其中写入提示词缓存的部分。累计值为 `0` 时不返回该字段。

    - `cache_creation.ephemeral_1h_input_tokens` 当前不返回。

  - `output_tokens` 是输出 token 总数。

  - `server_tool_use` 记录服务端托管工具累计发起的请求次数，具体字段请参见 [查询会话详情](https://ark.volcengine.com/region:cn-beijing/docs/get-session-api) 。

  `cache_read_input_tokens` 和 `cache_creation.ephemeral_5m_input_tokens` 都是 `input_tokens` 的子集。计算未缓存输入时，使用 `input_tokens - cache_read_input_tokens - cache_creation.ephemeral_5m_input_tokens`。

- **`stats`**：Session 的累计运行时长和从创建到当前或终止时的总时长。

  - `active_seconds` 与 `usage.active_seconds` 相同，单位为秒。

  - `duration_seconds` 表示从创建到查询时刻的总时长；Session 终止后，该值固定为从创建到终止的时长。

- **`agent`**：绑定的 Agent 对象，内含 `id`、`version` 等字段。

- **`environment_id`**：绑定的云环境。

需要查看某个线程的时长和累计用量时，调用 [查询线程详情](https://ark.volcengine.com/region:cn-beijing/docs/get-thread-api) 并读取该线程的 `stats` 和 `usage`。

## 列出 Session

`GET /sessions` 支持按 `agent_id`、状态、标签和创建时间过滤，响应以 `data` 数组形式返回 Session 列表。

**Curl**

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/sessions?agent_id=agent-20260701120000-abcde&limit=20" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

## 更新与升级 Session

| 需求                               | 接口                                                                                            | 状态变化                                          |
| ---------------------------------- | ----------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| 修改标题或标签                     | [更新 Session 标题和标签](https://ark.volcengine.com/region:cn-beijing/docs/update-session-api) | 不改变 Session 的运行状态                         |
| 修改 Agent 或 Environment 运行配置 | [升级会话](https://ark.volcengine.com/region:cn-beijing/docs/upgrade-session-api)               | 先从 `idle` 变为 `upgrading`，结束后恢复为 `idle` |

升级接口保持原 `session_id` 不变，也不支持换绑其他 Agent 或 Environment。发起升级前，Session 必须处于 `idle`，并且上一轮任务以 `end_turn`（正常结束）或 `retries_exhausted`（重试次数耗尽）结束。接口返回 `upgrading` 后，轮询 `GET /sessions/{session_id}`；状态恢复为 `idle` 表示升级流程已结束。

> **说明**

> 不要通过 [更新会话接口](https://ark.volcengine.com/region:cn-beijing/docs/update-session-api) 修改 Agent、Environment、`tools` 或 `mcp_servers`。该接口只更新标题和标签，运行配置变更必须调用 [升级会话接口](https://ark.volcengine.com/region:cn-beijing/docs/upgrade-session-api)。`archived_at` 已有值（已归档）或 `status` 为 `terminated`（已终止）的 Session 不能更新或升级。

## 归档 Session

任务已经结束，需要释放运行资源但仍要保留 Session 配置和历史记录供查询时，调用 [归档会话](https://ark.volcengine.com/region:cn-beijing/docs/archive-session-api)。

归档前，确保 Session 处于 `idle`。如果 Session 正在运行，先发送中断事件，并等待当前任务结束。即使 Session 已经处于 `idle` 状态，若服务端检测到当前 Session 下存在状态为 `queued`（排队中）或 `running`（运行中）的未完成工具任务，也会拒绝归档；请等待工具任务结束或取消工具任务后重试。

如果 Session 绑定了独立沙箱实例，归档时须在请求体的 `sandbox.sandbox_id` 中传入当前绑定的实例 ID。请求体示例：

```json
{ "sandbox": { "sandbox_id": "sbi-example" } }
```

归档只终止 Session 的运行，不删除实例、实例文件系统或实例级 TOS 挂载。以下示例适用于未绑定独立沙箱实例的 Session。资源归属详见 [多个 Session 共用实例时的资源边界](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview#shared-sandbox-resource-boundaries)。

```Bash
curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/archive" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

归档成功后，平台开始回收会话运行资源，但 Session 配置和历史记录仍可查询。

`status` 为 `idle` 的 Session 归档成功后，`status` 变为 `terminated`（已终止），`archived_at` 记录首次进入该状态的时间。归档后的 Session 不能再更新、升级或写入事件。

除手动归档外，Session 连续处于 `idle` 达到 21 天后也会自动归档，状态同样变为 `terminated` 并记录 `archived_at`。

归档接口支持幂等调用。已终止 Session 重复归档时保留已有 `archived_at`；对于归档功能上线前已经终止且缺少 `archived_at` 的历史 Session，服务端不会用本次调用时间补写。重复归档也不会延长事件、Trace 记录以及图片、视频等媒体数据的保留期。需要长期保存时，应在对应数据到期前导出到自己的存储。

## 删除 Session

> **注意**

> **删除 Session 操作不可逆。** 删除会永久移除 Session 记录、所有事件和 Session 内置沙箱。如果 Session 绑定了独立沙箱实例，删除 Session 只会解除绑定，不会删除实例。

> `status` 为 `idle`（空闲）或 `terminated`（已终止）的 Session 可以直接删除。其他状态会返回 `InvalidAction`。如果 `status` 为 `running`（运行中），先发送 [中断事件](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)，等待 `status` 恢复为 `idle` 后再删除。`status` 为 `failed`（运行失败）的 Session 不能直接删除或归档；如果平台自动恢复为 `running` 或 `idle`，再按对应状态处理；长期失败请新建 Session。

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno \
  -X DELETE \
  -H "Authorization: Bearer $ARK_API_KEY"
```

## 数据保留与删除影响

Session 资源记录、完整事件、Trace 记录、图片和视频等媒体数据、沙箱状态以及 Agent 产物使用独立的保留策略。归档只改变 Session 的可用性和运行资源状态，不会统一延长这些数据的保留期：

| 对象                             | 默认保留与恢复规则                                                                                                                                                                         | 归档 Session 后                                                      | 删除 Session 后                                                               |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Session 资源记录                 | 除非显式删除，否则持续保留                                                                                                                                                                 | Session 配置记录仍可查询                                             | 资源记录不可再查询                                                            |
| Session 事件历史                 | 每条已持久化的完整事件默认保留 6 个月；`event_start` 和 `event_delta` 预览帧不写入历史                                                                                                     | 继续按原保留期保存，不因归档延长                                     | 该 Session 的事件全部删除                                                     |
| Trace 记录和图片、视频等媒体数据 | 分别遵循对应功能的保留期限                                                                                                                                                                 | 继续按各自保留期限处理，归档不会将这些数据改为永久保留               | 删除 Session 不表示外部存储中的相关数据会立即清理，仍以对应功能的保留规则为准 |
| Session 内置沙箱                 | Session 处于 `idle` 且尚未终止时，可以恢复文件系统、已安装软件包和沙箱中的临时文件。Session 连续处于 `idle` 达到 21 天后自动归档（进入 `terminated`，并记录 `archived_at`）                | Session 进入 `terminated`，平台开始回收运行资源                      | 内置沙箱及其中的临时状态被清理                                                |
| 独立沙箱实例                     | 实例按自己的到期设置（`ttl_seconds` 或 `expires_at`）和 `expiration_policy` 管理。详情请参见 [配置沙箱实例](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview)。 | 不因 Session 归档而回收                                              | 只终止该 Session 的运行，不删除实例、实例文件系统或实例级 TOS 挂载            |
| Agent 产物                       | 方舟默认存储只用于临时保存关联产物；写入自有 TOS Bucket 的对象遵循你配置的 Bucket 生命周期                                                                                                 | 默认存储中的关联产物随运行资源回收；自有 TOS Bucket 中的对象不受影响 | 默认存储中的关联产物被清理；自有 TOS Bucket 中的对象不受影响                  |

> **数据保留提示**

- > **独立资源不受 Session 删除影响**：删除 Session 时，方舟不会删除 Agent、Environment、Memory、Vaults、技能，也不会删除通过 Files API 独立上传的输入文件。这些对象是独立资源，需要按各自的生命周期管理。

- > **长期保存 Agent 产物**：如果需要长期保留 Agent 产物，在方舟默认存储中的关联产物被清理前，将产物写入自有 TOS Bucket；如果还需要保留事件记录，也要在事件到期前保存到自己的存储。产物存储的配置方法，详情请参见 [配置产物存储](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment#configure-output-storage)。

- > **延长 Session 内置沙箱状态保留期**：在当前 21 天保留期到期前发送一条 `content` 非空的 `user.message`。Session 完成本轮任务并再次进入 `idle` 后，平台重新计算 21 天保留期。省略 `content` 或传入空数组不会刷新保留期。

<a id="doc-2553725"></a>

---

## Session 事件流

> 来源：[https://docs.volcengine.com/docs/82379/2553725?lang=zh](https://docs.volcengine.com/docs/82379/2553725?lang=zh)

与 Managed Agents 的通信基于事件。接入时，先建立 SSE 并等待 `: ready`，再发送事件并接收完整事件，最后根据 `stop_reason` 判断结果。如需展示用量或记账，再读取累计用量快照。连接中断后，先建立新流，再通过历史事件接口补齐中断窗口。

> **说明**

> 需要基于 Session 记录生成分析报告时，使用会话分析，详情请参见 [会话分析](https://ark.volcengine.com/region:cn-beijing/docs/session-analysis)。会话分析不是事件流的一部分，不通过本页的 SSE 返回。

## 准备工作

开始前你需要：

- 具备 `ArkAgentDevAccess` 或更高权限的预设策略。按项目隔离权限时，需要具备 `ArkGlobalInitAccess` 和项目级 `ArkAgentDevAccess`，详情请参见 [使用 IAM 管理权限](https://ark.volcengine.com/region:cn-beijing/docs/use-iam-to-manage-permissions)。

- 已创建的 API Key，配置为环境变量 `ARK_API_KEY`，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)。仅有 `ArkAgentDevAccess` 权限的子账号无法创建 API Key，也无法查看 API Key 明文；使用这类账号时，请联系账号管理员获取可用的 API Key。

- 已创建的 Agent：详情请参见 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent)。

- 已创建的 Environment：详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

本章节示例的 Base URL 与鉴权方式详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

本地需要安装 `curl` 和 `jq`。

## 核心交互流程

以下流程适用于云端环境和自托管环境中的业务应用：

1. 通过 `GET /sessions/{session_id}/events/stream` 建立 SSE。

2. 等待服务端返回 `: ready`。

3. 通过 `POST /sessions/{session_id}/events` 发送 `user.message`。

4. 持续接收 `agent.*`、`session.*` 和 `span.*` 事件。

5. 仅在收到后续 `session.status_idle` 且 `stop_reason.type=end_turn` 时，将本轮判定为正常结束。

如需展示用量或记账，读取 `session.status_idle` 前返回的 `session.usage` 累计用量快照。`session.usage` 不是本轮完成判断条件。

> **说明**

> **不要先发送消息再建立 SSE。** SSE 只推送连接建立后产生的事件。先发送消息再建立 SSE，会漏掉连接建立前产生的实时事件，客户端还需要查询历史事件补齐。

> 调用 [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api) 接口并通过 `initial_events` 提交首个任务时，事件在创建响应返回前已开始投递，同样需要通过事件流接收，并补查建连前已产生的事件。

正常完成一轮任务时，事件按以下顺序流转：

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/session-turn-event-sequence.svg)

- 客户端先建立 SSE 并等待 `: ready`，再发送 `user.message`，避免漏掉连接建立前已经产生的事件。

- `session.status_running` 表示 Agent 已开始处理任务；`span.*` 和 `agent.thinking` 按任务执行过程产生，完整回复由 `agent.message` 返回。

- 本轮收尾时，服务端依次返回最后一个 `session.thread_status_idle`、`session.usage` 和 `session.status_idle`。无论 `stop_reason` 是什么，Session 进入 `idle` 前都会返回 `session.usage`。

- 收到 `agent.message` 或 `session.usage` 都不代表本轮结束。客户端继续读取事件，只有 `session.status_idle` 且 `stop_reason.type=end_turn` 表示正常结束。

如需直接复用完整实现，请参见 [运行完整示例](https://www.volcengine.com/docs/82379/2553725#complete-example) 。

## 理解事件通信

### 接口职责

根据不同用途选择对应接口：

| 接口                                       | 客户端动作                                         | 返回内容和限制                                               |
| ------------------------------------------ | -------------------------------------------------- | ------------------------------------------------------------ |
| `GET /sessions/{session_id}/events/stream` | 建立 SSE 并等待 `: ready`，实时接收 Session 事件   | 只推送连接建立后产生的事件，不回放历史事件                   |
| `POST /sessions/{session_id}/events`       | 发送 `user.*` 或 `system.message` 事件             | HTTP 200 只表示事件已受理，不表示 Agent 已处理或本轮已结束   |
| `GET /sessions/{session_id}/events`        | 分页查询已持久化的完整事件，用于历史查看和断线补查 | 不包含 `event_start`、`event_delta` 预览帧，也不提供实时推送 |
| `GET /sessions/{session_id}`               | 查询 Session 最新状态、累计用量和配置快照          | 不返回完整事件历史或 Agent 回复内容                          |

### 事件模型

事件类型遵循 `{domain}.{action}` 命名约定。先根据事件域判断方向和职责，再根据完整的 `type` 读取对应结构。

| 事件域                     | 方向                 | 说明                                                                |
| -------------------------- | -------------------- | ------------------------------------------------------------------- |
| `user.*`、`system.message` | 客户端发送至 Session | 提交用户消息、动态系统提示词、中断、工具确认或工具结果              |
| `agent.*`                  | Session 发送至客户端 | 返回消息、思考过程、工具调用和主子线程通信事件                      |
| `session.*`                | Session 发送至客户端 | 返回 Session 或子线程的运行、等待、重调度、终止、错误状态和累计用量 |
| `span.*`                   | Session 发送至客户端 | 返回模型调用的过程和结果                                            |

每个完整事件都包含 `id`、`type` 和 `processed_at`。`processed_at` 为 `null` 时，表示事件已进入队列但尚未完成处理。完整事件类型、字段、取值和嵌套结构，详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

### 多线程会话的事件范围

在多智能体会话中，Session 事件流除返回会话主线程的事件外，还返回以下需要在 Session 层统一观察或处理的事件：

- 子线程创建和状态变化。

- Main Agent 与 Subagent 之间用于委派、汇报和补充要求的协作消息。

- Subagent 发起的自定义工具调用和需要客户端处理的工具授权事件。

线程相关事件通过 `session_thread_id` 标识所属 Thread。Subagent 的思考、普通回复、工具结果、Span 和预览帧不在 Session 事件流中完整展开，需要通过 [查询线程事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-thread-events-api) 或 [流式获取线程事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-thread-events-api) 查询。

断线补查时，先使用 Session 事件列表补齐 Session 层事件。需要还原某个子线程的完整执行过程时，再按 `session_thread_id` 查询该 Thread 的事件并按事件 ID 去重。不要根据相邻事件、智能体名称或到达时间猜测事件归属。

### 运行环境差异

两种环境中的业务应用共用 Session Events API。Environment 类型只改变主 Agent 的 Bash 和文件工具的执行位置，不改变其他工具的执行方：

| 对比项                                                      | 云端环境                                          | 自托管环境                                                    |
| ----------------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------------------- |
| Session 事件                                                | 业务应用建立 Session SSE 并发送事件               | 业务应用建立 Session SSE 并发送事件                           |
| 主 Agent 的 `bash`、`read`、`write`、`edit`、`glob`、`grep` | 方舟云沙箱执行，通过 `agent.tool_result` 返回结果 | 企业 Worker 和 Sandbox 执行，通过 `user.tool_result` 回传结果 |
| `web_fetch`、`web_search` 和多模态工具                      | 方舟侧执行                                        | 方舟侧执行                                                    |
| MCP 工具                                                    | 方舟侧执行                                        | 方舟侧执行                                                    |
| 自定义工具                                                  | 业务应用执行                                      | 业务应用执行                                                  |
| 额外链路                                                    | 无                                                | Worker Poll/Ack Work、建立 Worker SSE 并维持 Heartbeat        |

自托管环境中，业务应用不直接调用 Work API。Worker 的部署与运行机制，详情请参见 [配置并运行自托管环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-self-hosted-environment)。

## 发送事件

客户端通过 `POST /sessions/{session_id}/events` 向 Session 发送 `user.message` 事件，`content` 是一个块数组，可混合文本（`text`）、图片（`image`）、文档（`document`）、视频（`video`）四类块。

- 图片 `image` 的 `source.type` 支持三种：`base64`（内联 base64，需带 `media_type`）、`url`（公网可访问 URL）、`file`（已上传文件 ID，字段为 `file_id`）。

- 文档 `document` 的 `source.type` 支持四种：`file`（已上传文件 ID）、`url`（公网可访问 URL）、`base64`（内联 base64，需带 `media_type`）、`text`（直接内联纯文本，`media_type: text/plain` + `data` 字段）；可选 `title` 与 `context` 字段为文档附加标题与背景说明。

- 视频 `video` 的 `source.type` 支持三种：`base64`（内联 Base64，需带 `media_type` 和 `data`）、`url`（公网可访问 URL）、`file`（已上传视频文件 ID，字段为 `file_id`）。三种来源均可通过 `fps` 设置抽帧频率，取值范围为 0.2～5。

- 同一请求的 `content` 数组可混合多个图片、文档或视频块。

- 如需为当前轮次动态追加系统提示词，可在 `events` 数组里 `user.message` 后紧跟一个 `system.message`，详情请参见 [动态系统提示词](https://www.volcengine.com/docs/82379/2553725#dynamic-system-prompt)。

### 常见内容组合示例

**纯文本**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [{
      "type": "user.message",
      "content": [{"type": "text", "text": "帮我分析这份销售数据，找出 Q2 异常"}]
    }]
  }'
```

**文本 + 图片（URL）**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [{
      "type": "user.message",
      "content": [
        {"type": "text", "text": "看下这张趋势图哪里不对"},
        {"type": "image", "source": {"type": "url", "url": "https://cdn.example.com/q2-trend.png"}}
      ]
    }]
  }'
```

**文本 + 图片（base64）**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [{
      "type": "user.message",
      "content": [
        {"type": "text", "text": "看下这张趋势图哪里不对"},
        {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": "iVBORw0KGgoAAAANSUhEUgAA..."}}
      ]
    }]
  }'
```

**文本 + 图片（file_id）**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [{
      "type": "user.message",
      "content": [
        {"type": "text", "text": "看下这张趋势图哪里不对"},
        {"type": "image", "source": {"type": "file", "file_id": "file_img_abc123"}}
      ]
    }]
  }'
```

**文本 + 文档（file_id）**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [{
      "type": "user.message",
      "content": [
        {"type": "text", "text": "总结这份审计报告的关键风险"},
        {"type": "document", "title": "Q2 审计报告.pdf", "context": "Big4 出具的内部审计稿件", "source": {"type": "file", "file_id": "file_pdf_xxx"}}
      ]
    }]
  }'
```

**文本 + 文档（内联纯文本）**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [{
      "type": "user.message",
      "content": [
        {"type": "text", "text": "帮我重写下面这段说明，更技术化一点"},
        {"type": "document", "title": "原稿", "source": {"type": "text", "media_type": "text/plain", "data": "本系统提供数据分析能力，包括但不限于报表生成、异常检测..."}}
      ]
    }]
  }'
```

**文本 + 文档（base64 PDF）**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [{
      "type": "user.message",
      "content": [
        {"type": "text", "text": "提取这份合同里的关键条款"},
        {"type": "document", "title": "framework-agreement.pdf", "source": {"type": "base64", "media_type": "application/pdf", "data": "JVBERi0xLjQKJaqr..."}}
      ]
    }]
  }'
```

**文本 + 文档（URL）**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [{
      "type": "user.message",
      "content": [
        {"type": "text", "text": "把这份文档总结成 5 点"},
        {"type": "document", "title": "公司年报", "source": {"type": "url", "url": "https://investor.example.com/annual-2025.pdf"}}
      ]
    }]
  }'
```

**文本 + 多附件混合**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [{
      "type": "user.message",
      "content": [
        {"type": "text", "text": "结合这份文字稿和两张图给我一份完整分析"},
        {"type": "document", "source": {"type": "file", "file_id": "file_doc_01"}},
        {"type": "image", "source": {"type": "file", "file_id": "file_img_01"}},
        {"type": "image", "source": {"type": "file", "file_id": "file_img_02"}}
      ]
    }]
  }'
```

请求体的 `events` 字段是事件数组，服务端按入队顺序串行处理。

### 运行中继续发送消息

Session 处于 `running` 状态时，你仍可以继续发送 `user.message`。服务端会先接收事件，等当前回复结束、工具调用返回或当前回合结束后再处理后续消息。

这种设计适合连续对话、实时追加约束、长任务中补充材料等场景。客户端不需要为了发送下一条消息轮询等待 `idle`，但仍需要通过 SSE 观察事件处理进度：

- HTTP 响应成功只表示事件已被服务端接收，不表示 Agent 已经处理完这条消息。

- 返回事件的 `processed_at` 为 `null` 时，表示该事件仍在队列中，等待前序事件处理完成。

- 多条排队消息可能在后续一次模型请求中合并处理，Agent 不一定为每条消息生成一条独立回复。

- 如果待处理队列已满，接口会返回 HTTP 409。此时不要快速重试，应等待 Agent 消费队列，或按业务需要发送 `user.interrupt` 中断当前执行。

### 动态系统提示词

除了在 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent) 时配置的固定系统提示词，客户端还可以在发送 `user.message` 的同一请求末尾追加一个 `system.message`，为当前轮次动态注入额外指令；固定系统提示词、运行时 `system.message` 与用户消息拼接后一起送入模型。

| 对比项 | Agent 定义的系统提示词                           | 运行时 **system.message** 事件            |
| ------ | ------------------------------------------------ | ----------------------------------------- |
| 位置   | 创建 Agent 时设置                                | 发 Events 时传入                          |
| 生效   | 创建 Session 时拼入，整个 Session 生命周期内固定 | 每次发送后追加到 Session 的系统角色上下文 |

同一请求需要区分 API 提交顺序和模型上下文顺序：

| 阶段                       | 顺序                                                                                        | 说明                                                                      |
| -------------------------- | ------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| API 请求中的 `events` 数组 | 先发送 `user.message`，再发送 `system.message`                                              | `system.message` 必须紧跟在 `user.message` 后面，并且是数组的最后一个元素 |
| 进入模型前的上下文         | 依次为 Agent 系统提示词、历史 `system.message`、本轮 `system.message` 和本轮 `user.message` | 服务端先将本轮 `system.message` 追加到系统角色上下文，再发起本轮模型调用  |

模型上下文实际展开如下，省略普通会话历史。

| 轮次 | 上下文展开                                                                           |
| ---- | ------------------------------------------------------------------------------------ |
| 首轮 | `[Agent 系统提示词] [首轮 system.message] [首轮 user.message]`                       |
| 次轮 | `[Agent 系统提示词] [首轮 system.message] [次轮 system.message] [次轮 user.message]` |

`system.message` 按追加（append\-only）语义写入 Session 的系统角色上下文，不支持替换或清空。后续每次模型调用都会携带该 Session 内全部历史 `system.message` 内容。需要重置系统提示词时，必须新建 Session。

单独发送 `system.message`、未紧跟 `user.message` 或未放在 `events` 数组末尾，都会返回 HTTP 400 `InvalidPayload`。

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {"type": "user.message", "content": [{"type": "text", "text": "我的订单 #1234 到哪了？"}]},
      {"type": "system.message", "content": [{"type": "text", "text": "你是 ACME 的客服助手，必须使用可用工具查询订单；绝对不能泄露内部客户 ID。"}]}
    ]
  }'
```

请求成功返回 HTTP 200，响应 `data` 数组按入参顺序包含服务端已受理的事件。

## 接收并处理事件

业务应用通过已经建立的 SSE 连接接收完整事件，并根据 `type` 更新状态、展示回复或进入对应分支。`agent.message`、`agent.thinking` 和 `agent.tool_result` 等完整事件会写入事件历史；客户端应记录事件 ID，用于断线补查时去重。

### 展示预览内容

需要在完整消息生成前更新界面时，通过 `event_deltas` 指定要预览的事件类型。当前支持 `agent.message` 和 `agent.thinking`：

多值可以重复传入，例如 `?event_deltas=agent.message&event_deltas=agent.thinking`；也可以使用逗号分隔，例如 `?event_deltas=agent.message,agent.thinking`。

> **说明**

> 参数名必须写为 `event_deltas`，不要写成 `event_deltas[]`。服务端会忽略未知参数名和不支持的事件类型，并继续返回 HTTP 200；客户端应根据是否收到对应的 `event_start` 和 `event_delta` 判断预览订阅是否生效。

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/event-preview-assembly-sequence.svg)

- **预览开始**：事件 `event_start` 标识一个预览事件开始，并给出完整事件将使用的 ID。

- **预览增量**：事件 `event_delta` 按 `event_id` 和内容块 `index` 追加增量内容，同一事件可以返回多次。

- **预览帧标识**：预览帧不带顶层 `id` 和 `processed_at`；使用 `event_start.event.id` 或 `event_delta.event_id` 关联最终完整事件。

- **完整事件**：事件 `agent.message` 或 `agent.thinking` 返回最终完整内容。

预览帧不写入事件历史，也可能在连接中断时不完整。界面可以使用预览帧实时更新，持久化和业务判断应以完整事件为准。参数写法和响应格式，详情请参见 [流式获取会话事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api)。

### 判断本轮结果

不要使用 HTTP 响应成功、`agent.message` 或 SSE 连接关闭作为本轮结束条件。客户端应继续读取状态事件，并根据以下结果处理：

Session 即将进入 `idle` 时，服务端会先返回 `session.usage`，再返回 `session.status_idle`。`session.usage` 只提供最新累计用量，不提供本轮处理结果；无论 `stop_reason` 为 `end_turn`、`requires_action` 还是 `retries_exhausted`，都应继续读取后续状态事件。

| 状态事件                     | 停止原因            | 客户端动作                                            |
| ---------------------------- | ------------------- | ----------------------------------------------------- |
| `session.status_idle`        | `end_turn`          | 本轮正常结束，可以发送下一条消息                      |
| `session.status_idle`        | `requires_action`   | 本轮尚未结束，根据 `event_ids` 回传工具确认或工具结果 |
| `session.status_idle`        | `retries_exhausted` | 当前轮次重试次数已用尽；本轮结束，但仍可发送新的输入  |
| `session.status_rescheduled` | 不适用              | 方舟正在自动恢复，继续监听，不要重复发送原事件        |
| `session.status_terminated`  | 不适用              | Session 已进入最终状态，停止发送事件                  |
| `session.deleted`            | 不适用              | Session 已被删除，结束事件流，不要重连或发送事件      |

收到 `session.error` 时，还需要检查 `error.retry_status.type`：

- **`retrying`**：服务端正在自动重试，继续监听。

- **`exhausted`**：当前轮次重试耗尽，等待对应的 `session.status_idle`。

- **`terminal`**：Session 将进入终止状态，停止发送新事件。

完整状态迁移，详情请参见 [管理 Session](https://ark.volcengine.com/region:cn-beijing/docs/manage-session)。

### 处理工具确认

当工具权限策略要求执行前确认时，按以下步骤解除 `requires_action`：

1. 接收 `agent.tool_use` 或 `agent.mcp_tool_use` 事件。

2. 接收 `session.status_idle`，确认 `stop_reason.type=requires_action`。

3. 遍历 `stop_reason.event_ids`，为每个待处理事件发送一条 `user.tool_confirmation`。将事件 ID 原样填入 `tool_use_id`，并将 `result` 设置为 `allow` 或 `deny`。

4. 所有需要处理的确认事件处理完成后，Session 返回 `session.status_running` 并继续当前任务。

拒绝工具调用时，可以通过 `deny_message` 返回具体原因。Agent 会据此选择其他工具、降级处理，或说明无法继续执行。此阶段不要发送新的 `user.message` 替代确认。

工具权限策略的配置方法，详情请参见 [工具权限策略](https://ark.volcengine.com/region:cn-beijing/docs/tool-permission-policy)。

## 断线重连与历史补查

SSE 接口不支持从断点自动续传。要补齐中断期间产生的事件，按以下顺序处理：

1. 调用 `GET /sessions/{session_id}/events/stream` 打开新的事件流，并等待 `: ready`。

2. 调用 `GET /sessions/{session_id}/events` 查询历史事件。首次请求省略 `page`。

3. 响应包含 `next_page` 时，将该值原样作为下一次请求的 `page`，直到不再返回 `next_page`。

4. 按事件 ID 合并历史事件和新事件流中的实时事件，跳过已经处理的事件。

收到 `session.deleted` 表示 Session 已被删除，不属于可恢复的连接中断。此时结束事件流，不要重连或补查历史。

必须先建立新流再查询历史，并按事件 ID 去重。本页的 [完整示例](https://www.volcengine.com/docs/82379/2553725#complete-example) 实现了该顺序和事件去重。

## 运行完整示例

以下 `run_session_turn` 函数串联 SSE 建连、事件发送、结果判断和断线补查。SSE 意外断开时，函数先建立新流，再分页查询历史事件，并按事件 ID 去重。

完整 cURL 函数

```Bash
run_session_turn() (
  local session_id="$1"
  local user_text="$2"
  local stream_dir
  local stream_pipe=""
  local stream_error
  local stream_pid=""
  local stream_number=0
  local stream_ready=false
  local seen_ids_file
  local events_payload
  local turn_done=false
  local result_code=1
  local message_count=0
  local reconnect_count=0
  local max_reconnects="${ARK_MAX_SSE_RECONNECTS:-3}"
  local max_history_pages="${ARK_MAX_HISTORY_PAGES:-100}"
  local line
  local data

  : "${ARK_BASE_URL:?Set ARK_BASE_URL before calling run_session_turn}"
  : "${ARK_API_KEY:?Set ARK_API_KEY before calling run_session_turn}"
  : "${session_id:?Pass a Session ID as the first argument}"
  : "${user_text:?Pass a user message as the second argument}"
  command -v curl >/dev/null || {
    printf 'curl is required.\n' >&2
    return 1
  }
  command -v jq >/dev/null || {
    printf 'jq is required.\n' >&2
    return 1
  }
  [[ $max_reconnects =~ ^[0-9]+$ ]] || {
    printf 'ARK_MAX_SSE_RECONNECTS must be a non-negative integer.\n' >&2
    return 1
  }
  [[ $max_history_pages =~ ^[1-9][0-9]*$ ]] || {
    printf 'ARK_MAX_HISTORY_PAGES must be a positive integer.\n' >&2
    return 1
  }

  stream_dir=$(mktemp -d) || {
    printf 'Failed to create a temporary directory for the SSE stream.\n' >&2
    return 1
  }
  stream_error="$stream_dir/stream-error.log"
  seen_ids_file="$stream_dir/seen-event-ids"
  : >"$stream_error"
  : >"$seen_ids_file"

  stop_stream() {
    exec 3<&- || true
    if [[ -n $stream_pid ]] && kill -0 "$stream_pid" 2>/dev/null; then
      kill "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pid ]]; then
      wait "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pipe ]]; then
      rm -f "$stream_pipe"
    fi
    stream_pid=""
    stream_pipe=""
  }

  cleanup_stream() {
    stop_stream
    rm -rf "$stream_dir"
  }
  trap cleanup_stream EXIT

  start_stream() {
    stop_stream
    stream_number=$((stream_number + 1))
    stream_pipe="$stream_dir/events-$stream_number"
    stream_ready=false

    if ! mkfifo "$stream_pipe"; then
      printf 'Failed to create the SSE pipe at %s.\n' "$stream_pipe" >&2
      return 1
    fi

    curl -sS -N --fail-with-body --max-time 600 \
      "$ARK_BASE_URL/sessions/$session_id/events/stream" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      -H "Accept: text/event-stream" >"$stream_pipe" 2>>"$stream_error" &
    stream_pid=$!
    exec 3<"$stream_pipe"

    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": ready" ]]; then
        stream_ready=true
        break
      fi
    done

    if [[ $stream_ready != true ]]; then
      printf 'SSE stream closed before it was ready.\n' >&2
      if [[ -s $stream_error ]]; then
        tail -n 1 "$stream_error" >&2
      fi
      return 1
    fi
  }

  event_seen() {
    local event_id="$1"
    [[ -n $event_id ]] && grep -Fqx -- "$event_id" "$seen_ids_file"
  }

  remember_event() {
    local event_id="$1"
    if [[ -n $event_id ]] && ! event_seen "$event_id"; then
      printf '%s\n' "$event_id" >>"$seen_ids_file"
    fi
  }

  process_event() {
    local event_json="$1"
    local event_id
    local event_type
    local stop_reason
    local retry_status
    local pending_ids

    event_id=$(jq -r '.id // empty' <<<"$event_json" 2>/dev/null || true)
    if event_seen "$event_id"; then
      return 0
    fi
    remember_event "$event_id"

    event_type=$(jq -r '.type // empty' <<<"$event_json" 2>/dev/null || true)
    case "$event_type" in
      agent.message)
        jq -r '.content[]? | select(.type == "text") | .text' <<<"$event_json"
        message_count=$((message_count + 1))
        ;;
      agent.tool_use | agent.mcp_tool_use | agent.custom_tool_use)
        printf '[tool] %s\n' "$(jq -r '.name // .type' <<<"$event_json")"
        ;;
      session.error)
        retry_status=$(jq -r '.error.retry_status.type // empty' <<<"$event_json")
        printf '[error] %s: %s\n' \
          "$(jq -r '.error.type // "unknown_error"' <<<"$event_json")" \
          "$(jq -r '.error.message // "No error message returned."' <<<"$event_json")" >&2
        case "$retry_status" in
          retrying)
            printf '[session] The service is retrying automatically.\n' >&2
            ;;
          exhausted)
            printf '[session] Retries were exhausted for this turn.\n' >&2
            ;;
          terminal)
            printf '[session] The Session cannot continue after this error.\n' >&2
            ;;
          *)
            printf '[session] Unknown error retry status: %s\n' "$retry_status" >&2
            result_code=4
            turn_done=true
            ;;
        esac
        ;;
      session.status_rescheduled)
        printf '[session] The Session was rescheduled; continue waiting.\n' >&2
        ;;
      session.status_idle)
        stop_reason=$(jq -r '.stop_reason.type // empty' <<<"$event_json")
        case "$stop_reason" in
          end_turn)
            if ((message_count == 0)); then
              printf 'The turn ended without an agent.message event.\n' >&2
              result_code=5
            else
              printf '[session] end_turn\n' >&2
              result_code=0
            fi
            turn_done=true
            ;;
          requires_action)
            pending_ids=$(jq -r '.stop_reason.event_ids // [] | join(",")' <<<"$event_json")
            printf '[session] requires_action: %s\n' "$pending_ids" >&2
            result_code=2
            turn_done=true
            ;;
          retries_exhausted)
            printf '[session] retries_exhausted\n' >&2
            result_code=3
            turn_done=true
            ;;
          *)
            printf 'Unknown session.status_idle stop_reason: %s\n' "$stop_reason" >&2
            result_code=5
            turn_done=true
            ;;
        esac
        ;;
      session.deleted)
        printf '[session] deleted\n' >&2
        result_code=4
        turn_done=true
        ;;
      session.status_terminated)
        printf '[session] terminated\n' >&2
        result_code=4
        turn_done=true
        ;;
    esac
  }

  read_history() {
    local mode="$1"
    local page=""
    local page_count=0
    local response
    local event_json

    while :; do
      page_count=$((page_count + 1))
      if ((page_count > max_history_pages)); then
        printf 'History recovery exceeded %s pages.\n' "$max_history_pages" >&2
        return 1
      fi

      if [[ -n $page ]]; then
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc" \
          --data-urlencode "page=$page") || return 1
      else
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc") || return 1
      fi

      while IFS= read -r event_json; do
        [[ -n $event_json ]] || continue
        if [[ $mode == "seed" ]]; then
          remember_event "$(jq -r '.id // empty' <<<"$event_json")"
        else
          process_event "$event_json"
          [[ $turn_done == true ]] && break
        fi
      done < <(jq -c '.data[]?' <<<"$response")

      [[ $turn_done == true ]] && return 0
      page=$(jq -r '.next_page // empty' <<<"$response")
      [[ -n $page ]] || return 0
    done
  }

  if ! start_stream; then
    return 1
  fi

  # Mark existing history so reconnect recovery only emits this turn.
  if ! read_history seed; then
    printf 'Failed to read the Session history before sending the message.\n' >&2
    return 1
  fi

  events_payload=$(jq -n --arg text "$user_text" \
    '{events: [{type: "user.message", content: [{type: "text", text: $text}]}]}')

  curl -sS --fail-with-body \
    "$ARK_BASE_URL/sessions/$session_id/events" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$events_payload" >/dev/null || return 1

  while [[ $turn_done != true ]]; do
    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": server draining, reconnect" ]]; then
        break
      fi
      [[ $line == data:* ]] || continue
      data=${line#data:}
      data=${data# }
      process_event "$data"
      [[ $turn_done == true ]] && break
    done

    [[ $turn_done == true ]] && break
    if ((reconnect_count >= max_reconnects)); then
      printf 'SSE reconnect limit reached before the turn finished.\n' >&2
      return 1
    fi

    reconnect_count=$((reconnect_count + 1))
    printf '[session] Reconnecting SSE and recovering history (%s/%s).\n' \
      "$reconnect_count" "$max_reconnects" >&2

    # Open the replacement stream first, then recover the disconnect window.
    if ! start_stream; then
      return 1
    fi
    if ! read_history recover; then
      printf 'Failed to recover Session history after reconnecting.\n' >&2
      return 1
    fi
  done

  return "$result_code"
)
```

配置鉴权信息和已有 Session ID，然后调用函数：

```bash
export ARK_API_KEY="<ARK_API_KEY>"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
export SESSION_ID="<SESSION_ID>"

run_session_turn \
  "$SESSION_ID" \
  "总结当前工作目录中的 README，并列出三个要点。"
```

正常完成时，函数输出完整的 `agent.message`，并以状态码 `0` 退出。其他结果使用非零状态码：

| 状态码 | 结果                                                 | 处理方式                                 |
| ------ | ---------------------------------------------------- | ---------------------------------------- |
| `0`    | `end_turn`，且已收到 `agent.message`                 | 本轮正常结束                             |
| `2`    | `requires_action`                                    | 根据输出的事件 ID 回传工具确认或工具结果 |
| `3`    | `retries_exhausted`                                  | 当前轮次失败，可以修正输入后重新发送     |
| `4`    | Session 终止、被删除或发生不可恢复错误               | 停止向当前 Session 发送事件              |
| `5`    | 状态事件缺少有效停止原因，或正常结束前未收到完整回复 | 查询历史事件和错误信息后再决定是否重试   |

## 中断和继续使用 Session

### 中断 Session

客户端发送 `user.interrupt` 事件可中断 Agent 当前执行。中断会清空尚未被调度的待处理消息，避免旧消息在中断后继续触发模型调用。

如果你只是补充当前任务的信息，直接继续发送 `user.message` 即可，消息会按队列顺序处理；如果你要放弃当前执行并切换到新任务，先发送 `user.interrupt`，等 Session 回到 `idle` 后再发送新的 `user.message`：

**Curl**

```Bash
# 第一步：发送中断事件
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"events": [{"type": "user.interrupt"}]}'

# 第二步：等 Session 回到 idle 后（收到 session.status_idle 事件），发送新消息
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260701120100-klmno/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [{
      "type": "user.message",
      "content": [{"type": "text", "text": "Instead, focus on fixing the bug in line 42."}]
    }]
  }'
```

### 继续使用空闲 Session

在 Session 仍处于 `idle` 且尚未终止时，按 [发送消息](https://www.volcengine.com/docs/82379/2553725#send-message) 流程发送包含真实任务内容的 `user.message`，Session 会从 `idle` 变为 `running`。

如果需要继续保留沙箱状态，在当前期限到期前发送一条 `content` 非空的 `user.message`。Session 完成本轮任务并再次进入 `idle` 后，平台重新计算 21 天保留期；到期后 Session 自动归档。省略 `content` 或传入空数组不会刷新保留期。

需要长期保留事件和 Agent 产物时，将必要数据保存到自己的存储。保留与删除影响，详情请参见 [数据保留与删除影响](https://ark.volcengine.com/region:cn-beijing/docs/manage-session#checkpoint-retention)。

## 观测与排查

### 跟踪用量

根据统计范围选择对应事件：

- **Session 累计用量**：读取 `session.usage` 事件的 `usage`。该事件在 Session 每次进入 `idle` 前返回最新累计快照；如需计算本轮增量，将本次快照减去上一次 `session.usage` 快照。

- **单次模型请求用量**：读取 `span.model_request_end` 事件的 `model_usage`，用于分析某次模型调用的 token 消耗和推理速度。

以下 `session.usage` 示例包含会话累计运行时长、模型 token、服务端搜索请求次数和视频生成用量：

```jsonc
{
  "id": "sevt-usg-sevt-yyyyMMddHHmmss-e5f6****6g",
  "type": "session.usage",
  "processed_at": "2026-09-26T14:30:29.220Z",
  "usage": {
    "active_seconds": 147.661,
    "cache_creation": {
      "ephemeral_1h_input_tokens": 0,
      "ephemeral_5m_input_tokens": 0,
    },
    "cache_read_input_tokens": 271227,
    "input_tokens": 381008,
    "output_tokens": 7774,
    "server_tool_use": {
      "general_search_requests": 1,
      "visual_search_requests": 1,
      "video_generate": [
        {
          "name": "doubao-seedance-2-5",
          "id": "ep-20261110000000-abcde",
          "requests": 1,
          "tokens": 108900,
        },
      ],
      "web_fetch_requests": 0,
      "web_search_requests": 2,
    },
  },
}
```

`server_tool_use.video_generate` 是内置 `video_generate` 工具按模型分组的累计用量。各字段含义如下：

- **`name`**：工具配置中的模型名，例如 `doubao-seedance-2-5`。

- **`id`**：实际调用的模型或推理接入点 ID。

- **`requests`**：上游成功完成且返回用量的任务数。

- **`tokens`**：上游返回的视频生成 token 总耗用量。

没有生视频用量时，不返回 `video_generate` 字段。

`session.usage` 事件中的 `input_tokens` 是输入 token 总数，包含缓存读取和缓存写入的部分；`cache_read_input_tokens` 是其中命中提示词缓存的部分。`cache_creation.ephemeral_1h_input_tokens` 和 `cache_creation.ephemeral_5m_input_tokens` 当前固定返回 `0`，不能用于判断会话是否创建缓存，也不能据此计算未缓存输入。

`span.model_request_end.model_usage` 中的 `cache_creation_input_tokens` 返回单次模型请求实际写入提示词缓存的输入 token 数，与 `session.usage` 中的占位字段不同。

`session.usage.id` 由对应的 `session.status_idle` 事件 ID 生成，格式为 `sevt-usg-<idle_event_id>`；两条事件的 `processed_at` 相同。客户端应保留服务端返回顺序，不要仅按 `processed_at` 排序或去重。`usage.active_seconds` 是 Session 实际处于运行状态的累计秒数：每次 Session 从运行中（`running`）回到空闲（`idle`）或结束（`terminated`）时，系统才把这次运行的时长累加进去；Session 当前还在运行的时间暂不计入。

需要查询服务端记录的最新累计用量和时长时，调用 `GET /sessions/{session_id}` 读取 Session 的 `usage` 和 `stats`；需要按线程排查消耗和启动耗时时，调用 `GET /sessions/{session_id}/threads/{thread_id}` 读取当前线程的 `usage` 和 `stats`。存量 Session 的统计完整性边界，详情请参见 [管理 Session](https://ark.volcengine.com/region:cn-beijing/docs/manage-session) 。

`span.model_request_end` 携带的 `model_usage` 只记录本次模型请求：

```json
{
  "id": "sevt-mre-01",
  "type": "span.model_request_end",
  "processed_at": "2026-05-31T16:00:02.100Z",
  "model_request_start_id": "sevt-mrs-01",
  "is_error": false,
  "model_usage": {
    "input_tokens": 1820,
    "output_tokens": 42,
    "cache_creation_input_tokens": 0,
    "cache_read_input_tokens": 0,
    "speed": "standard"
  }
}
```

`model_usage` 字段含义：

- **`input_tokens`**：本次请求的输入 token 总数，包含缓存读取和缓存写入的部分。

- **`output_tokens`**：本次请求的输出 token 总数。

- **`cache_read_input_tokens`**：本次请求输入中命中提示词缓存的部分，已包含在 `input_tokens` 内。

- **`cache_creation_input_tokens`**：本次请求写入提示词缓存的部分，已包含在 `input_tokens` 内；未写入缓存时返回 `0`。

- **`speed`**：本次请求速度档位。

### 控制台可观测性

控制台 [Managed Agents](https://ark.volcengine.com/region:cn-beijing/managedAgents) 提供 Session 的可视化时间线视图：

- **Session 列表**：全部 Session 及其状态、创建时间、模型。

- **追踪视图**：Session 内事件按时间排序展示，仅对开发者与管理员可见。

- **工具执行**：每次工具调用及其结果。

### 调试技巧

- **关注 ** **`session.error`**：根据 `error.retry_status.type` 判断服务端会重试、结束当前轮次还是终止 Session。

- **检查工具结果**：失败的工具调用通常解释了 Agent 异常行为的原因。

- **跟踪 token 用量**：监控消耗以优化提示并降低成本。

<a id="doc-2885947"></a>

---

## 会话分析

> 来源：[https://docs.volcengine.com/docs/82379/2885947?lang=zh](https://docs.volcengine.com/docs/82379/2885947?lang=zh)

Session 运行结束后，通常需要确认任务是否完成、问题出在哪一步、结论依据是什么。直接阅读事件流和轨迹，信息量大、口径不一致、证据分散，验收和复盘成本较高。会话分析在发起时固定 Session 的记录范围，生成一份带证据的结构化报告，并支持追问、更新和历史版本，适用于任务验收、失败复盘、回归排查和团队评审。需要实时接收 Agent 回复、自行判断每一步结果时，使用 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)；需要一份带结论、证据和追问的分析报告时，使用会话分析。

> **说明**

- > 报告只覆盖发起分析时已有的记录。会话之后产生的新记录，需要更新分析才会纳入。

- > 分析不影响被分析的 Session，Session 可以继续运行。

- > 执行记录会上传云端，仅用于本功能，不用于模型训练。

- > 生成报告、更新分析和每次追问都会分别计算消耗的 Token。

- > 源 Session 删除或授权撤回后，已有报告转为只读。

## 在控制台分析会话

在火山方舟控制台的 **Managed Agents** \> **Sessions** 页面打开 Session 详情，点击 **轨迹** 右侧的 **分析** 标签。首次使用需在 **数据使用说明** 中点击 **同意并开始** 完成授权。

### 发起分析

1. 选择分析维度。默认 **根据对话自动制定**；也可以选择 **手动选择**，按本次要确认的问题勾选维度。

2. 填写关注点。关注点用于告诉分析 Agent 本次最想确认什么，例如“交付是否满足验收标准”或“失败是否由工具超时导致”；关注点不会覆盖原始要求。

3. 点击 **开始分析**。无分析记录时显示初始页，不自动运行；已有记录时恢复上次查看的分析记录及状态。

   ![图片](https://asset.ark-doc-resources.cn/images/console/session-analysis-start.png)

手动选择时可参考以下维度：

| 维度           | 维度 ID             | 适用场景                                        |
| -------------- | ------------------- | ----------------------------------------------- |
| 任务完成情况   | `task_completion`   | 验收任务是否完成，判断交付是否满足要求          |
| Skill使用      | `skills`            | 排查 Skill 是否被正确调用，调用过程是否符合预期 |
| 工具调用与错误 | `tools`             | 排查工具调用失败、参数错误或结果异常            |
| 性能与用量     | `performance_usage` | 排查耗时、Token 用量或模型调用次数异常          |

发起时，服务端会固定该 Session 当前的记录、材料和设置。进行中的 Session 只分析发起截点前已经返回的记录，尚未返回的执行不会被判定为失败。同一完整输入同时只生成一份报告；同次请求重发会复用原任务；新的分析操作遇到同输入任务进行中时，控制台会提示稍后再试。

分析期间可以离开页面，分析在后台继续；离开、切换 Tab 或刷新不会取消分析。点击 **停止分析** 后，状态会先进入停止中，确认执行停止后才会变为已停止。停止分析不影响业务 Session。

![图片](https://asset.ark-doc-resources.cn/images/console/session-analysis-progress.png)

### 阅读报告与证据

报告先给出结论，再展开明细。报告分为任务结果、问题清单、判定明细和耗时与用量。先看任务结果和问题清单，再按需展开判定明细和证据；各部分的含义和使用方式见 [解读报告](https://www.volcengine.com/docs/82379/2885947#report-interpretation)。

![图片](https://asset.ark-doc-resources.cn/images/console/session-analysis-report.png)

判定结果有四种：

| 判定     | 含义                             |
| -------- | -------------------------------- |
| 通过     | 记录表明满足要求                 |
| 未通过   | 记录表明不满足要求               |
| 证据不足 | 记录中缺少判断依据，需要自行核验 |
| 不适用   | 本次会话不涉及该检查项           |

报告提示 **基于部分执行记录生成** 时，展开 **报告局限与证据缺口** 查看缺少哪些记录；先确认缺口，再决定是否更新分析。

点击问题或判定后的 **证据** 会打开只读证据卡片，查看分析时固定的原文、轮次、来源和时间。证据和快照的含义与使用方式见 [解读报告](https://www.volcengine.com/docs/82379/2885947#report-interpretation) 的 **证据与快照**。

### 提交追问

报告发布后，可以在右侧 **分析助手** 面板提交追问。你可以问整份报告、问单个问题，或从证据卡片中针对一条证据追问。

追问绑定到当前分析记录，不会重跑首次分析，也不会修改原报告。同一分析记录同时只处理一个追问轮次；追问进行中再次提交会返回忙碌状态。追问失败或停止后，可以编辑原问题再次发送；再次发送作为新追问记录用量。

追问记录随分析记录保存，同一分析有权限的用户可以查看并继续追问。

### 更新分析与历史版本

- **更新分析**：源 Session 有新记录时，控制台会提示 **有新会话记录未分析**。点击更新后，系统先检查是否有新记录；有新增才提交并固定最新记录范围，没有新增则提示无需更新。无变化时复用原报告，不调用模型。

- **查看新报告**：更新期间旧报告仍可阅读和追问；新报告就绪后，由你点击 **查看新报告** 切换。每次实际生成的新报告会作为一个新版本；没有新记录时不会生成新版本。

- **历史版本**：版本列表显示每个版本的分析范围、生成时间和状态，最新一版带 **最新** 标签。点击版本号可以查看该版本的报告。旧报告标明 **历史报告** 和截点；未发布记录不开放追问；失败或停止的记录保留。

- **重试**：分析失败或停止后可以重试。重试会新建一条分析记录，沿用原材料和关注设置，原记录与用量保留；原材料不可恢复时，按最新记录新建分析。

## 解读报告

报告包含任务结论、判定明细、问题归因、改进建议和证据引用。你可以先用任务结论判断是否通过，再用判定明细和证据核对结论，最后用问题归因和改进建议定位下一步动作。

### 报告包含哪些部分

| 部分       | 内容                                      | 怎么用                                   | 示例                                                        |
| ---------- | ----------------------------------------- | ---------------------------------------- | ----------------------------------------------------------- |
| 任务结果   | 任务目标、关键要求、完成情况和主要问题    | 先判断任务是否完成、交付是否满足要求     | 任务完成，交付了 3 个文件；主要问题是最后一次工具调用超时。 |
| 问题清单   | 问题、影响、归因、关联组件和改进建议      | 定位失败原因和下一步动作                 | 工具超时导致最终报告未生成；建议延长超时或拆分任务。        |
| 判定明细   | 检查项、实际表现、判定、理由和证据        | 核对结论是否成立，优先看未通过和证据不足 | 检查项“是否生成报告”：未通过；理由：最后一次工具调用超时。  |
| 耗时与用量 | 被分析会话的 Token 用量、耗时和模型调用数 | 判断成本和性能是否符合预期               | Token 12,000，耗时 8 分钟，模型调用 6 次。                  |

示例仅说明阅读方式，不代表真实数据。

### 证据与快照

证据引用用于核对结论。证据是只读的，显示分析时固定的原文、轮次、来源和时间；文本或日志有准确位置时会定位高亮；不能定位时只展示摘录，不猜测位置；不会用最新材料替换旧证据。

分析快照用于判断报告覆盖范围。如果提示基于部分记录生成，先查看缺口，再决定是否更新分析。

### 用量与计量

分析用量与业务 Session 用量分开。控制台右侧栏展示报告生成和追问的用量；业务 Session 的 Token 用量、耗时和模型调用数在报告 **耗时与用量** 区域展示。

首次分析、重试、更新、重新分析和每次追问分别计量；阅读报告、切换页面、重复同次提交和无变化更新不新增消耗。

计量状态包括计量中、部分上报、已上报和不可用。未上报的用量不会补零，部分上报的用量不作为完整合计。当前为 Beta 阶段，暂不收费；后续计费口径以产品公告为准。

<a id="doc-2780804"></a>

---

## 使用 Webhook 接收事件通知

> 来源：[https://docs.volcengine.com/docs/82379/2780804?lang=zh](https://docs.volcengine.com/docs/82379/2780804?lang=zh)

如果你需要把 Agent 运行结果接入审计、告警或内部编排系统，不必为每个资源持续轮询状态。配置 Managed Agents Webhook 后，方舟会在 Agent、Environment、Session、Memory Store、Vault 和 Outputs 文件等资源发生变化时主动回调你的服务端。本指南从创建接入点开始，串起接收服务、验签去重、测试事件、故障恢复、密钥轮换和资源清理。

## 选择接收方式

Webhook、SSE 和轮询解决的问题不同。需要监听多个资源的异步变化时，使用 Webhook。需要实时展示单个 Session 的消息、工具调用和增量输出时，使用 SSE。需要主动核对资源当前状态或补查 Session 历史事件时，调用对应的查询接口。

| 维度       | Webhook                                          | SSE                                     | 轮询                           |
| ---------- | ------------------------------------------------ | --------------------------------------- | ------------------------------ |
| 适用范围   | 跨资源接收生命周期和状态变化                     | 实时接收指定 Session 或线程的细粒度事件 | 主动查询资源当前状态或历史记录 |
| 连接方式   | 平台向公网回调地址发送 HTTP POST                 | 客户端维持长连接                        | 客户端按需发送查询请求         |
| 成功判定   | 接收端返回 HTTP 2xx                              | 客户端持续读取事件流                    | 查询接口返回成功响应           |
| 可靠性处理 | 验签、去重、重试和停用恢复                       | 断线后重连，并按接口能力补查            | 控制查询频率，避免高频轮询     |
| 推荐场景   | 审计、告警、异步任务编排、感知产物新增/更新/删除 | 实时对话、运行进度展示                  | 对账、恢复和低频状态检查       |

Webhook 支持订阅下表中的业务事件。事件正文结构详情请参见 [Webhook 事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/webhook-events-reference) 。

| 资源域         | 事件类型                                                                                                                                                                                                                                                                   | 常见用法                   |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- |
| Session 与线程 | `session.status_run_started`、`session.status_idled`、`session.status_terminated`、`span.outcome_evaluation_end`、`session.error`、`session.thread_status_running`、`session.thread_status_idle`、`session.thread_status_terminated`、`session.updated`、`session.deleted` | 监听任务运行状态与执行结果 |
| Agent          | `agent.created`、`agent.updated`、`agent.deleted`                                                                                                                                                                                                                          | 感知 Agent 配置变更        |
| Environment    | `environment.created`、`environment.updated`、`environment.deleted`                                                                                                                                                                                                        | 感知环境配置变更           |
| Memory Store   | `memory_store.created`、`memory_store.deleted`                                                                                                                                                                                                                             | 感知记忆库变更             |
| Vault 与凭证   | `vault.created`、`vault.deleted`、`vault_credential.created`、`vault_credential.deleted`、`vault_credential.refresh_failed`                                                                                                                                                | 感知凭据变更与刷新失败     |
| Outputs 文件   | `output_file.created`、`output_file.updated`、`output_file.deleted`                                                                                                                                                                                                        | 感知产物新增、更新、删除   |

> **说明**

> Webhook 事件查询返回最近 7 天内与接入点关联的冻结事件信封，并附带该事件针对当前接入点的投递信息（投递状态、已尝试次数、最近失败错误码、投递创建与完成时间），可用来判断事件是否已成功投递；查询不提供逐次重试明细，也不提供事件重放。接收端仍应自行持久化事件和处理结果。发现通知缺失时，调用对应资源的查询接口核对当前状态；Session Events 查询接口不是 Webhook 历史接口。

### 判定 Session 运行结果

`session.status_idled` 只表示 Session 已进入空闲状态，不表示当前轮次正常结束。Webhook 事件不携带 Session Event ID 或轮次 ID，不能只查询最近一条 `session.status_idle` 后自动推进业务。收到该通知后，按以下顺序判定结果：

1. 从 Webhook 事件的 `data.id` 读取 Session ID，并按 Webhook 外层 `id` 去重。

2. 找到业务侧记录的本轮边界。推荐在发送本轮 `user.message`、`user.tool_result` 或 `user.tool_confirmation` 后，保存发送事件接口返回的事件 ID；如果接收端已经持续消费 Session 事件，也可以保存上一条已处理 Session Event 的 `processed_at` 作为水位。

3. **查询历史事件**：使用 Session ID 调用 [查询会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api)，查询本轮边界之后的历史事件。可以用 `created_at[gt]` 缩小时间窗口，并按 `processed_at` 正序扫描；只有确认候选 `session.status_idle` 位于本轮边界之后，才将它作为本次通知对应的状态事件。

4. 读取对应 `session.status_idle` 事件的 `stop_reason.type`：

   - **`end_turn`**：当前轮次正常结束，可以处理业务结果。

   - **`requires_action`**：当前轮次正在等待工具确认或工具结果，按 `stop_reason.event_ids` 继续处理。

   - **`retries_exhausted`**：当前轮次重试次数已用尽，不要按成功结果推进后续流程。

Webhook 可能早于 Session 历史事件完成同步，也可能延迟投递。若查询结果中只有本轮边界之前的 `session.status_idle`，或无法确认候选事件与本轮业务任务的关系，等待后继续查询；不能仅凭最近一条 `end_turn` 推进业务。无法建立本轮边界时，`session.status_idled` 只适合作为状态核对信号，不适合驱动自动发布、扣款或外部通知等必须精确对应轮次的流程。

Webhook 外层 `id` 以 `whe-` 开头，只标识 Webhook 事件信封。Session 历史事件使用独立的事件 ID，不能将 `whe-` ID 传给 Session Events 查询接口。Session 事件字段详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2) 。

## 准备接收端

开始前，完成以下准备：

- 创建方舟 API Key，并配置为 `ARK_API_KEY`。

- 准备一个公网可访问的 HTTP 或 HTTPS 回调地址。平台不跟随 3xx 重定向。

- 安装 Python 3.10 或更高版本。

- 确定需要订阅的事件类型。创建接入点时至少填写 1 种，可填写全部支持的事件类型。

- 为生产环境准备密钥管理服务和持久化去重存储。

本指南使用 `/webhooks/managed-agents` 作为回调路径。Python 示例只依赖标准库，通过 `HTTPServer` 监听 `0.0.0.0:8000`。

> **说明**

> 标准库 `HTTPServer` 示例用于演示协议处理，不包含 TLS、访问日志脱敏、限流、多进程并发和持久化存储。生产环境应在反向代理或 API 网关后运行接收服务，并将回调地址配置为 HTTPS。

## 创建并测试接入点

### 第 1 步：创建接入点

配置 `ARK_API_KEY`，并将示例中的 `url` 替换为公网回调地址，然后创建 Webhook 接入点。接入点创建成功后默认处于 `ACTIVE` 状态。

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com/webhooks/managed-agents",
    "description": "接收 Session 空闲和终止通知",
    "events": [
      "session.status_idled",
      "session.status_terminated"
    ]
  }'
```

创建成功后，响应中的 `id` 以 `wep-` 开头，`signing_secret` 以 `whsec_` 开头。`signing_secret` 仅在本次创建响应中返回一次。

立即将两个值保存到服务端配置：

```Bash
export WEBHOOK_ENDPOINT_ID="<WEBHOOK_ENDPOINT_ID>"
export WEBHOOK_SIGNING_SECRET="<SIGNING_SECRET>"
```

> **注意**

> 关闭创建响应前，将 `signing_secret` 写入密钥管理服务。列表和详情接口不会再次返回该密钥。生产环境不要把密钥提交到代码仓库、镜像、日志或 shell 历史。

> **说明**

> 同一地域、账号和项目内最多创建 20 个接入点，启用和停用状态均计入配额。同一项目内回调 URL 必须唯一。管理 API 不支持 `Idempotency-Key`；创建请求超时后，先按 URL 查询接入点列表，不要直接重复创建。

### 第 2 步：启动接收端

Python 示例先读取原始请求体，完成时间窗口和签名校验后再解析 JSON。验签成功后，示例按事件 ID 在内存中去重，并返回 HTTP 204。

```Python
import base64
import binascii
import hashlib
import hmac
import json
import os
import time
from http.server import BaseHTTPRequestHandler, HTTPServer


WEBHOOK_PATH = "/webhooks/managed-agents"
MAX_TIMESTAMP_SKEW_SECONDS = 5 * 60
PROCESSED_EVENT_IDS: set[str] = set()


def decode_signing_secret(value: str) -> bytes:
    if not value.startswith("whsec_"):
        raise ValueError("WEBHOOK_SIGNING_SECRET must start with whsec_")

    encoded_secret = value.removeprefix("whsec_")
    encoded_secret += "=" * (-len(encoded_secret) % 4)
    try:
        secret = base64.b64decode(encoded_secret, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError("WEBHOOK_SIGNING_SECRET contains invalid Base64 data") from exc
    if len(secret) != 32:
        raise ValueError("WEBHOOK_SIGNING_SECRET must decode to 32 bytes")
    return secret


def verify_signature(
    secret: bytes,
    webhook_id: str,
    timestamp: str,
    raw_body: bytes,
    signature_header: str,
) -> bool:
    signed_content = (
        webhook_id.encode("utf-8")
        + b"."
        + timestamp.encode("utf-8")
        + b"."
        + raw_body
    )
    digest = hmac.new(secret, signed_content, hashlib.sha256).digest()
    expected_signature = base64.b64encode(digest).decode("ascii")

    version, separator, signature = signature_header.partition(",")
    return bool(
        separator
        and version == "v1"
        and hmac.compare_digest(signature, expected_signature)
    )


class WebhookHandler(BaseHTTPRequestHandler):
    signing_secret: bytes

    def send_status(self, status_code: int, message: str | None = None) -> None:
        response_body = b""
        if message is not None:
            response_body = json.dumps({"error": message}).encode("utf-8")

        self.send_response(status_code)
        if response_body:
            self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response_body)))
        self.end_headers()
        if response_body:
            self.wfile.write(response_body)

    def do_POST(self) -> None:
        if self.path != WEBHOOK_PATH:
            self.send_status(404, "Webhook path not found")
            return

        content_length = self.headers.get("Content-Length")
        try:
            body_length = int(content_length or "")
        except ValueError:
            self.send_status(400, "Invalid Content-Length")
            return
        if body_length < 0:
            self.send_status(400, "Invalid Content-Length")
            return

        raw_body = self.rfile.read(body_length)
        webhook_id = self.headers.get("webhook-id", "")
        timestamp = self.headers.get("webhook-timestamp", "")
        signature = self.headers.get("webhook-signature", "")
        if not webhook_id or not timestamp or not signature:
            self.send_status(400, "Missing webhook signature headers")
            return

        try:
            timestamp_seconds = int(timestamp)
        except ValueError:
            self.send_status(400, "Invalid webhook timestamp")
            return

        if abs(time.time() - timestamp_seconds) > MAX_TIMESTAMP_SKEW_SECONDS:
            self.send_status(401, "Webhook timestamp is outside the allowed window")
            return

        if not verify_signature(
            self.signing_secret,
            webhook_id,
            timestamp,
            raw_body,
            signature,
        ):
            self.send_status(401, "Invalid webhook signature")
            return

        try:
            event = json.loads(raw_body)
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_status(400, "Invalid JSON body")
            return

        if not isinstance(event, dict):
            self.send_status(400, "Webhook body must be a JSON object")
            return

        event_id = event.get("id")
        if (
            not isinstance(event_id, str)
            or not event_id.startswith("whe-")
            or event_id != webhook_id
        ):
            self.send_status(400, "Webhook event ID does not match the request header")
            return

        if event_id in PROCESSED_EVENT_IDS:
            self.send_status(204)
            return

        data = event.get("data")
        event_type = data.get("type") if isinstance(data, dict) else None
        print(f"Received event {event_id}: {event_type}", flush=True)
        PROCESSED_EVENT_IDS.add(event_id)
        self.send_status(204)


def main() -> None:
    secret_value = os.environ.get("WEBHOOK_SIGNING_SECRET")
    if not secret_value:
        raise SystemExit("Set WEBHOOK_SIGNING_SECRET before starting the server")

    try:
        WebhookHandler.signing_secret = decode_signing_secret(secret_value)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    server = HTTPServer(("0.0.0.0", 8000), WebhookHandler)
    print(f"Listening on http://0.0.0.0:8000{WEBHOOK_PATH}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
```

配置创建响应中的签名密钥，将上方的 Python 示例保存为本地文件（例如 `receive_webhook.py`），然后启动服务：

```Bash
export WEBHOOK_SIGNING_SECRET="<SIGNING_SECRET>"
python receive_webhook.py
```

启动成功后，终端显示以下地址：

```text
Listening on http://0.0.0.0:8000/webhooks/managed-agents
```

将该服务部署到创建接入点时填写的公网回调地址。回调路径必须保持一致。

### 第 3 步：发送测试事件

发送一个 `webhook.test` 事件，验证公网路由、请求头、验签和响应状态。

```Bash
curl -sS --fail-with-body -X POST \
  "https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/test" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

测试接口返回 HTTP 200 表示平台已经生成并受理测试事件，不表示接收端已经收到事件。测试事件通过异步任务投递一次，不受订阅列表和接入点启停状态影响，也不会触发重试。普通接收失败不改变接入点状态。

每次调用都会生成新的测试事件。请求超时后直接重试可能导致接收端收到多个不同事件 ID 的测试通知。

接收端收到事件后输出：

```Plain Text
Received event whe-yyyyMMddHHmmss-f6g7****e5: webhook.test
```

确认日志中的 `whe-` ID 与测试接口响应中的 `id` 相同。Python 示例处理成功后返回 HTTP 204。

## 验签并处理事件

每次回调包含以下签名请求头：

| 请求头              | 说明                                                  |
| ------------------- | ----------------------------------------------------- |
| `Content-Type`      | 固定为 `application/json`，正文使用 UTF\-8 编码       |
| `User-Agent`        | 固定为 `ArkManagedAgents-Webhook/1.0`                 |
| `webhook-id`        | Webhook 事件 ID，以 `whe-` 开头，与正文外层 `id` 相同 |
| `webhook-timestamp` | 生成签名时使用的 Unix 秒时间戳                        |
| `webhook-signature` | `v1,<BASE64_SIGNATURE>` 格式的签名                    |

签名内容按以下顺序拼接：

```text
signed_content = webhook-id + "." + webhook-timestamp + "." + raw_body
signature = Base64(HMAC-SHA256(Base64Decode(signing_secret 去掉 whsec_ 前缀), signed_content))
```

其中，`webhook-id` 和 `webhook-timestamp` 使用 UTF\-8 编码。`raw_body` 必须是网络中收到的原始字节。

按以下顺序处理请求：

1. 读取 `webhook-id`、`webhook-timestamp`、`webhook-signature` 和原始请求体。

2. 将 `webhook-timestamp` 解析为 Unix 秒，并拒绝与服务端当前时间相差超过 5 分钟的请求。

3. 去掉 `signing_secret` 的 `whsec_` 前缀，再对剩余内容进行 Base64 解码。解码结果必须为 32 字节。

4. 使用 `webhook-id.timestamp.raw_body` 计算 HMAC\-SHA256 和 Base64 签名。

5. 校验签名版本为 `v1`，并使用 `hmac.compare_digest` 等恒定时间比较函数比较 Base64 签名。

6. 验签通过后解析 JSON，并确认正文外层 `id` 与 `webhook-id` 相同。

7. 按外层 `id` 去重。重复收到同一个 `whe-` ID 时，不要重复执行有副作用的业务操作。

8. 可靠保存事件或业务处理结果后，返回 HTTP 2xx。

   > **说明**

   > 不要先解析 JSON，再重新序列化正文参与验签。空格、字段顺序或转义方式变化都会改变字节序列，导致合法请求验签失败。

Python 示例使用内存集合去重，进程重启后记录会丢失。生产环境应在数据库或缓存中为事件 ID 建立唯一约束，并将去重记录的保留时间覆盖业务追溯周期。

### 投递和重试

业务事件不保证严格顺序或恰好一次投递。同一事件重试时，`webhook-id`、`created_at` 和原始正文保持不变。平台会为每次尝试重新生成 `webhook-timestamp` 和 `webhook-signature`。

| 规则       | 行为                                                       |
| ---------- | ---------------------------------------------------------- |
| 成功响应   | 接收端返回任意 HTTP 2xx 后，本次投递成功；平台忽略响应正文 |
| 单次超时   | DNS、连接、TLS、发送和读取的总时间最多为 5 秒              |
| 最大次数   | 同一业务事件最多投递 3 次                                  |
| 重试间隔   | 第一次失败后等待 5 秒，第二次失败后等待 30 秒              |
| 截止时间   | 事件产生超过 24 小时后，平台不再发起投递                   |
| 可重试失败 | HTTP 408、425、429、5xx，以及 DNS、连接或读写错误          |
| 不重试失败 | 其他 4xx、3xx、URL 安全校验失败和 HTTPS 证书校验失败       |

只在事件已经可靠入库或业务结果已经持久化后返回 2xx。需要异步处理时，先把事件写入内部队列，再返回 204。返回 3xx 不会让平台跟随重定向。

## 查询事件记录

使用事件列表接口核对指定接入点最近 7 天内关联的事件。列表按事件发生时间倒序排列，支持按 `event_id` 或 `event_type` 精确筛选：

```Bash
#!/usr/bin/env bash
curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/events?limit=20&event_type=session.status_idled" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

响应中的 `data` 是冻结事件信封数组。还有更多结果时，`next_page` 返回下一页标识；将该值原样传入 `page` 查询下一页。最后一页返回 `next_page: null`。

需要读取单个事件时，配置列表或接收日志中的事件 ID：

```Bash
export WEBHOOK_EVENT_ID="<WEBHOOK_EVENT_ID>"
```

然后查询事件详情：

```Bash
#!/usr/bin/env bash
curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/events/$WEBHOOK_EVENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

事件详情在原回调请求体基础上，附带该事件针对当前接入点的投递信息（投递状态、已尝试次数、最近失败错误码、投递创建与完成时间），可用来判断事件是否成功投递。接口不会重新读取业务资源，不支持重放事件。接入点停用后仍可查询；删除接入点后，在 7 天墓碑保留期内仍可查询尚未过期的关联事件。

## 运维接入点

### 暂停和更新

需要迁移回调地址或进行维护时，先停用接入点：

```Bash
curl -sS --fail-with-body -X POST \
  "https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/disable" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

停用会取消尚未开始和等待重试的投递。已经发出的请求仍可能到达，停用期间产生的事件不会在恢复后补发。

更新回调地址、描述或订阅列表。只有停用状态下可以修改回调地址：

```Bash
curl -sS --fail-with-body -X PUT \
  "https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "description": "接收 Session 状态变更通知",
    "events": [
      "session.status_idled",
      "session.status_terminated"
    ]
  }'
```

更新订阅列表会整体替换原列表。移除事件类型会取消尚未开始和等待重试的对应投递；新增事件类型不会补发历史事件。更新后先发送测试事件，再启用接入点：

```Bash
curl -sS --fail-with-body -X POST \
  "https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/enable" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

启用成功后，平台清空停用原因和连续失败数，但不会补发停用期间的业务事件。启用接口不会先向回调地址发送探测请求，因此应在启用前发送测试事件并确认接收成功。

### 恢复自动停用

一个业务事件经过全部尝试后仍未成功，只计为一次最终投递失败。连续 20 个业务事件最终投递失败时，平台自动停用接入点，并将 `disabled_reason` 设为 `consecutive_failures`。

以下问题也会导致接入点自动停用：

- 回调地址返回 3xx，`disabled_reason` 为 `redirect`。

- 回调地址未通过公网地址安全校验，`disabled_reason` 为 `unsafe_url`。

- HTTPS 证书或主机名校验失败，`disabled_reason` 为 `invalid_certificate`。

恢复时，先查询接入点详情并检查 `disabled_reason`。修复回调服务后，按以下顺序操作：

1. 更新停用状态下的回调地址或订阅列表。

2. 发送测试事件，并确认接收端返回 2xx。

3. 调用启用接口恢复业务事件投递。

4. 通过资源查询接口核对停用期间的状态变化。

### 重置签名密钥

怀疑密钥泄露或需要定期轮换时，重置签名密钥。平台不提供新旧密钥并行生效窗口；重置成功后立即使用新密钥签名后续请求。根据业务是否允许短暂停止通知，选择以下方式。

#### 在维护窗口轮换

本指南提供的 Python 接收端一次只读取一个 `WEBHOOK_SIGNING_SECRET`，适合在维护窗口中轮换：

1. 停用 Webhook 接入点。停用会取消尚未开始和等待重试的投递，停用期间产生的事件不会在恢复后补发。

2. **重置签名密钥**：

```Bash
curl -sS --fail-with-body -X POST \
  "https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID/reset_secret" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

3. 保存响应中的新密钥，更新接收端的 `WEBHOOK_SIGNING_SECRET`，然后重启接收服务。

4. 发送测试事件并确认验签成功。测试事件在接入点停用期间也可以投递。

5. 启用接入点，恢复业务事件投递。

6. 通过 Webhook 事件查询和对应资源查询接口，核对维护窗口内的状态变化。

新密钥仅在本次成功响应中返回。关闭响应前，将新密钥写入密钥管理服务。

#### 持续接收时轮换

需要持续接收业务通知时，不要直接使用“重置密钥后更新环境变量并重启”的顺序。先部署支持受控轮换的接收端，再执行以下步骤：

1. **进入轮换模式**：让接收端继续使用旧密钥验签；仅在本次受控窗口内，对无法验签的请求返回 HTTP 503，使业务事件进入平台重试流程。

2. **重置并保存新密钥**：调用重置密钥接口并保存新密钥。

3. **加载双密钥**：在接收端原子加载新密钥，同时保留旧密钥。过渡期间使用新旧两个密钥依次验签，并继续按事件 ID 去重。

4. **发送测试事件**：确认新密钥验签成功。业务事件最多投递 3 次，应在重试次数用尽前完成新密钥加载。

5. **移除旧密钥**：保留旧密钥至少覆盖接收端允许的签名时间窗口；本指南示例为 5 分钟。随后移除旧密钥，并退出轮换模式。

   > **注意**

   > 平台不会同时使用新旧密钥签名。接收端尚未加载新密钥时，新签名请求会使用旧密钥验签失败；接收端移除旧密钥后，已经发出的旧签名请求也会验签失败。只有在明确进入受控轮换模式后，才将暂时无法验签的请求返回 503。正常运行时仍应返回 401，避免攻击请求触发平台重试。

## 清理资源

确认不再需要事件通知后，使用精确的 `WEBHOOK_ENDPOINT_ID` 删除接入点：

```Bash
curl -sS --fail-with-body -X DELETE \
  "https://ark.cn-beijing.volces.com/api/v3/webhook_endpoints/$WEBHOOK_ENDPOINT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

删除成功返回 HTTP 204。删除会取消尚未开始和等待重试的投递，并立即清除服务端保存的签名密钥。已经发出的请求仍可能到达。删除后 7 天内重复调用删除接口仍返回 204。

删除接入点后，移除接收服务中的密钥和本地环境变量：

```Bash
unset WEBHOOK_SIGNING_SECRET
unset WEBHOOK_ENDPOINT_ID
unset WEBHOOK_EVENT_ID
```

> **注意**

> 删除后的 Webhook 接入点不能恢复。只删除本次创建且记录了精确 ID 的接入点，不要按名称或回调地址模糊匹配批量删除。

<a id="doc-2553726"></a>

---

## 使用 Vaults 认证

> 来源：[https://docs.volcengine.com/docs/82379/2553726?lang=zh](https://docs.volcengine.com/docs/82379/2553726?lang=zh)

当你使用 Managed Agents 构建需要访问第三方服务的应用时，可以通过 Vaults（凭据保管库）保存并隔离每个应用用户的凭据。你的服务端只需为每个用户创建 Vault、写入 Credential，并保存用户与 `vault_id` 的映射，无需自行维护密钥存储，也无需在每次调用中重复传递 token。

创建 Session 时，通过 `vault_ids` 传入当前用户的 Vault ID；Agent 调用 MCP 服务时会自动使用对应的 Credential 完成鉴权。这样，同一个 Agent 可以安全地服务多个用户，并分别访问各自有权限的第三方资源。

> **示例**

> 你使用 Managed Agents 构建了一个 GitHub 代码助手。Alice 发起任务时，服务端创建 Session 并绑定 Alice 的 Vault，Agent 使用 Alice 的 GitHub 权限；Bob 发起任务时，服务端绑定 Bob 的 Vault，Agent 使用 Bob 的 GitHub 权限。

## 准备工作

开始前你需要：

- 具备 `ArkAgentDevAccess` 或更高权限的预设策略。按项目隔离权限时，需要具备 `ArkGlobalInitAccess` 和项目级 `ArkAgentDevAccess`，详情请参见 [使用 IAM 管理权限](https://ark.volcengine.com/region:cn-beijing/docs/use-iam-to-manage-permissions)。

- 已创建的 API Key，配置为环境变量 `ARK_API_KEY`，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)。仅有 `ArkAgentDevAccess` 权限的子账号无法创建 API Key，也无法查看 API Key 明文；使用这类账号时，请联系账号管理员获取可用的 API Key。

- 已创建的 Agent：详情请参见 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent)。

- 已创建的 Environment：详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

本章节示例的 Base URL 与鉴权方式详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

## 创建 Vault

> **权限边界**

> Vault 和凭据在工作空间内共享，不按 API Key 单独隔离。持有同一工作空间任一 API Key 的服务，都可以通过 Vault ID 在 Session 中引用其中的凭据。仅向受信任的服务开放工作空间 API Key。

Vault 是绑定到某个终端用户的凭据集合。给它一个 `display_name`，可选用 `metadata` 标记以便映射回你自己的用户记录：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/vaults \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "display_name": "Alice",
    "metadata": {"external_user_id": "usr_abc123"}
  }'
```

响应是完整的 Vault 记录：

```json
{
  "type": "vault",
  "id": "vlt-yyyyMMddHHmmss-pqrs****st",
  "display_name": "Alice",
  "metadata": { "external_user_id": "usr_abc123" },
  "created_at": "2026-06-29T10:00:00Z",
  "updated_at": "2026-06-29T10:00:00Z"
}
```

## 添加凭据

| 类型                   | 适用场景                                                           | 注入方式                                                                            |
| ---------------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| `mcp_oauth`            | MCP 服务器用 OAuth 2.0                                             | Session 连接 MCP URL 时注入访问令牌；启用自动刷新后，平台在令牌临近过期时换取新令牌 |
| `static_bearer`        | MCP 用固定 Bearer token（API Key、个人访问令牌）                   | 无刷新流程，直接注入                                                                |
| `mcp_static`           | MCP 使用固定密钥，需要以 Bearer、自定义 Header 或 URL 查询参数注入 | 通过 `injection_type` 选择注入位置                                                  |
| `environment_variable` | 通过环境变量鉴权的命令行、SDK、直接 API 调用                       | 沙箱内是不透明占位符，**出口处**替换为真实值，Agent 永远看不到密钥                  |
| `env_oauth`            | CLI 或 SDK 使用短效 OAuth 访问令牌                                 | 按 `secret_name` 注入；启用自动刷新后，在 Session 使用凭据时换取新令牌              |

你提供的实际密钥（`token`、`access_token`、`refresh_token`、`client_secret`、`secret_value`）是敏感的**只写**字段，API 响应不会返回这些字段。

### OAuth 回调地址

使用方舟发起 OAuth 授权流程时，根据凭据类型配置回调地址：

| 凭据类型                  | 回调地址                                                                              |
| ------------------------- | ------------------------------------------------------------------------------------- |
| MCP OAuth（`mcp_oauth`）  | `https://console.volcengine.com/api/top/ark/cn-beijing/2024-01-01/VaultOAuthCallback` |
| 环境 OAuth（`env_oauth`） | `https://ark-agent.cn-beijing.volces.com/api/v3/vault_env_oauth_callback`             |

方舟按渠道和凭据类型使用固定回调地址，业务应用不需要提供自定义 callback URL。

> **说明**

> 回调地址边界：\* 在第三方 OAuth 应用中精确登记表格中的完整 URL，不要通配整个控制台或 `ark-agent` 域名。

- > MCP OAuth 和环境 OAuth 使用不同的回调地址，不能互相替代。

### MCP OAuth 凭据

当 MCP 服务器使用 OAuth 2.0 时，使用 `mcp_oauth`。创建凭据时，配置 MCP 服务地址和当前访问令牌。

如需启用自动刷新，创建或更新凭据时同时提供 `expires_at` 和完整的 `refresh` 对象。Session 连接 MCP 服务时，平台读取该凭据。访问令牌进入 `expires_at` 前 5 分钟刷新窗口时，平台自动换取并注入新令牌。该机制由读取操作触发，不在后台定时刷新。

`refresh.token_endpoint_auth.type` 三选一：

- **`none`**：公共客户端，不提供 `client_secret`。

- **`client_secret_basic`**：使用 `client_secret` 的 HTTP Basic 鉴权，同时提供 `client_secret`。

- **`client_secret_post`**：把 `client_secret` 放在 POST 请求体里，同时提供 `client_secret`。

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/vaults/vlt-20260701120000-pqrst/credentials \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "display_name": "Alice Slack",
    "auth": {
      "type": "mcp_oauth",
      "mcp_server_url": "https://mcp.slack.com/mcp",
      "access_token": "xoxp-...",
      "expires_at": "2099-12-31T23:59:59Z",
      "refresh": {
        "token_endpoint": "https://slack.com/api/oauth.v2.access",
        "client_id": "1234567890.0987654321",
        "scope": "channels:read chat:write",
        "refresh_token": "xoxe-1-...",
        "token_endpoint_auth": {
          "type": "client_secret_post",
          "client_secret": "abc123..."
        }
      }
    }
  }'
```

### MCP 静态 Bearer 凭据

当 MCP 服务器接受固定 Bearer token（API Key、个人访问令牌） 时，用 `static_bearer`。无需刷新流程：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/vaults/vlt-20260701120000-pqrst/credentials \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "display_name": "Linear API key",
    "auth": {
      "type": "static_bearer",
      "mcp_server_url": "https://mcp.linear.app/mcp",
      "token": "lin_api_your_linear_key"
    }
  }'
```

### MCP 静态凭据

当 MCP 服务器使用固定密钥，但不一定采用 Bearer 鉴权时，使用 `mcp_static`。通过 `injection_type` 选择注入方式：

- **`bearer`**：以 `Authorization: Bearer <token>` 请求头注入。不要传 `injection_name`，`token` 中也不要包含 `Bearer` 前缀。

- **`header`**：以自定义请求头注入，必须通过 `injection_name` 指定请求头名称。

- **`query`**：以 URL 查询参数注入，必须通过 `injection_name` 指定参数名。

以下示例将密钥注入 `X-API-Key` 请求头（`vault_id` 通过路径参数传入，`display_name` 和 `auth` 是请求体必填字段）：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/vaults/vlt-20260701120000-pqrst/credentials \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "display_name": "MCP 服务固定 API Key",
    "auth": {
      "type": "mcp_static",
      "mcp_server_url": "https://mcp.example.com/mcp",
      "token": "<MCP_API_KEY>",
      "injection_type": "header",
      "injection_name": "X-API-Key"
    }
  }'
```

> **说明**

> **最小权限原则。** 把固定密钥的权限范围限定为 Agent 所需的最小集合。Agent 可以执行该密钥允许的任何操作，过大的权限范围会在 Agent 异常时扩大影响。

### 环境变量凭据

用 `environment_variable` 通过环境变量对外部服务鉴权，适用于命令行、SDK 或直接 API 调用。

`networking.allowed_hosts` 控制密钥可以被替换到哪些出站主机：

- `"type": "limited"` + 显式主机列表（**推荐**）。

- `"type": "unrestricted"`（仅当调用方访问的域名无法提前枚举时使用）。

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/vaults/vlt-20260701120000-pqrst/credentials \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "display_name": "Notion API key for sandbox",
    "auth": {
      "type": "environment_variable",
      "secret_name": "NOTION_API_KEY",
      "secret_value": "sk-your-secret-here",
      "networking": {
        "type": "limited",
        "allowed_hosts": ["api.notion.com"]
      }
    }
  }'
```

> **说明**

> **替换仅发生在出站方向。** 如果客户端使用存储的密钥交换临时访问令牌，返回的令牌会以未脱敏形式进入运行环境。此类流程应由业务侧管理令牌交换和存储。

### 环境 OAuth 凭据

当 CLI 或 SDK 需要从环境变量读取 OAuth 访问令牌时，使用 `env_oauth`。创建凭据时，先配置当前访问令牌（`access_token`）、注入令牌的环境变量名（`secret_name`），以及允许携带该令牌的目标主机（`networking`）。

对于会过期的访问令牌，可以启用自动刷新。创建或更新凭据时，提供以下信息：

- **刷新时机**：通过 `expires_at` 提供当前访问令牌的过期时间。

- **令牌端点**：通过 `refresh.token_endpoint` 提供第三方 OAuth 服务的令牌端点。

- **刷新令牌**：通过 `refresh.refresh_token` 提供换取新访问令牌的凭据。

- **客户端身份**：通过 `refresh.client_id` 和 `refresh.token_endpoint_auth` 提供 OAuth 客户端身份及鉴权方式。鉴权方式需要客户端密钥时，还需提供 `refresh.token_endpoint_auth.client_secret`。

Session 访问 `networking` 允许的目标主机时，平台读取该凭据。访问令牌进入 `expires_at` 前 5 分钟刷新窗口时，平台调用 `refresh.token_endpoint` 获取新令牌、更新凭据，再把新令牌注入出站请求。该机制由读取操作触发，不在后台定时刷新。

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/vaults/vlt-20260701120000-pqrst/credentials \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "display_name": "GitHub CLI OAuth",
    "auth": {
      "type": "env_oauth",
      "access_token": "<OAUTH_ACCESS_TOKEN>",
      "expires_at": "<ACCESS_TOKEN_EXPIRES_AT>",
      "refresh": {
        "token_endpoint": "https://github.com/login/oauth/access_token",
        "client_id": "<OAUTH_CLIENT_ID>",
        "refresh_token": "<OAUTH_REFRESH_TOKEN>",
        "token_endpoint_auth": {
          "type": "client_secret_post",
          "client_secret": "<OAUTH_CLIENT_SECRET>"
        }
      },
      "secret_name": "GITHUB_TOKEN",
      "networking": {
        "type": "limited",
        "allowed_hosts": ["api.github.com"]
      }
    }
  }'
```

> **说明**

- > **启用自动刷新时，同时提供****`expires_at`****和完整的****`refresh`****对象。** 缺少 `expires_at` 时，平台无法判断刷新时机；缺少 `refresh` 时，平台不会调用 OAuth 令牌端点。

- > **OAuth 令牌端点必须返回 JSON。** `access_token` 必须是字符串；如果返回 `expires_in`，该字段必须是整数秒数。`expires_in` 返回 `"3600"` 等字符串值时，刷新失败。平台会保留当前访问令牌，本次出站请求可能因令牌过期返回 401。检查 `refresh.token_endpoint` 返回字段的类型和 `refresh.token_endpoint_auth` 配置；刷新令牌失效时，重新授权并更新凭据。

- > **替换发生在沙箱出口处，不在沙箱内。** 沙箱里的进程看到的是不透明占位符，而不是真实值。具体影响如下：
  - > 启动时校验凭据格式的客户端可能拒绝占位符。

  - > 用密钥做请求签名的客户端（例如 AWS SigV4）会生成无效签名。

  - > 环境变量注入只适合把密钥值原样写入出站请求头的客户端。

- > **通过凭据限制注入目标。** 在凭据的 `networking` 中设置 `type: limited`，并通过 `allowed_hosts` 显式列出允许注入的出站主机。

### 凭据约束

- **每个 Vault 内的匹配键必须唯一。** `mcp_server_url`（`mcp_oauth`、`static_bearer`、`mcp_static`）和 `secret_name`（`environment_variable`、`env_oauth`）在同一 Vault 的有效凭据中不能重复。重复创建返回 409。

- **匹配键不可变。** 要修改 `mcp_server_url` 或 `secret_name`，需要删除旧凭据，再创建新凭据。

- **每个 Vault 最多包含 100 个凭据。** 超出限制时返回 409。

MCP 类型凭据（`mcp_oauth`、`static_bearer`、`mcp_static`）在创建时会立即连接目标 MCP 服务器探测握手。无法完成握手时，创建请求返回 4xx 错误。`environment_variable` 和 `env_oauth` 不在创建时验证密钥或访问令牌是否有效；无效值会在 Session 访问对应主机时表现为鉴权错误或下游服务错误，但不会阻止 Session 继续运行。

## 在创建 Session 时引用 Vaults

创建 Session 时传 `vault_ids` 数组，把一个或多个 Vaults 挂到 Session：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "agent-20260701120000-abcde",
    "environment_id": "env-20260701120000-fghij",
    "vault_ids": ["vlt-20260701120000-pqrst"],
    "title": "Alice Slack digest"
  }'
```

**运行时行为**：

- 当 Agent 连接到某 MCP URL，且**没有任何凭据匹配** `mcp_server_url` 时，Agent 尝试匿名连接；若服务器要求鉴权则报错。

- **多个 Vaults 都包含匹配凭据时，使用第一个匹配的 Vaults**。

- **Multi Agent 凭据生效范围**：在 [多 Agent](https://ark.volcengine.com/region:cn-beijing/docs/multi-agent) 中，Vaults 凭据**按线程**生效；若某 Agent 自身定义里声明了匹配的 MCP 服务器，该 Agent 用这些凭据鉴权。

> **说明**

> Vault 按 Session 的 `vault_ids` 绑定，不属于沙箱实例配置。多个 Session 即使绑定同一个沙箱实例，也不会自动共享 Vault 或其中的凭据。共享实例下的资源归属详见 [多个 Session 共用实例时的资源边界](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview#shared-sandbox-resource-boundaries)。

## 轮换凭据

密钥值和 `display_name` 可以更新。结构性字段（`mcp_server_url`、`secret_name`、`token_endpoint`、`client_id`） 在创建后即被锁定。要修改结构性字段，删除旧凭据再创建新的：

**Curl**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/vaults/vlt-20260701120000-pqrst/credentials/vcrd-20260701120500-uvwxy \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "auth": {
      "type": "mcp_oauth",
      "access_token": "xoxp-new-...",
      "expires_at": "2099-12-31T23:59:59Z",
      "refresh": {"refresh_token": "xoxe-1-new-..."}
    }
  }'
```

OAuth 凭据的自动刷新信息可按以下方式更新：

- **启用自动刷新**：在 `auth` 中同时提供 `expires_at` 和完整的 `refresh` 对象。`token_endpoint_auth.type` 为 `client_secret_basic` 或 `client_secret_post` 时，同时提供 `client_secret`；为 `none` 时，省略 `client_secret`。

- **更新自动刷新信息**：只提供需要变更的字段，未提供的字段保留原值。可以更新 `refresh_token`、`token_endpoint_auth`、`resource` 和 `scope`，不能修改 `token_endpoint` 和 `client_id`。

## 凭据生命周期

Session 运行期间，平台在使用凭据时重新解析当前值。更新或删除凭据后，后续请求通常会在 5 分钟内使用新的凭据状态，无需重启 Session。

> **说明**

> 新增 `secret_name` 或扩大 `allowed_hosts` 时，已运行的 Session 不会立即生效；需要新建 Session 或重新创建沙箱后生效。

对于已启用自动刷新的 `mcp_oauth`、`env_oauth` 凭据，读取操作会在访问令牌进入 5 分钟刷新窗口时触发自动刷新。刷新成功后，平台持久化新的访问令牌和过期时间；OAuth 服务同时轮换 `refresh_token` 时，平台也会保存新的 `refresh_token`。

### 诊断 OAuth 刷新失败

要检查 `mcp_oauth` 类型的凭证当前是否可用，可调用 [验证 MCP OAuth 凭证有效性](https://ark.volcengine.com/region:cn-beijing/docs/validate-mcp-oauth-api) 接口。

如果凭证中保存了刷新令牌（`refresh_token`），平台会检查访问令牌的过期时间。默认情况下，只有访问令牌已过期或距过期不足 5 分钟时，平台才会用刷新令牌向 OAuth 授权服务器请求新的访问令牌。未记录过期时间时，平台不会发起刷新请求。

探测时，平台使用访问令牌向 `mcp_server_url` 发送 MCP `initialize` 请求。缺少地址或访问令牌时，平台跳过探测。验证结论见响应的顶层 `status` 字段。

| `status`  | 含义                                                                                  | 下一步                                                    |
| --------- | ------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| `valid`   | 凭证当前可用                                                                          | 无需操作                                                  |
| `invalid` | 凭证已失效：MCP 探测判定凭证无效（例如返回 401/403），或 OAuth 刷新被拒绝             | 提示终端用户重新授权并更新凭证                            |
| `unknown` | 无法判定：刷新或探测遇到临时性错误，或未执行实际探测（例如凭证不是 `mcp_oauth` 类型） | 临时性错误可稍后重试；非 `mcp_oauth` 类型不会执行实际探测 |

校验可能触发真实的 OAuth 刷新，并会向 MCP 服务器发起真实探测，不是只读检查。刷新成功时，平台会保存新的访问令牌；如果 OAuth 服务轮换了 `refresh_token`，也会一并更新。

调用前，将示例 URL 中的保管库 ID 和凭证 ID 替换为实际值。

**Curl**

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/vaults/vlt-yyyyMMddHHmmss-pqrs****st/credentials/vcrd-yyyyMMddHHmmss-uvwx****xy/mcp_oauth_validate" \
  -X POST \
  -H "Authorization: Bearer $ARK_API_KEY"
```

响应中的 `mcp_probe` 记录探测方法和收到的 HTTP 响应，`refresh` 记录访问令牌刷新状态。未收到 HTTP 响应时，`http_response` 仍返回对象（`status_code` 为 `0`，`body` 和 `content_type` 为空字符串，`body_truncated` 为 `false`）：

```json
{
  "type": "vault_credential_validation",
  "credential_id": "vcrd-yyyyMMddHHmmss-uvwx****xy",
  "vault_id": "vlt-yyyyMMddHHmmss-pqrs****st",
  "validated_at": "2026-07-15T10:00:00Z",
  "has_refresh_token": false,
  "status": "invalid",
  "mcp_probe": {
    "method": "initialize",
    "http_response": {
      "status_code": 401,
      "content_type": "application/json",
      "body": "{\"error\":\"invalid_token\"}",
      "body_truncated": false
    }
  },
  "refresh": {
    "status": "no_refresh_token",
    "http_response": {
      "status_code": 0,
      "content_type": "",
      "body": "",
      "body_truncated": false
    }
  }
}
```

## 其他操作

- **列出 Vault、凭据**：调用 `GET /vaults` 或 `GET /vaults/{vault_id}/credentials`；分页返回，按最新优先排序。

- 如需停用单个凭据，删除对应凭据；如需停用某个终端用户的全部凭据，删除对应 Vault。删除操作不可恢复。

<a id="doc-2733248"></a>

---

## 运行和管理后台工具任务

> 来源：[https://docs.volcengine.com/docs/82379/2733248?lang=zh](https://docs.volcengine.com/docs/82379/2733248?lang=zh)

当 Bash 命令或视频生成需要较长时间才能完成时，可以通过以下两种方式在后台运行工具：

- 明确要求 Agent 在后台执行 Bash 命令，或调用默认在后台执行的 `video_generate`。工具提交任务后立即返回 `task_id`。

- 让 Bash 命令正常执行。系统默认等待 60 秒。如果命令仍未完成，系统会将同一个任务转为后台运行并返回 `task_id`。

后台工具任务是 Session 下的子资源。它由工具调用产生，不提供单独的创建接口。业务应用可以调用 [查询会话任务列表](https://ark.volcengine.com/region:cn-beijing/docs/list-session-tasks-api)、[查询会话任务](https://ark.volcengine.com/region:cn-beijing/docs/get-session-task-api) 和 [取消会话任务](https://ark.volcengine.com/region:cn-beijing/docs/cancel-session-task-api) 管理任务。在支持后台任务且兼容当前配置的 Session 中，主 Agent 会自动获得 `task_list`、`task_get` 和 `task_kill` 工具，无需手动配置。

## 准备工作

开始前需要：

- **已创建的 API Key**：配置为环境变量 `ARK_API_KEY`，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 。

- **已创建的 Agent**：详情请参见 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent) 。

- **已创建的 Environment**：详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

- 创建一个使用云端 Environment 的 Session。创建方法请参见 [启动 Session](https://ark.volcengine.com/region:cn-beijing/docs/start-session)。

- 为 Agent 配置需要运行的工具。Bash 使用基础工具集，视频生成使用多模态工具集，详情请参见 [Tools](https://ark.volcengine.com/region:cn-beijing/docs/tools)。

- 在本地安装 `curl`，并设置 API Key、Session ID 和可选的 Session 线程 ID：

  ```bash
  export ARK_API_KEY="<ARK_API_KEY>"
  export SESSION_ID="<SESSION_ID>"
  export SESSION_THREAD_ID="<SESSION_THREAD_ID>"
  ```

`SESSION_THREAD_ID` 用于将列表限制在指定 Session 线程；不需要按线程筛选时，可以省略该环境变量，并从请求 URL 中删除 `session_thread_id`。

本章节示例的 Base URL 与鉴权方式详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

## 了解后台任务的运行方式

后台任务适合耗时较长、且不应阻塞 Session 主线程的工具调用。当前支持以下工具：

| 工具             | 进入后台的方式                                                | 运行行为                                                                                                     |
| ---------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| `bash`           | 明确要求 Agent 在后台执行命令，或命令正常执行 60 秒后仍未完成 | 明确在后台执行时立即返回 `task_id`；正常执行时默认等待 60 秒，未完成的同一个任务随后转为后台并返回 `task_id` |
| `video_generate` | 默认在后台执行                                                | 提交后返回 `task_id`，视频生成完成后再由 Agent 读取结果                                                      |

例如，发送“在后台运行测试，并在完成后汇总失败用例”后，Agent 会启动 Bash 后台任务并获得 `task_id`。如果后续消息不依赖该任务结果，Agent 可以继续处理；依赖任务结果的步骤会在任务完成后继续。

> **说明**

> 只要仍有未结束的后台任务或待处理的完成通知，Session 资源的 `status` 会保持 `running`。主线程可能暂时处于等待状态，但这不表示 Session 已进入 `idle`；任务完成通知会唤醒主线程并让 Agent 继续处理。不要只轮询 Session 状态判断后台任务是否完成，应查询对应 Task 的 `state`。

Task 从提交到完成的状态如下：

| 状态        | 说明                                                                                                                 |
| ----------- | -------------------------------------------------------------------------------------------------------------------- |
| `queued`    | 任务已经创建，正在等待执行。                                                                                         |
| `running`   | 工具正在执行，或工具产物正在保存到 Session 工作区。                                                                  |
| `succeeded` | 任务执行成功。查询单个任务时，响应包含 `result`。                                                                    |
| `failed`    | 任务执行失败。根据 `error_code`、`error_message` 和 `result` 排查原因。                                              |
| `cancelled` | 任务已经取消，不会继续执行。                                                                                         |
| `unknown`   | 当前无法确认任务状态。保留 `task_id` 并稍后查询；状态可能恢复为 `running` 或实际结束状态，因此不要将该状态视为成功。 |

## 列出 Session 中的任务

调用 `GET /sessions/{session_id}/tasks`，查看指定 Session 中已经产生的后台任务。正常执行的 `bash` 命令只有转为后台任务后，才会出现在列表中：

```Bash
curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/sessions/${SESSION_ID}/tasks?session_thread_id=${SESSION_THREAD_ID}&state=queued,running&limit=20" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

完整请求参数和响应字段请参见 [查询会话任务列表](https://ark.volcengine.com/region:cn-beijing/docs/list-session-tasks-api)。

列表按创建时间倒序返回。可以使用以下查询参数缩小范围：

| 参数                | 类型    | 说明                                                                  |
| ------------------- | ------- | --------------------------------------------------------------------- |
| `state`             | string  | 按状态过滤。多个状态使用半角逗号分隔，例如 `queued,running`。         |
| `session_thread_id` | string  | 只返回指定 Session 线程创建的任务。省略时返回整个 Session 的任务。    |
| `limit`             | integer | 每页任务数，默认为 20，最大为 50。                                    |
| `cursor`            | integer | 上一页响应中的 `next_cursor`。省略或传入 `0` 时，从最新任务开始查询。 |

响应中的 `items` 只包含任务摘要，不包含 `result`。存在下一页时，继续使用 `next_cursor` 查询：

```Plain Text
{
  "items": [
    {
      "task_id": "task-yyyyMMddHHmmss-5432****21",
      "tool": {
        "name": "bash",
        "tool_use_id": "toolu_02",
        "description": "Run tests in the background"
      },
      "session_id": "sesn-yyyyMMddHHmmss-abcd****de",
      "session_thread_id": "sthr-yyyyMMddHHmmss-abcd****de",
      "state": "running",
      "summary": "在后台运行测试",
      "created_at": 1789032810494,
      "started_at": 1789032813926
    }
  ],
  "next_cursor": 1024
}
```

记录目标任务的 `task_id`：

```bash
export TASK_ID="<TASK_ID>"
```

## 查询任务详情

调用 `GET /sessions/{session_id}/tasks/{task_id}`，查询任务的最新状态：

```Bash
curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/sessions/${SESSION_ID}/tasks/${TASK_ID}" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

完整响应结构请参见 [查询会话任务](https://ark.volcengine.com/region:cn-beijing/docs/get-session-task-api)。

查询单个任务时，任务状态为 `succeeded`、`failed`、`cancelled` 或 `unknown`，响应包含 `result`；任务状态为 `queued` 或 `running` 时不返回。根据任务状态和工具类型，响应包含以下信息：

- **`result.status`**：工具执行结果，取值为 `ok` 或 `error`。

- **`result.content`**：工具返回的文本结果。

- **`result.meta_info`**：用于定位产物或日志的信息。Bash 任务可以返回退出码和标准输出、标准错误日志路径；视频生成任务可以返回生成任务 ID、上游任务 ID、视频地址、生成参数、生成用量、实际产物规格、元数据归档路径和 Session 工作区中的产物路径。

- **`error_code`** **、** **`error_message`**：任务失败、取消或状态未知，且服务端记录了失败原因时的错误信息。

- **`finished_at`**：任务进入结束状态的时间，使用 Unix 毫秒时间戳。

> **说明**

> 列表接口不会返回 `result`。需要读取产物路径、日志位置或错误详情时，必须再查询单个任务。

## 取消任务

调用 `POST /sessions/{session_id}/tasks/{task_id}/cancel`，取消不再需要的后台任务：

```Bash
curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/sessions/${SESSION_ID}/tasks/${TASK_ID}/cancel" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

完整接口说明请参见 [取消会话任务](https://ark.volcengine.com/region:cn-beijing/docs/cancel-session-task-api)。

接口返回 HTTP 200 表示取消请求已经处理，不代表任务一定已经停止。根据响应中的 `state` 和 `message` 判断结果：

| 响应                                             | 含义                                           | 后续处理                   |
| ------------------------------------------------ | ---------------------------------------------- | -------------------------- |
| `state` 为 `cancelled`                           | 任务已经取消                                   | 不需要继续等待任务结果     |
| `state` 为 `queued` 或 `running`，没有 `message` | 取消请求已经受理，任务状态尚未刷新             | 3 秒后重新查询任务         |
| `state` 为 `queued` 或 `running`，带有 `message` | 当前执行阶段未能取消任务，例如视频已经开始生成 | 继续查询，直到任务自然结束 |
| 返回其他结束状态                                 | 任务在取消请求处理前已经结束                   | 按返回状态处理结果         |

如果需要停止指定任务，优先使用取消任务接口。`user.interrupt` 会中断 Session 当前执行过程，并查找当前 Session 中处于 `queued` 或 `running` 状态的任务，再逐个尝试取消。该过程不是原子操作，单个任务取消失败时，其他任务仍会继续处理；它也不保证所有任务均已停止。当一个 Session 中存在多个后台任务时，不要用它替代按 `task_id` 取消。

## 处理任务完成后的事件

后台任务完成时，平台会向对应 Session 发送结果通知。只要 Session 未被显式中断、终止或删除，该通知会唤醒主线程，让 Agent 读取结果并继续处理原任务。显式中断后的迟到通知不会自动恢复执行；Session 已终止或删除时，迟到通知也不会恢复 Session。业务应用仍通过 Session SSE 接收 Agent 回复和状态事件：

1. 保持 SSE 连接，接收任务完成后产生的 Agent 回复。

2. 如果 SSE 中断，先重新建立连接，再查询历史事件补齐中断窗口。

3. 记录 `task_id`。即使错过实时事件，也可以通过 [查询会话任务列表](https://ark.volcengine.com/region:cn-beijing/docs/list-session-tasks-api) 定位任务，再通过 [查询会话任务](https://ark.volcengine.com/region:cn-beijing/docs/get-session-task-api) 读取最新状态和结果。

4. Session 被显式中断时，按第 3 步查询最终结果。需要 Agent 继续处理时，发送新的用户消息；新消息会开始新的处理轮次。

5. Session 已终止时，迟到的结果不会恢复执行。需要继续处理时，创建新的 Session 并重新发起后续步骤，详情请参见 [启动 Session](https://ark.volcengine.com/region:cn-beijing/docs/start-session)。

6. Task 的 `state` 为 `unknown` 时，保留 `task_id` 并稍后查询。该状态可能恢复为 `running` 或实际结束状态，不能作为成功依据。

Session 事件的订阅顺序和断线补查方式，详情请参见 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)。

## 不同智能体类型的差异

通用 Agent 的 `bash` 和 `video_generate` 后台任务都会生成 `task_id`，可通过 Session 任务接口管理。其他智能体类型的差异如下：

| 智能体类型             | 差异                                                                                                                                                                                                                                                                                                |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Codex Agent            | `bash` 命令不会生成 `task_id`，不能通过 Session 任务接口管理；启用 `video_generate` 时，视频生成后台任务会生成 `task_id`，并自动获得 `task_list`、`task_get`、`task_kill` 工具。                                                                                                                    |
| DeepSeek Harness Agent | `bash` 后台任务由 DeepSeek Harness 运行时原生 job 执行，不生成 `task_id`，不会出现在 Session 任务列表接口中；启动后 Session 可正常结束本轮，默认配置下作业完成时会唤醒空闲的主 Agent，配置为 `quiet` 时不自动唤醒。`video_generate` 等工具的后台任务会生成 `task_id`，可通过 Session 任务接口管理。 |

## 使用限制

- 后台工具任务当前支持 `bash` 和 `video_generate`。

- 每个 Session 最多同时运行 32 个工具任务，包括尚未转为后台任务的 `bash` 命令。达到上限后，新任务会失败并返回 `ToolTaskLimitExceeded`。

- 使用自托管 Environment 的 Session 暂不支持后台工具任务。

- 主 Agent 配置了自定义工具时，Session 暂不支持后台工具任务。

- 子 Agent 暂不支持后台执行工具。

- Task 只能由 Agent 的工具调用产生，不能通过 Session Task API 主动创建。

- 取消能力取决于工具的执行阶段。视频已经开始生成时，取消请求不会终止生成，也不会停止计费。

<a id="doc-2781353"></a>

---

## 定时运行 Agent

> 来源：[https://docs.volcengine.com/docs/82379/2781353?lang=zh](https://docs.volcengine.com/docs/82379/2781353?lang=zh)

当同一个 Agent 需要按固定节奏反复处理任务，例如每天生成业务日报、定期巡检数据或按月汇总线索，可以用 **Deployment** 保存一份可重复运行的 Session 启动配置。

Deployment 本身不执行任务，而是保存可复用的 Session 启动配置。到达计划时间或手动触发时，平台会基于这份配置创建新的 Deployment Run 和 Session。不同 Run 不复用对话上下文，每次运行都会从同一批初始事件开始。

## 了解运行对象

使用 Deployment 后，一个重复任务会拆成配置、启动记录、执行会话和初始事件模板。创建计划、临时补跑或排查结果时，先看当前问题属于哪一层，可以避免把“启动成功”误判为“任务完成”：

| 对象           | 说明                                                                                                                    |
| -------------- | ----------------------------------------------------------------------------------------------------------------------- |
| Deployment     | 保存固定的 Agent 版本、Environment、初始事件、资源、Vault 和触发计划。创建或更新后，这份配置只供后续新启动的 Run 使用。 |
| Deployment Run | 记录一次手动或定时启动。Run 成功说明平台已经创建 Session 并受理初始事件，后续 Agent 任务是否完成要继续看 Session。      |
| Session        | 承载一次实际执行。模型输出、工具调用、任务状态和产物都在 Session 及其事件中查看。                                       |
| Initial events | 每个新 Session 收到的第一批事件。当前仅支持 `user.message`。                                                            |

> **说明**

> Deployment Run 只覆盖启动阶段，不覆盖 Agent 的后续执行。接口返回 `session_id` 后，继续查询 Session 详情和事件流，确认模型输出、工具调用和任务状态；不要只凭 Run 成功判断业务任务已经完成。

## 准备资源

开始前，完成以下准备：

- 创建方舟 API Key，并配置为 `ARK_API_KEY`。

- 创建要运行的 Agent，并记录 Agent ID。

- 创建 Environment，并记录 Environment ID。

- 按需准备 Files、Memory Store 和 Vault。

```Bash
export ARK_API_KEY="<ARK_API_KEY>"
export AGENT_ID="<AGENT_ID>"
export ENVIRONMENT_ID="<ENVIRONMENT_ID>"
```

## 配置定时计划

`schedule.expression` 使用严格五段式 cron：

```text
分钟 小时 日期 月份 星期
```

常见配置：

| 场景            | 表达式        | 说明                |
| --------------- | ------------- | ------------------- |
| 每小时整点      | `0 * * * *`   | 每小时第 0 分钟运行 |
| 每天 09:00      | `0 9 * * *`   | 按配置时区每天运行  |
| 工作日 09:00    | `0 9 * * 1-5` | 星期一到星期五运行  |
| 每周一 10:30    | `30 10 * * 1` | 每周一运行          |
| 每月 1 日 08:00 | `0 8 1 * *`   | 当月 1 日运行       |

星期字段支持以下写法：

- **数字**：`0-7`，其中 `0` 和 `7` 都表示周日，其余对应周一至周六。

- **英文简写**：`SUN`、`MON`、`TUE`、`WED`、`THU`、`FRI`、`SAT`，不区分大小写。

- **组合用法**：支持范围、步长，例如 `5-7`（周五到周日）、`1,7`（周一和周日）、`1-7/2`（周一、周三、周五、周日）。

`schedule.timezone` 必须是有效的 IANA 时区，例如 `Asia/Shanghai`、`UTC` 或 `America/New_York`。

> **说明**

> cron 不支持秒、年份、`@daily` 等快捷写法，也不支持 `L`、`W`、`#` 和 `?` 扩展语法。传入六段式表达式会返回参数错误。

## 创建 Deployment

下面的示例适用于“每个工作日北京时间 09:00 生成业务日报”的场景。`schedule.timezone` 取值为 `Asia/Shanghai`，表示 cron 表达式里的 09:00 使用北京时间。

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/deployments" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<EOF
{
    "name": "工作日业务日报",
    "agent": "$AGENT_ID",
    "environment_id": "$ENVIRONMENT_ID",
    "initial_events": [
      {
        "type": "user.message",
        "content": [
          {
            "type": "text",
            "text": "分析昨日业务数据，生成日报并列出异常指标。"
          }
        ]
      }
    ],
    "schedule": {
      "type": "cron",
      "expression": "0 9 * * 1-5",
      "timezone": "Asia/Shanghai"
    }
}
EOF
```

示例中的关键配置如下：

- `agent`：可直接传 Agent ID，也可传对象 `{"type": "agent", "id": "<AGENT_ID>", "version": 1}`；省略 `version` 时服务端固定受理时的最新有效版本，显式传 `version` 时固定该版本。

- `environment_id`：指定每次运行使用的 Environment。

- `initial_events`：指定每次运行创建新 Session 后发送的初始用户消息。

- `schedule.type`：固定为 `cron`；`schedule.expression` 设置工作日 09:00 触发，`schedule.timezone` 指定 cron 表达式使用的时区。

- `resources`：按需挂载文件、记忆库或 TOS 目录；字段与限制见 [创建 Deployment API](https://ark.volcengine.com/region:cn-beijing/docs/create-deployment-api)。

创建成功返回 `deployment` 对象。记录 `id`，后续查询、运行和管理都要使用：

```Bash
export DEPLOYMENT_ID="<DEPLOYMENT_ID>"
```

调用创建接口后，平台只是保存这份配置，不会立刻启动 Session。配置了 `schedule` 时，Deployment 从下一个计划时间开始触发；省略 `schedule` 时，只能通过立即运行接口手动触发。

## 立即运行 Deployment

创建定时计划后，通常可以等待平台在计划时间自动触发。立即运行主要用于两类情况：刚创建或更新 Deployment 后，先确认 Agent、Environment、资源和初始事件能顺利启动；计划外需要补跑一次任务。

> **说明**

> 立即运行接口不幂等。每调用一次，平台都会创建新的 Deployment Run 和 Session。请求超时或返回服务端错误时，先查询该 Deployment 最近的手动 Run，确认没有已经受理的 Run 或 Session，再决定是否重试。

```Bash
curl -sS --fail-with-body -X POST "https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID/run" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

接口会等到 Session 创建完成、初始事件受理完成，并把这次启动的最终状态写入 Run。启动成功时，返回类似下面的 Deployment Run：

```json
{
  "type": "deployment_run",
  "id": "drun-yyyyMMddHHmmss-8k2m****mq",
  "deployment_id": "depl-yyyyMMddHHmmss-4rt6****6u",
  "agent": {
    "type": "agent",
    "id": "agent-yyyyMMddHHmmss-2c7v****v9",
    "version": 3
  },
  "created_at": "2026-10-27T01:00:03Z",
  "trigger_context": {
    "type": "manual"
  },
  "session_id": "sesn-yyyyMMddHHmmss-7v5n****n1"
}
```

重点关注以下字段：

- `id`：Deployment Run ID。

- `session_id`：本次运行创建的 Session ID。

- `trigger_context.type`：手动运行时为 `manual`。

记录返回值：

```Bash
export DEPLOYMENT_RUN_ID="<DEPLOYMENT_RUN_ID>"
export SESSION_ID="<SESSION_ID>"
```

> **说明**

> 如果启动阶段出错，接口会返回 HTTP 错误，不会返回成功的 `deployment_run` 对象。错误信息会包含已经创建的 Run ID。记录这个 ID 后，调用 Run 详情接口查看失败原因；平台不会自动重试这次启动。

> 初始事件发送失败时，Session 可能已经创建，但失败的 Run 不返回 `session_id`。此时可以从 `error.message` 中找到 Session ID，再查询该 Session 的实际状态。确认任务没有继续执行后，再决定是否重新运行。

## 查询运行结果

### 查询 Deployment 列表

只有名称、没有 Deployment ID 时，先查询当前账号和项目中的 Deployment 列表。

列表默认不包含已归档项，怀疑已归档时可传入 `include_archived=true`。

支持按名称搜索，按 Agent、状态或创建时间筛选；完整参数和分页方式见 [查询 Deployment 列表 API](https://ark.volcengine.com/region:cn-beijing/docs/list-deployments-api)。

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/deployments?status=active&limit=1" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

### 查询 Deployment 详情

确认定时计划是否会触发时，查询 Deployment 详情：

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

重点看以下字段：

- `status`：`active` 或 `paused`；已暂停时看 `paused_reason`，区分手动暂停和因错误暂停（`error` 时包含 `error.type` 和 `error.message`）。

- `schedule`：是否配置了定时计划；`schedule.upcoming_runs_at` 是接下来最多 5 个**理论计划时间**（不含调度抖动），用来核对表达式和时区是否符合预期。

- `schedule.last_run_at`：最近一次定时 Run 的理论计划时间；手动补跑不会更新该字段。

> **说明**

> `schedule.upcoming_runs_at` 暂停时仍可能返回，不能据此判断任务正在调度；归档后返回空数组。

完整字段见 [查询 Deployment 详情 API](https://ark.volcengine.com/region:cn-beijing/docs/get-deployment-api)。

### 查询 Run 详情

查询指定 Run 的触发来源和启动结果：

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/deployment_runs/$DEPLOYMENT_RUN_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

成功启动的 Run 会返回 `session_id`：

```json
{
  "type": "deployment_run",
  "id": "drun-yyyyMMddHHmmss-8k2m****mq",
  "deployment_id": "depl-yyyyMMddHHmmss-4rt6****6u",
  "created_at": "2026-10-27T01:00:03Z",
  "trigger_context": {
    "type": "schedule",
    "scheduled_at": "2026-10-27T01:00:00Z"
  },
  "session_id": "sesn-yyyyMMddHHmmss-7v5n****n1"
}
```

启动失败时，Run 会返回 `error`：

```json
{
  "type": "deployment_run",
  "id": "drun-yyyyMMddHHmmss-3m5n****n8",
  "deployment_id": "depl-yyyyMMddHHmmss-4rt6****6u",
  "created_at": "2026-10-27T01:00:03Z",
  "trigger_context": {
    "type": "schedule",
    "scheduled_at": "2026-10-27T01:00:00Z"
  },
  "error": {
    "type": "session_create_error",
    "message": "deployment run drun-yyyyMMddHHmmss-3m5n****n8 failed during session_create_error"
  }
}
```

`error.type` 表示失败阶段，见 [查询 Run 详情 API](https://ark.volcengine.com/region:cn-beijing/docs/get-deployment-run-api)。`error.message` 含 Run ID，Session 创建后失败时还含 Session ID。

排查时按下面的字段组合判断状态：

| **session_id** | **error** | 含义                                                                                                    |
| -------------- | --------- | ------------------------------------------------------------------------------------------------------- |
| 有值           | 不返回    | Session 已经创建，初始事件已经受理；继续查询 Session 判断任务进展。                                     |
| 不返回         | 有值      | 启动失败。根据 `error.type` 和 `error.message` 排查；如果失败发生在初始事件阶段，Session 可能已经创建。 |
| 不返回         | 不返回    | Run 还在启动中。                                                                                        |

### 查询 Run 列表

按 Deployment 查询历史 Run：

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/deployment_runs?deployment_id=$DEPLOYMENT_ID&limit=2" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

- **查某个任务**：传入 `deployment_id` 限定范围。

- **查启动失败**：追加 `has_error=true`，只返回启动失败的记录。

- **核对定时触发或手动补跑**：用 `trigger_type`（`manual`/`schedule`）区分。

> **说明**

> 首次确认定时任务是否触发时不要加 `has_error=true`；没有失败记录不代表没有触发，只代表没有启动失败的 Run。

时间范围、分页等完整参数见 [查询 Deployment Run 列表 API](https://ark.volcengine.com/region:cn-beijing/docs/list-deployment-runs-api)。

定时 Run 的 `trigger_context.type` 为 `schedule`，`scheduled_at` 表示原定触发时间，不包含实际调度延迟。手动 Run 的类型为 `manual`，不返回 `scheduled_at`。

还有更多结果时，响应通过 `next_page` 返回下一页标识。继续查询时，将该值原样传入 `page`，不要解析、修改或自行生成。最后一页不返回 `next_page`，此时停止翻页。

### 查看 Session 执行结果

Run 成功后，使用 `session_id` 查询 Session。Run 详情只能说明启动阶段是否成功；任务是否完成、模型是否报错、工具是否执行成功，都以 Session 状态和事件为准。Deployment 创建的 Session 会记录来源 Deployment ID。

详情请参见 [管理 Session](https://ark.volcengine.com/region:cn-beijing/docs/manage-session) 和 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)。

## 更新运行配置

以下示例将运行时间改为工作日 12:00：

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "工作日午间业务日报",
    "schedule": {
      "type": "cron",
      "expression": "0 12 * * 1-5",
      "timezone": "Asia/Shanghai"
    }
  }'
```

更新接口是局部更新；请求里省略的字段保持原值：

- `description`：传 `null` 或空字符串时清空。

- `schedule`：传 `null` 时移除定时计划，保留手动运行能力。

- `resources`、`vault_ids`、`tags`：传 `null` 或空数组时清空。

- `initial_events`：不能传 `null` 或空数组。

更新后的配置只会被后续新受理的 Run 使用。已经受理的 Run 和已创建的 Session 不会被改写，它们继续使用受理时的配置快照。

## 管理生命周期

### 暂停定时触发

```Bash
curl -sS --fail-with-body -X POST "https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID/pause" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

暂停只停止后续定时触发，不会中断已经受理或正在运行的 Session。需要临时补跑时，暂停期间仍可调用立即运行接口。

### 恢复定时触发

```Bash
curl -sS --fail-with-body -X POST "https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID/unpause" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

恢复时，平台会重新校验固定的 Agent 版本、Environment、Vault 和 Memory Store。`type=file` 资源是否可访问，仍在下一次 Run 启动时校验。恢复不会补跑暂停期间错过的计划，Deployment 会从下一个计划时间继续触发。

### 归档 Deployment

```Bash
curl -sS --fail-with-body -X POST "https://ark.cn-beijing.volces.com/api/v3/deployments/$DEPLOYMENT_ID/archive" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

归档会停止后续触发。归档后，Deployment 不能更新、恢复或手动运行，但仍可以查询 Deployment、历史 Run 和关联 Session；`schedule.upcoming_runs_at` 返回空数组。

> **注意**

> 归档不可恢复。确认 Deployment 不再运行后再归档，并在操作前核对精确的 Deployment ID。

## 了解配置限制

| 配置             | 上限     | 说明                                                                |
| ---------------- | -------- | ------------------------------------------------------------------- |
| `initial_events` | 50 条    | 至少 1 条，当前仅支持 `user.message`。                              |
| `resources`      | 500 项   | Memory Store 最多 10 个。自托管 Environment 不支持挂载资源。        |
| `vault_ids`      | 50 个    | 每个 Vault 必须属于当前账号和项目。                                 |
| `tags`           | 50 项    | 标签键最长 128 字符，标签值最长 256 字符。                          |
| Agent 树模型资源 | 1～50 个 | 主 Agent 和 Subagent 必须至少引用一个模型，且模型提供方必须为方舟。 |
| 推理接入点类型   | 不可混用 | 同一 Agent 树不能同时使用自定义推理接入点和预置接入点。             |
| Run 配置快照     | 1 MiB    | 超出时，创建或更新接口返回 HTTP 413。                               |

模型资源、文件可用性和临时凭据都会在 Run 启动时校验，所以创建 Deployment 不等于后续 Run 一定能启动成功。Agent 配置失效、文件无法访问或临时凭据获取失败时，Run 会失败；如果错误不可恢复，Deployment 还会被自动暂停。

如果挂载 `type=file` 资源，创建、更新或恢复 Deployment 时，平台只校验 `file_id` 和 `mount_path` 的格式。文件是否存在、当前账号是否仍有权限，会在每次 Run 启动时检查。校验失败时，本次 Run 失败，Deployment 也会自动暂停。

<a id="doc-2860548"></a>

---

## 使用分叉会话

> 来源：[https://docs.volcengine.com/docs/82379/2860548?lang=zh](https://docs.volcengine.com/docs/82379/2860548?lang=zh)

分叉（Fork）会复制已有会话的完整对话历史，生成一个新会话。新会话从某个时间点开始独立运行，之后的发展与原会话互不影响。

## 什么时候用 Fork

- **多方案并行探索**：从同一个会话分叉出多个分支，各自按不同方向尝试，选出最优解后再继续。

- **回退重试**：执行到一半发现方向不对，从更早的某个轮次分叉重新开始，不影响当前会话。

- **团队协作审阅**：把会话分叉给其他人，各自审阅或实验后，保留有价值的分支。

- **灰度对比**：用不同模型或参数运行同一段历史，对比效果差异。

## 准备工作

开始前你需要：

- 具备 `ArkAgentDevAccess` 或更高权限的预设策略。按项目隔离权限时，需要具备 `ArkGlobalInitAccess` 和项目级 `ArkAgentDevAccess`，详情请参见 [使用 IAM 管理权限](https://ark.volcengine.com/region:cn-beijing/docs/use-iam-to-manage-permissions)。

- 已创建的 API Key，配置为环境变量 `ARK_API_KEY`，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)。仅有 `ArkAgentDevAccess` 权限的子账号无法创建 API Key，也无法查看 API Key 明文；使用这类账号时，请联系账号管理员获取可用的 API Key。

- 已创建的 Agent：详情请参见 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent)。

- 已创建的 Environment：详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

本章节示例的 Base URL 与鉴权方式详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

发起分叉前，需要准备好：

- 源会话的 `session_id`。

- 源会话至少有**一个已结束的完整轮次**（分叉需要从某个已结束的轮次切出）。

## 理解分叉

分叉的核心是「在某个轮次切一刀，切出来的分支继承分叉点之前的内容」。理解它分三步——先懂轮次（Turn）是什么，再懂怎么指定切在哪一轮（分叉位置），最后懂切出来的分支会继承什么（继承内容）。

### Turn（轮次）与 Turn ID

分叉以「轮次」为切分单位，先理解 Turn。

Agent 每独立执行一次，就形成一个 **Turn（轮次）** ：从收到输入开始（`session.status_running`），到本次工作结束（`session.status_idle`）。发送一条 `user.message`，或者 Goal 自动续跑一轮，都会开启一个新 Turn。

分叉用的 `after_turn_id` / `before_turn_id`，就是事件里的 `turn_id` 字段。

`turn_id` 只出现在轮次内产生的事件上，比如 `agent.message`、`agent.thinking`、`span.*`、`session.thread_status_*`。反之，`session.status_*` 这类会话生命周期事件、以及轮次外合成的 `update_goal` 回显，都不带 `turn_id`——它们不属于任何一轮。

获取 `turn_id` 有两种方式：

- **流式订阅**：通过 [流式获取会话事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api) 实时读取，轮次内事件的 JSON 带有 `turn_id`。

- **按页查询**：通过 [获取会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api) 翻阅历史事件，同样从事件 JSON 中取 `turn_id`。

从目标轮次里任选一个带 `turn_id` 的事件，把它的值复制出来，就是分叉参数。

> Turn 的边界和事件顺序详见 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)。`turn_id` 字段结构见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

### 分叉位置

分叉切在哪个位置，由 `after_turn_id` 和 `before_turn_id` 二选一指定：

| 参数             | 含义                             | 说明                                              |
| ---------------- | -------------------------------- | ------------------------------------------------- |
| `after_turn_id`  | 分叉点**之前**的最后一个 Turn ID | 新会话继承到该 Turn 结束为止（**包含**该 Turn）   |
| `before_turn_id` | 分叉点**之后**的第一个 Turn ID   | 新会话继承到该 Turn 开始之前（**不包含**该 Turn） |

两者都不传时，服务端自动选**源会话最近一个已结束的完整轮次**作为分叉点；如果当前轮次还在运行，就回退到上一个已结束的轮次。

> **说明**

> 分叉位置的 Turn 以 `requires_action` 结束时（如停在等待工具确认）不能作为分叉位置——需要先处理完等待事项，或选择更早的轮次。

### 继承内容

分叉时，有的内容会带入新会话，有的不会：

- **会继承的内容**：

  - **对话历史（截至分叉点）** ：分叉点之前的全部事件都会复制进新会话，只是事件 ID 换成新会话内唯一的 ID，`processed_at` 保持原来的时间戳。因此新会话里第一个模型请求看到的历史，与源会话在分叉点时完全一致。

  - **主线程和子线程上下文**：Thread ID、Turn ID 全部换新，但内容不变。

  - **源会话的 Agent 快照**：未传 `agent` 时完整继承（含 `base_agent_runtime`）；传 `agent` 时仅可覆写模型。

  - **源会话的 Environment**：基于源会话当前环境的 Checkpoint 创建新会话环境。未传 Environment 参数时，新会话 `environment_id` 保留源值。

- **不会继承的内容**：

  - **模型用量（usage）** ：新会话累计用量从 0 开始计算。

  - **当前 Goal**：新会话的当前目标为空（`goal = null`）。源会话里关于目标的对话还在，但新会话不会接着自动续跑；要继续，需要在新会话里重新设置一个目标。

  - **Plan 模式**：分叉后回到默认模式，不继承源会话的 Plan 模式。

  - **正在执行的工具和子 Agent**：这些运行任务属于源会话，不转移。

  - **待审批操作、排队消息**：留在源会话，不转移。

  - **文件/工作区**：Fork 不复制文件。新会话的文件由它的 Environment 提供。

分叉后再使用 Goal 或 Plan，请参见 [Goal 目标](https://ark.volcengine.com/region:cn-beijing/docs/goal) 和 [Plan 规划](https://ark.volcengine.com/region:cn-beijing/docs/ma-plan-mode)。

## 发起分叉会话

发起分叉调用 `POST /api/v3/sessions/{source_session_id}/fork`，共三步：

1. **获取 Turn ID**：通过 [事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api) 或 [事件流](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api) 找到目标轮次的 `turn_id`。

2. **调用分叉接口**：传入 `after_turn_id`（或 `before_turn_id`）及可选的覆写参数，拿到新会话的 `id`。

3. **在新会话中继续**：后续操作（发送事件、订阅事件流、中断、删除）都使用新会话的 ID。

**cURL**

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions/$SOURCE_SESSION_ID/fork" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "after_turn_id": "turn_01JX...",
    "title": "登录改造 - 方案 B",
    "agent": {
      "type": "agent_with_overrides",
      "id": "agent-...",
      "model": {
        "thinking": "enabled",
        "reasoning_effort": "max"
      }
    }
  }'
```

**请求参数**：

- **`after_turn_id`**（string，可选）：分叉点之前的最后一个 Turn ID（含该 Turn），与 `before_turn_id` 二选一。

- **`before_turn_id`**（string，可选）：分叉点之后的第一个 Turn ID（不含该 Turn），与 `after_turn_id` 二选一。

- **`title`**（string，可选）：新会话标题。省略时取源会话标题加后缀。

- **`agent`**（object，可选）：智能体配置覆写。仅支持覆写 `model` 字段（`model`、`speed`、`thinking`、`reasoning_effort`、`service_tier`）；传入 `system`、`tools`、`base_agent_runtime` 等非模型字段返回 400。

- **`environment_id`**（string，可选）：直接使用已有的 Environment ID。允许与 `environment` 同时提供；同时提供时，`environment.id` 必须与 `environment_id` 相同。

- **`environment`**（object，可选）：Environment 覆写配置，以 `id` 为基础覆写运行参数。允许与 `environment_id` 同时提供；同时提供时，`environment.id` 必须与 `environment_id` 相同。

- **`initial_events`**（array，可选）：分叉后立即发送的初始事件列表，仅支持 `user.message`，最多 50 条。

- **`tags`**（array，可选）：标签列表，与源会话标签合并，同 key 以本次为准。

**响应**返回标准的 Session 对象：

```json
{
  "id": "sesn-...",
  "type": "session",
  "status": "idle",
  "environment_id": "env-...",
  "agent": {
    "id": "agent-...",
    "type": "agent",
    "name": "test_doc-1130",
    "version": 1
  },
  "created_at": "2026-11-30T07:50:26Z",
  "updated_at": "2026-11-30T07:50:26Z"
}
```

核心字段：

- **`id`**：新会话 ID（`sesn-...`）。后续全部操作使用此 ID。

- **`status`**：默认 `idle`；传入 `initial_events` 时可能为 `running`。

- **`agent`**：会话生效的 Agent 快照。

- **`forked_from`**：分叉来源，返回源会话 ID 和分叉位置。

<a id="doc-2553727"></a>

---

## 上传与挂载文件

> 来源：[https://docs.volcengine.com/docs/82379/2553727?lang=zh](https://docs.volcengine.com/docs/82379/2553727?lang=zh)

本文介绍如何在方舟 Managed Agents 中上传和挂载输入文件、在 Session 运行时管理文件资源，以及查询 Agent 生成的产物。

Managed Agents 支持挂载通过 [文件输入(Files API)](https://ark.volcengine.com/region:cn-beijing/docs/file-api) 或 [TOS 对象存储](https://www.volcengine.com/docs/6349/74820?lang=zh) 上传的文件，再将文件作为 Session 资源挂载到沙箱环境目录中。Agent 可以读取这些输入文件，并将最终产物写入 `/mnt/session/outputs/`。

> **说明**

> 挂载 TOS 文件前，需要确保 TOS 和 Managed Agents 在同一火山账号中。

## 上传文件

你可以使用 Files API 或 TOS 上传需要被 Agent 读取的文件。

- **使用 Files API**：

  先将本地文件上传到 Files API。上传成功后，平台会返回 `file_id`，后续创建 Session 或向运行中的 Session 追加文件资源时都需要使用该 ID。

  > **说明**

  > 设置 `purpose=agent`，指定该文件供 Agent 使用。

  ```Bash
  file=$(
    curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/files" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      -F 'purpose=agent' \
      -F 'file=@path/of/your/file'
  )

  FILE_ID=$(jq -er '.id' <<<"$file")

  echo "File ID: $FILE_ID"
  ```

- **使用 TOS 上传**：

  以下示例使用 TOS Python SDK 上传本地文件，更多使用方式，请参考 [TOS 官方文档](https://www.volcengine.com/docs/6349/74820?lang=zh) 。

```python
import os
import tos

ak = os.getenv("TOS_ACCESS_KEY")
sk = os.getenv("TOS_SECRET_KEY")

endpoint = "tos-cn-beijing.volces.com"
region = "cn-beijing"

bucket_name = "<BUCKET_NAME>"
object_key = "<OBJECT_KEY>"   # The path of the uploaded file. For example: agent-files/skill.md
file_name = "/path/of/your/file"  # Local file path

try:
    client = tos.TosClientV2(ak, sk, endpoint, region)

    result = client.put_object_from_file(
        bucket_name,
        object_key,
        file_name,
    )

    print("upload success")
    print("request_id:", result.request_id)
    print("etag:", result.etag)

except tos.exceptions.TosClientError as e:
    print("client error:", e.message)
    print("cause:", e.cause)

except tos.exceptions.TosServerError as e:
    print("server error code:", e.code)
    print("request_id:", e.request_id)
    print("message:", e.message)
    print("status_code:", e.status_code)
    print("request_url:", e.request_url)

except Exception as e:
    print("unknown error:", str(e))
```

## 在创建 Session 时挂载文件

创建 Session 时，在 `resources` 数组中声明需要挂载的文件。

> **说明**

> 如果 Session 绑定独立沙箱实例，`resources` 中不能包含 TOS 类型。需要在实例中访问 TOS 时，在创建实例时通过 `config_overrides.mounts` 配置，详见 [配置实例级 TOS 挂载](https://ark.volcengine.com/region:cn-beijing/docs/sandbox-instance-overview#configure-instance-tos-mounts)。`file` 和 `memory_store` 类型的资源仍可使用。

> **说明**

> 你也可以在 [Sessions 页面](https://ark.volcengine.com/region:cn-beijing/managed-agents/sessions?projectName=default) 创建 Session。

- **通过 Files ID 挂载**：

每个文件资源至少需要包含 `type` 和 `file_id`。

`mount_path` 可选。建议设置 `mount_path`，让 Agent 可以从稳定、可读的路径访问文件。如果不显式指定路径，请确保上传文件名足够清晰，便于 Agent 识别文件用途。

```bash
session=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "agent": "$AGENT_ID",
  "environment_id": "$ENVIRONMENT_ID",
  "resources": [
    {
      "type": "file",
      "file_id": "$FILE_ID",
      "mount_path": "target/mounting/path/of/the/file"
    }
  ]
}
EOF
)

SESSION_ID=$(jq -er '.id' <<<"$session")

echo "Session ID: $SESSION_ID"
```

> **说明**

> `mount_path` 为云端沙箱中的目标挂载路径，通过 `file_id` 传入的文件将按照指定路径挂载到 `/mnt/session/uploads/` 目录中。

> 挂载时如指定 `my-skills/skill-1.md` 路径，挂载文件路径为 `/mnt/session/uploads/my-skills/skill-1.md`。

挂载后，平台会为该 Session 内的文件实例生成新的 `file_id`。这些 Session 内副本不计入用户的文件存储额度。

- **从 TOS 挂载**：

```bash
session=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "agent": "$AGENT_ID",
  "environment_id": "$ENVIRONMENT_ID",
  "resources": [
    {
      "type": "tos",
      "tos_bucket": "<BUCKET_NAME>",
      "tos_key": "path/of/the/tos/directory/"
    }
  ]
}
EOF
)

SESSION_ID=$(jq -er '.id' <<<"$session")

echo "Session ID: $SESSION_ID"
```

> **说明**

- > `tos_key` 需为 TOS 桶中的一个目录，且必须以 `/` 结尾。例如 `project-resources/`。

- > 文件将被挂载至云端沙箱的 `/mnt/session/storage/` 目录中。

- > 这种方式只适用于未绑定独立沙箱实例的 Session。绑定实例后，TOS 目录改为在创建实例时通过 `config_overrides.mounts` 挂载，挂载路径由 `mount_path` 指定。

## 挂载多个文件

如果一次任务需要多个输入文件，可以在 `resources` 中添加多个条目。单个 Session 最多支持挂载 100 个文件。

以 Files ID 为例：

```json
{
  "resources": [
    { "type": "file", "file_id": "<FILE_ID_1>" },
    { "type": "file", "file_id": "<FILE_ID_2>" },
    { "type": "file", "file_id": "<FILE_ID_3>" }
  ]
}
```

## 在 Session 运行时添加和查询文件

Session 创建后，可以通过 Session Resources API 继续添加文件，并查询当前已挂载的资源。

以下示例沿用前面创建 Session 后写入的 `$SESSION_ID`；添加 Files API 文件时也沿用上传步骤写入的 `$FILE_ID`。

### 添加文件资源

```bash
resource=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions/$SESSION_ID/resources" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "type": "file",
  "file_id": "$FILE_ID"
}
EOF
)

RESOURCE_ID=$(jq -er '.id' <<<"$resource")

echo "Resource ID: $RESOURCE_ID"
```

### 查询文件资源

```Bash
# List session resources
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions/$SESSION_ID/resources" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

> **说明**

> 当前仅支持添加和查询文件资源，不支持更新或移除已挂载的资源。需要调整已挂载的文件集合时，创建新的 Session，并仅挂载仍需使用的文件。

## 获取 Session 运行时产物

Agent 将需要交付的文件写入 `/mnt/session/outputs/` 后，平台会将这些文件注册为当前 Session 下 `purpose=agent` 的文件。需要在你的服务中展示或下载报告、图片、视频、文档或代码等产物时，通过 Files API 获取：

1. 调用 `GET /files?scope_id=<session_id>&purpose=agent`，分页查询该 Session 的 Agent 产物。

2. 从列表响应中获取文件 ID、文件名、文件大小、MIME 类型和 `download_url`。

3. 使用 `download_url` 下载文件内容。

Seedance Managed Agent 生成的图片和视频也遵循相同规则。生成工具会将最终产物写入 `/mnt/session/outputs/` 并注册到 Files API，业务系统通过 Session ID 查询和下载产物。

```Bash
# List files associated with a session.
curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/files?scope_id=$SESSION_ID&purpose=agent" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

> **说明**

- > 需要及时感知产物新增、更新或删除，而不想持续轮询 Files API 时，可以订阅 Webhook 的 `output_file.created`、`output_file.updated`、`output_file.deleted` 事件。事件携带所属 Session、文件路径和变更类型。订阅和接收方法请参见 [使用 Webhook 接收事件通知](https://ark.volcengine.com/region:cn-beijing/docs/receive-webhook-events)，事件正文结构请参见 [Webhook 事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/webhook-events-reference)。

- > `scope_id` 只筛选当前 Session 下已注册为 `purpose=agent` 的输出产物，不包含通过 `resources` 挂载到 `/mnt/session/uploads/` 的输入文件副本，也不按 `/mnt/session/storage/` 中的用户 TOS 对象做目录扫描。查询挂载输入文件，调用 [查询会话资源列表](https://ark.volcengine.com/region:cn-beijing/docs/list-resources-api)。

列表响应中的 `download_url` 是服务端签发的预签名下载地址，具有时效性。

创建 Session 前，按产物的保留要求选择存储方式：

| 你的配置                                          | 产物位置                                                                                                                                                    | 你需要做什么                                                                     |
| ------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| 不配置 `config.tos`                               | 方舟公共 TOS                                                                                                                                                | 在平台 TTL 到期前下载所需文件。删除 Session 时，平台会清理默认存储中的关联产物。 |
| 在 Environment 或 Session 覆写中配置 `config.tos` | 你的 TOS Bucket。平台从 outputs 目录注册产物时，Files API 写入前缀为 `{prefix}outputs/{env-id}/{session-id}/`；最终对象路径以响应中的 `tos.object_key` 为准 | 在 TOS 中管理对象生命周期。删除 Session 不会删除 Bucket 中的对象。               |

配置 Environment 产物存储及按 Session 临时覆写的方法，详情请参见 [配置产物存储](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment#configure-output-storage) 和 [覆写产物存储](https://ark.volcengine.com/region:cn-beijing/docs/start-session#override-output-storage)。

> **说明**

> 需要保存 Agent 产物时配置 `config.tos`，对应 Files API 登记的输出产物存储位置。需要挂载输入或共享数据时，未绑定独立实例的 Session 可配置 `resources` 中的 `type: tos`，对应沙箱内的 `/mnt/session/storage/`；绑定独立实例的 Session 改为在创建实例时通过 `config_overrides.mounts` 挂载。

## 支持的文件类型

Agent 可以处理多种文件类型。常见类型包括：

- 源代码文件，例如 `.py`、`.js`、`.ts`、`.go`、`.rs` 等。

- 数据文件，例如 `.csv`、`.json`、`.xml`、`.yaml`。

- 文本文档，例如 `.txt`、`.md`。

- 归档文件，例如 `.zip`、`.tar.gz`；Agent 可以在沙箱中使用 bash 解压后处理。

- 二进制文件；是否能正确处理取决于沙箱内是否具备相应工具。

## 使用建议

- 挂载到沙箱中的文件是只读副本。Agent 可以读取这些文件，但不能直接修改原始上传文件。

- 如果任务需要产出修改后的版本，应将结果写入沙箱中的新路径。

- 需要回传的输出文件，应在任务说明中要求 Agent 写入 `/mnt/session/outputs/`。需要长期保存时，为 Environment 配置自己的 TOS Bucket，并在 TOS 中管理对象生命周期。

- 创建 Session 前确认本次任务需要的输入文件。Session 运行期间不能移除已挂载的文件资源。

<a id="doc-2553728"></a>

---

## 持久化记忆

> 来源：[https://docs.volcengine.com/docs/82379/2553728?lang=zh](https://docs.volcengine.com/docs/82379/2553728?lang=zh)

本文介绍如何在方舟 Managed Agents 中使用记忆存储（Memory Store），为 Agent 提供可跨 Session 保留的长期记忆。

默认情况下，每个 Session 都从新的上下文开始。Session 结束后，Agent 在本次运行中积累的偏好、约定、排障经验或业务背景不会自动带到下一次任务中。Memory Store 用于保存这些可复用信息，并在后续 Session 中重新挂载给 Agent 使用。

## 基本概念

一个 Memory Store 可以保存多条 Memory。每条 Memory 都通过独立的 `path` 标识，便于按用途组织，并在不同 Session 中复用。

Memory 的创建、读取、更新和删除不依赖 Session。要让 Agent 在运行过程中使用这些内容，需要在创建 Session 时将 Memory Store 挂载为资源。

挂载 Memory Store 后，`access` 决定 Agent 可以执行的操作。您也可以通过控制台直接管理 Memory。

## 创建 Memory Store

创建 Memory Store 时必须提供 `name`；`description` 可选。提供 `description` 时，该字段会展示给 Agent，用于说明这个 Store 中保存的内容和使用场景。

```bash
store=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/memory_stores" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "name": "<MEMORY_STORE_NAME>",
      "description": "<MEMORY_STORE_DESCRIPTION>"
    }'
)

STORE_ID=$(jq -er '.id' <<<"$store")

echo "Memory Store ID: $STORE_ID"
```

返回的 Memory Store ID 通常形如 `memstore-...`。创建 Session 并挂载记忆时，需要传入该 ID。

## 预置 Memory 内容

在 Agent 开始运行前，可以先向 Store 中写入参考资料，例如项目规范、用户偏好、输出格式、术语表等。

根据写入数量选择接口：

- **写入单条 Memory**：调用 [创建记忆](https://ark.volcengine.com/region:cn-beijing/docs/create-memory-api)，适合补充零散内容。

- **批量写入 Memory**：调用 [批量创建记忆](https://ark.volcengine.com/region:cn-beijing/docs/batch-create-memories-api)，适合初始化术语表、用户偏好或输出模板。

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/memory_stores/$STORE_ID/memories" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "path": "/<MEMORY_1>.md",
    "content": "<CONTENT_OF_THE_MEMORY>"
  }'
```

单条 Memory 的内容上限为 100 KiB（102400 字节），约 25K tokens。单个 Store 最多保存 2,000 条 Memory。建议将记忆拆成多个小而聚焦的文件，避免使用长文档。

## 挂载 Memory Store 到 Session

Memory Store 需要在创建 Session 时通过 `resources` 数组挂载。与文件资源不同，Memory Store 只能在 Session 创建时挂载，不支持在运行中的 Session 中追加或移除。

在 `resources` 数组中，将资源 `type` 设置为 `memory_store`，并通过 `memory_store_id` 指定要挂载的 Memory Store。

以下示例将访问权限显式设置为 `read_only`，使 Agent 可以读取 Memory Store，但不能修改其中的内容。

```bash
session=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "agent": "$AGENT_ID",
  "environment_id": "$ENVIRONMENT_ID",
  "resources": [
    {
      "type": "memory_store",
      "memory_store_id": "$STORE_ID",
      "access": "read_only"
    }
  ]
}
EOF
)

printf '%s\n' "$session"

SESSION_ID=$(jq -er '.id' <<<"$session")
```

`access` 默认为 `read_write`。如果 Agent 会处理用户输入、网页内容或第三方工具输出等不可信内容，需要谨慎授予写权限。一次成功的 Prompt Injection 可能把恶意内容写入 Store，后续 Session 又会将其作为可信记忆读取。对于共享规范、知识库、术语表等参考内容，建议使用 `read_only`。

单个 Session 最多挂载 10 个 Memory Store。可以按不同使用场景拆分 Store，例如分别管理用户偏好、项目上下文和团队共享规范。

## Agent 如何访问 Memory

- **`read_only`**：Agent 可以浏览、读取和搜索 Memory，但不能修改内容。

- **`read_write`**：Agent 除了读取 Memory，还可以创建、更新、删除或移动内容。修改会保存在挂载的 Memory Store 中，供后续 Session 继续使用。

- Agent 对 Memory 的读取会作为普通工具调用出现在 Session 事件流中，例如 `agent.tool_use` 和 `agent.tool_result`。

Memory Store 中的内容不会自动注入模型上下文。挂载后，需要在 Agent 的系统提示词（System Prompt）中明确要求 Agent 先读取相关记忆再回答；否则即使挂载了 Memory Store，Agent 也可能不会使用其中的内容。

## 查看和编辑 Memory

您可以通过 [查询记忆列表](https://ark.volcengine.com/region:cn-beijing/docs/list-memories-api)、[查询记忆详情](https://ark.volcengine.com/region:cn-beijing/docs/get-memory-api)、[更新记忆](https://ark.volcengine.com/region:cn-beijing/docs/update-memory-api) 和 [删除记忆](https://ark.volcengine.com/region:cn-beijing/docs/delete-memory-api) 查询和维护 Memory，用于审核内容、修正错误或清理过期信息。

### 查询 Memory 列表

可通过 `path_prefix` 按路径前缀浏览 Memory，类似查看目录。

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/memory_stores/$STORE_ID/memories?path_prefix=/&order_by=path&depth=2" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  | jq -r '.data[] | "\(.type)  \(.path)"'
```

### 读取 Memory

读取单条 Memory 会返回完整内容。

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/memory_stores/$STORE_ID/memories/$MEMORY_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  | jq -r '.content'
```

### 创建 Memory

`create` 会在指定 `path` 下新建 Memory；如果路径已存在，不会覆盖原内容。修改已有 Memory 请使用更新接口。

```bash
memory=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/memory_stores/$STORE_ID/memories" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "path": "/path/of/the/memory.md",
      "content": "<CONTENT_OF_THE_MEMORY>"
    }'
)

MEMORY_ID=$(jq -r '.id' <<<"$memory")
MEMORY_SHA=$(jq -r '.content_sha256' <<<"$memory")
```

### 更新 Memory

更新接口可修改内容、路径，或同时修改二者。修改路径可用于重命名或归档。

> **说明**

> 修改 `path` 会生成新的记忆 ID，旧 ID 立即失效；继续使用旧 ID 查询会返回 404 `ResourceNotFound`。

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/memory_stores/$STORE_ID/memories/$MEMORY_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "path": "/new/path.md"
  }'
```

### 删除 Memory

即使所属 Memory Store 已挂载到 Session，也可以删除单条 Memory。删除后，相关 Session 无法再读取该条目，原 `path` 可用于重新创建同名记忆；重复删除返回 404 `ResourceNotFound`。

```Bash
curl -sS --fail-with-body -X DELETE "https://ark.cn-beijing.volces.com/api/v3/memory_stores/$STORE_ID/memories/$MEMORY_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

## 管理 Memory Store

除创建外，Memory Store 还支持查询、删除等操作。

### 查询 Store 列表

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/memory_stores" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

### 删除 Store

> **注意**

> 删除 Memory Store 前确认业务影响：删除会一并移除其中的全部 Memory，且不支持恢复。即使 Store 已挂载到 Session，也可以删除；删除后，相关 Session 无法继续访问该 Store 及其中的 Memory。

```Bash
curl -sS --fail-with-body -X DELETE "https://ark.cn-beijing.volces.com/api/v3/memory_stores/$STORE_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

## 最佳实践

当 Store 达到 2,000 条 Memory 上限后，新 Memory 写入会失败。已有 Memory 仍可读取和更新。建议按以下方式管理长期记忆：

- **按用途拆分 Store**：不要把所有内容放进一个通用 Store。可以按用户、团队共享知识、项目上下文分别建 Store。

- **在接近上限前整理内容**：定期删除过期或重复 Memory，或将碎片化内容整理成更稳定的摘要 Store。

<a id="doc-2709555"></a>

---

## 使用 Dream 整理长期记忆

> 来源：[https://docs.volcengine.com/docs/82379/2709555?lang=zh](https://docs.volcengine.com/docs/82379/2709555?lang=zh)

当 Agent 在多个 Session 中积累了重复、过期或相互冲突的记忆时，逐条人工整理会越来越慢，也容易遗漏历史任务中的稳定规律。**Dream** 可以按照指定规则整理已有记忆和相关 Session，在后台生成一份独立的新 Memory Store，供后续任务复用。

## 场景说明

根据需要解决的问题选择 Dream 的使用方式：

| 场景         | 何时使用                                                   | 带来的价值                                                       |
| ------------ | ---------------------------------------------------------- | ---------------------------------------------------------------- |
| 定期整理     | Memory Store 已积累重复、过期或冲突的内容。                | 减少记忆噪声，为后续 Session 保留稳定结论。                      |
| 冷启动记忆库 | 尚未建立长期记忆，但已有可复用的历史 Session。             | 将历史对话转化为第一份记忆库，避免重新整理和录入。               |
| 提炼特定主题 | 主 Memory Store 包含多个主题，需要为特定任务准备专用记忆。 | 隔离相关知识，减少无关内容对 Agent 检索和判断的干扰。            |
| 跨用户沉淀   | 多个用户反复遇到相似问题，并形成了可复用的解决方法。       | 剥离身份信息后，将个人经验转化为团队可复用的问题模式和解决步骤。 |

以下任务不适合使用 Dream：

- **修改单条 Memory 的局部内容**：直接调用 Memory 更新接口。

- **在 Session 运行过程中立即记录新信息**：创建 Session 时以 `read_write` 挂载 Memory Store，并在系统提示词或任务指令中明确要求 Agent 写入需要长期保留的信息。

## 核心概念

- **输入 Memory Store**：提供整理前的长期记忆。只从历史对话冷启动时，可以使用空 Store。

- **历史 Session**：提供本次整理的对话素材。每个 Dream 需要选择 1～100 个相关 Session。

- **Instructions**：定义保留范围、隐私剥离、冲突处理和输出结构。

- **Dream**：在后台执行记忆筛选、合并、去重和归档。

- **输出 Memory Store**：保存整理结果，与输入 Memory Store 相互独立。

## 工作机制

Dream 按以下顺序处理记忆：

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/dream-memory-consolidation-flow.svg)

## 整理并挂载长期记忆

以下步骤从准备输入开始，依次创建 Dream、等待任务结束、检查输出，并在结果符合预期后挂载到新的 Session。

### 1. 准备输入

Dream 读取一个 Memory Store 和 1～100 个历史 Session。输入范围直接影响整理质量：

- **整理已有记忆**：选择需要去重、更新或重新组织的 Store。

- **从历史 Session 冷启动**：先创建一个空 Store，再将它作为输入。

- **提炼特定主题**：选择包含通用背景的主 Store。

- 只选择与本次整理目标相关的 Session，排除测试会话、无效对话和不应长期保存的临时信息。

- 检查敏感信息，确保后续 Instructions 包含对应的剥离规则。

执行示例前，完成以下准备：

- 本地已安装 cURL 和 `jq`。

- `MODEL_ID` 对应的模型已在当前项目中开通。

- 输入 Memory Store 和历史 Session 属于当前账号和项目。

记录输入资源和执行模型，后续示例继续使用这些环境变量：

```bash
export ARK_API_KEY="<ARK_API_KEY>"
export MODEL_ID="<MODEL_ID>"
export INPUT_MEMORY_STORE_ID="<INPUT_MEMORY_STORE_ID>"
export SESSION_ID_1="<SESSION_ID_1>"
export SESSION_ID_2="<SESSION_ID_2>"
```

> **注意**

> 不要把包含未脱敏个人信息的 Session 直接用于团队级整理。如果 Instructions 没有明确要求剥离姓名、邮箱、URL、订单号等身份信息，输出可能继续保留这些内容。

### 2. 创建 Dream

使用示例中的 Instructions 创建 Dream；需要调整整理规则时，参见 [编写 Instructions 的最佳实践](https://www.volcengine.com/docs/82379/2709555#instructions) 。

```bash
dream=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/dreams" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "inputs": [
    {
      "type": "memory_store",
      "memory_store_id": "$INPUT_MEMORY_STORE_ID"
    },
    {
      "type": "sessions",
      "session_ids": [
        "$SESSION_ID_1",
        "$SESSION_ID_2"
      ]
    }
  ],
  "model": "$MODEL_ID",
  "instructions": "保留稳定偏好和已验证结论；删除重复、过期和包含个人身份的信息；按主题组织结果。",
  "output_memory_store_name": "dream-curated-memory",
  "output_memory_store_description": "Dream 整理后的长期记忆"
}
EOF
)

printf '%s\n' "$dream"

DREAM_ID=$(jq -er '.id' <<<"$dream")
OUTPUT_MEMORY_STORE_ID=$(
  jq -er '.outputs[] | select(.type == "memory_store") | .memory_store_id' <<<"$dream"
)

export DREAM_ID OUTPUT_MEMORY_STORE_ID
printf 'Dream ID: %s\n' "$DREAM_ID"
printf 'Output Memory Store ID: %s\n' "$OUTPUT_MEMORY_STORE_ID"
```

脚本从响应中记录 `DREAM_ID` 和 `OUTPUT_MEMORY_STORE_ID`。后续示例继续使用这两个变量。

> **说明**

> 创建响应返回 `OUTPUT_MEMORY_STORE_ID`，只表示服务端已经为本次任务分配输出 Memory Store。Dream 处于 `pending` 或 `running` 状态时，不能读取、修改或挂载该 Store。等待任务结束后，按 [检查输出](https://www.volcengine.com/docs/82379/2709555#verify-output) 处理。

### 3. 跟踪任务

通过 [查询 Dream](https://ark.volcengine.com/region:cn-beijing/docs/get-dream-api) 接口轮询任务，直到状态变为 `completed`、`failed` 或 `canceled`。

| 状态        | 说明                                                                                              |
| ----------- | ------------------------------------------------------------------------------------------------- |
| `pending`   | 任务已受理，正在等待执行。                                                                        |
| `running`   | 任务正在读取输入并整理记忆。                                                                      |
| `completed` | 任务已完成，输出 Memory Store 可以挂载、读取和修改。                                              |
| `failed`    | 任务执行失败。通过 `error.type` 和 `error.message` 定位原因；输出 Memory Store 可能保留部分结果。 |
| `canceled`  | 任务已取消；输出 Memory Store 可能为空，也可能保留取消前生成的部分结果。                          |

`pending` 和 `running` 不是失败状态，客户端应继续查询。Dream 最长执行 48 小时；任务超过该时限后进入 `failed` 状态，`error.type` 为 `timeout`。

以下脚本每 30 秒查询一次，最多等待 48 小时。任务结束后，脚本更新 `OUTPUT_MEMORY_STORE_ID`；如果任务失败或取消，还会输出错误信息并提示检查部分结果：

```bash
MAX_ATTEMPTS=5760
POLL_INTERVAL_SECONDS=30
status=""

for ((attempt = 1; attempt <= MAX_ATTEMPTS; attempt++)); do
  dream=$(
    curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/dreams/$DREAM_ID" \
      -H "Authorization: Bearer $ARK_API_KEY"
  )

  status=$(jq -er '.status' <<<"$dream")
  printf 'Dream status: %s (%d/%d)\n' "$status" "$attempt" "$MAX_ATTEMPTS"

  case "$status" in
    completed | failed | canceled)
      break
      ;;
  esac

  if ((attempt < MAX_ATTEMPTS)); then
    sleep "$POLL_INTERVAL_SECONDS"
  fi
done

if [[ "$status" != "completed" && "$status" != "failed" && "$status" != "canceled" ]]; then
  printf 'Dream did not reach a terminal state within 48 hours.\n' >&2
  exit 1
fi

OUTPUT_MEMORY_STORE_ID=$(
  jq -er '.outputs[] | select(.type == "memory_store") | .memory_store_id' <<<"$dream"
)

export OUTPUT_MEMORY_STORE_ID
printf 'Output Memory Store ID: %s\n' "$OUTPUT_MEMORY_STORE_ID"

if [[ "$status" == "failed" || "$status" == "canceled" ]]; then
  jq -r '.error.message // ("Dream ended with status: " + .status)' <<<"$dream" >&2
  printf 'Inspect the output Memory Store before deciding whether to use it.\n' >&2
fi
```

> **任务跟踪说明**

- > **取消任务**：取消 `pending` 或 `running` 状态的任务时，[取消 Dream](https://ark.volcengine.com/region:cn-beijing/docs/cancel-dream-api) 接口先记录取消意图。接口响应仍可能返回 `pending` 或 `running`，需要继续查询，直到任务结束。

- > **查看用量**：使用 `usage` 查看任务实际消耗的输入、输出和缓存 token 数。`usage=null` 表示当前响应暂未提供用量数据。

- > **查看运行时长**：使用 `running_time` 查看 Dream 排除空闲间隔后的累计运行时长，单位为秒。暂未获得该值时返回 `null`。

- > **查询历史任务**：通过 [查询 Dream 列表](https://ark.volcengine.com/region:cn-beijing/docs/list-dreams-api) 接口按状态或输入 Memory Store 筛选任务，并按创建时间排序。响应包含 `next_page` 时，将该值原样传入下一次请求。

- > **定位错误**：HTTP 请求失败时，详情请参见 [错误码](https://ark.volcengine.com/region:cn-beijing/docs/error-codes) 。Dream 已受理后发生的异步错误通过 `error.type` 和 `error.message` 返回。

### 4. 检查输出

状态为 `completed` 时，验收输出 Memory Store。状态为 `failed` 或 `canceled` 时，只检查是否残留部分结果，并结合 `error.type` 和 `error.message` 排查原因；不要将该 Store 直接投入后续 Session。

以下脚本列出第一页中的 Memory，并读取第一条 Memory 的完整内容：

```bash
memories=$(
  curl -sS --fail-with-body \
    "https://ark.cn-beijing.volces.com/api/v3/memory_stores/$OUTPUT_MEMORY_STORE_ID/memories?limit=100&path_prefix=/&order_by=path&depth=2" \
    -H "Authorization: Bearer $ARK_API_KEY"
)

jq -r '.data[] | select(.type == "memory") | [.id, .path] | @tsv' <<<"$memories"

MEMORY_ID=$(
  jq -r '[.data[] | select(.type == "memory")][0].id // empty' <<<"$memories"
)

if [[ -z "$MEMORY_ID" ]]; then
  printf 'No Memory is available in the output store.\n' >&2
  exit 1
fi

curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/memory_stores/$OUTPUT_MEMORY_STORE_ID/memories/$MEMORY_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  | jq '{path, content}'

NEXT_PAGE=$(jq -r '.next_page // empty' <<<"$memories")
if [[ -n "$NEXT_PAGE" ]]; then
  printf 'More Memories are available. Continue with page=%s.\n' "$NEXT_PAGE"
fi
```

响应包含 `next_page` 时，将该值作为下一页标识继续查询，直到检查完全部 Memory。状态为 `completed` 时，重点验收以下内容：

1. 主题范围是否符合 Instructions。

2. 重复和冲突内容是否已经合并。

3. 目录路径是否方便 Agent 检索。

4. 隐私信息和过期内容是否已经移除。

根据任务状态和检查结果选择后续动作：

| 任务状态               | 输出检查结果                         | 后续动作                                                           |
| ---------------------- | ------------------------------------ | ------------------------------------------------------------------ |
| `completed`            | 全部验收项通过。                     | 以 `read_only` 方式挂载到新的 Session。                            |
| `completed`            | 只有少量内容或路径不正确。           | 更新、移动或删除对应 Memory，再重新验收。                          |
| `completed`            | 整体范围、冲突处理或目录结构不正确。 | 调整输入或 Instructions 后重新创建 Dream。                         |
| `failed` 或 `canceled` | Store 为空或只包含部分结果。         | 仅检查已有结果，不直接投入后续 Session；确认无用后删除输出 Store。 |

### 5. 使用或删除输出

状态为 `completed` 且验收通过后，创建新的 Session 并挂载输出 Memory Store：

```bash
export AGENT_ID="<AGENT_ID>"
export ENVIRONMENT_ID="<ENVIRONMENT_ID>"
```

```bash
session=$(
  curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d @- <<EOF
{
  "agent": "$AGENT_ID",
  "environment_id": "$ENVIRONMENT_ID",
  "resources": [
    {
      "type": "memory_store",
      "memory_store_id": "$OUTPUT_MEMORY_STORE_ID",
      "access": "read_only"
    }
  ]
}
EOF
)

printf '%s\n' "$session"

SESSION_ID=$(jq -er '.id' <<<"$session")
export SESSION_ID
```

创建成功后，响应中的 `id` 是新 Session 的 ID。示例显式使用 `read_only`，避免新 Session 修改已验收的整理结果。

如果 Agent 需要继续更新该 Store，将 `access` 改为 `read_write`。

- **修正输出**：如果只有少量内容或路径不符合预期，直接更新、移动或删除输出 Store 中的对应 Memory，再重新验收。

- **重新整理**：如果整体范围、冲突处理或目录结构不符合预期，调整输入或 Instructions 后重新创建 Dream。确认新结果可用后，再删除旧的输出 Store。

- **保留输入**：输入 Memory Store 不会被自动切换或删除，可以继续作为原始版本或回退依据。

- **删除输出**：确认输出内容不再需要后，[删除输出 Memory Store](https://ark.volcengine.com/region:cn-beijing/docs/delete-memory-store-api)，不会影响输入 Store。删除后 Store 及其中的 Memory 不支持恢复。

## 计费说明

Dream 任务包含以下两项费用：

- **记忆整理模型调用费用**：按照任务实际消耗的输入、输出和缓存 token 计费。通过 `usage` 查看本次任务的 token 用量。

- **Agent 运行时费用**：Dream 在后台执行记忆整理时会使用 Agent 运行时，按照实际运行时长计费。通过 `running_time` 查看排除空闲间隔后的累计运行时长。

计费公式：`Dream 费用 = 记忆整理模型调用费用 + Agent 运行时费用`。模型单价、Agent 运行时单价和账单结算规则，详情请参见 [Managed Agents 计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#managed-agents)。

## 编写 Instructions 的最佳实践

Instructions 用于描述整理目标、保留与排除范围、冲突处理方式和输出结构，不适合指定单条 Memory 的精确修改。

一份可执行的 Instructions 通常包含以下信息：

- **整理目标**：说明输出 Memory Store 服务于什么任务。

- **保留范围**：说明需要保留的主题、事实和稳定偏好。

- **排除范围**：说明需要忽略的噪声、过期内容和隐私信息。

- **合并规则**：说明如何处理重复、冲突或时间不同的记录。

- **组织方式**：说明期望的主题分组和路径结构。

可以从以下模板开始：

```text
整理目标：<输出 Memory Store 服务的任务>
保留范围：<需要保留的主题、事实和稳定偏好>
排除范围：<需要移除的噪声、过期内容和隐私信息>
冲突处理：<冲突信息的选择依据和适用条件>
输出结构：<期望的主题分组和路径>
```

例如，整理代码审查记忆：

```text
整理目标：生成供后续代码审查 Session 使用的长期记忆。
保留范围：代码风格偏好、项目约定和已验证的排障方法。
排除范围：一次性调试记录、姓名、邮箱、URL 和账号标识。
冲突处理：保留时间较新的结论，并记录结论的适用条件。
输出结构：按 topics/code-review、topics/project-rules 和 topics/troubleshooting 分类。
```

Dream 适合批量筛选、合并和重组信息，不保证按文件路径或段落位置完成定点修改。只需调整某条 Memory 时，直接调用 Memory 更新接口。

## API 参考

- **创建 Dream API**：[创建 Dream](https://ark.volcengine.com/region:cn-beijing/docs/create-dream-api)

- **查询 Dream API**：[查询 Dream](https://ark.volcengine.com/region:cn-beijing/docs/get-dream-api)

- **查询 Dream 列表 API**：[查询 Dream 列表](https://ark.volcengine.com/region:cn-beijing/docs/list-dreams-api)

- **取消 Dream API**：[取消 Dream](https://ark.volcengine.com/region:cn-beijing/docs/cancel-dream-api)

- **删除 Memory Store API**：[删除 Memory Store](https://ark.volcengine.com/region:cn-beijing/docs/delete-memory-store-api)

<a id="doc-2781263"></a>

---

## 配置上下文压缩

> 来源：[https://docs.volcengine.com/docs/82379/2781263?lang=zh](https://docs.volcengine.com/docs/82379/2781263?lang=zh)

单个 Session 的对话历史会随着交互持续增长。配置生效后，运行时会按保存的策略判断是否需要压缩上下文，以控制后续模型调用使用的上下文长度。

压缩只调整后续模型调用看到的上下文，不删除 Session 的 Event 记录。需要查询完整交互历史时，调用 [查询会话事件列表](https://ark.volcengine.com/region:cn-beijing/docs/list-events-api) 。需要查看事件字段含义时，参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

## 工作原理

`context_management` 是一个最多包含一项策略的数组。当前策略类型固定为 `compaction`。

你可以按任务范围选择配置位置：

1. 只有当前 Session 需要不同策略时，才在创建 Session 的 `agent` 对象中设置 `context_management`，并将 `agent.type` 设为 `agent_with_overrides`。

2. 后续 Session 都需要同一策略时，将 `context_management` 保存到 Agent 版本。

3. 没有自定义上下文压缩策略时，不传 `context_management`，由运行时使用平台默认行为。

创建 Session 后，系统只将显式保存的策略冻结到 Agent 配置快照中。后续更新基础 Agent 不会改变已有 Session。查询 Agent 或 Session 时，通用 Agent 与 Seedance Managed Agent 的响应可能展示平台当前默认策略或默认阈值，当前默认阈值为 `192000` token；Codex Agent 与 DeepSeek Harness Agent 不返回该默认展示值，未显式配置时按各自运行时默认策略执行。

> **说明**

> 上下文压缩、上下文缓存和长期记忆解决的问题不同：

- > **上下文压缩**：缩短单个 Session 提交给模型的历史内容。

- > **上下文缓存**：复用重复输入，降低推理延迟和输入 token 成本。

- > **长期记忆（Memory Store）**：跨 Session 保存并复用长期信息。

## 为 Agent 配置上下文压缩

需要让后续 Session 默认使用同一策略时，在创建 Agent 或更新 Agent 时配置 `context_management`：

```json
{
  "context_management": [
    {
      "type": "compaction",
      "compact_threshold": 100000,
      "instructions": "保留任务目标、已确认事实、关键标识、执行结果、未完成事项和下一步。"
    }
  ]
}
```

`compact_threshold` 控制自动压缩何时触发。只有需要固定触发阈值时才传入该字段；省略该字段或传 `null` 时，运行时使用默认阈值。通用 Agent 与 Seedance Managed Agent 的查询响应会展示当前默认值 `192000` token；Codex Agent 与 DeepSeek Harness Agent 不展示该默认值，按各自运行时默认策略执行。

`instructions` 用于指导系统生成压缩摘要。只有需要改变摘要关注点时才填写；没有自定义要求时，可以省略、传 `null` 或传空字符串。DeepSeek Harness Agent 不支持自定义压缩指令，传入非空值会返回 400 `InvalidParameter`，使用运行时内置压缩提示词；Seedance Managed Agent 使用内置压缩提示词。

不同智能体类型的阈值与提示词规则如下：

| 智能体类型                           | `compact_threshold` 取值范围                              | `instructions`                                                                  |
| ------------------------------------ | --------------------------------------------------------- | ------------------------------------------------------------------------------- |
| 通用 Agent 与 Seedance Managed Agent | 50000～模型上下文窗口的 80%                               | 支持；Seedance Managed Agent 使用内置压缩提示词                                 |
| Codex Agent                          | 1～模型上下文窗口的 100%                                  | 支持；也可通过 `base_agent_runtime.compact_prompt` 配置，两者同时配置时必须一致 |
| DeepSeek Harness Agent               | 50000～模型上下文窗口的 80%，且不超过主模型窗口减去 16384 | 不支持；传入非空值返回 400，使用运行时内置压缩提示词                            |

Codex Agent 还支持通过 `base_agent_runtime.model_auto_compact_token_limit` 配置自动压缩阈值；与 `context_management[].compact_threshold` 同时配置时必须相等。

完整请求字段、取值规则和响应结构，详情请参见 [创建智能体](https://ark.volcengine.com/region:cn-beijing/docs/create-agent-api) 和 [更新智能体](https://ark.volcengine.com/region:cn-beijing/docs/update-agent-api)。

### 更新或清除策略

更新 Agent 时，`context_management` 会整体替换当前配置：

| 请求值                 | 服务端处理                    | 后续 Session 的行为                                              |
| ---------------------- | ----------------------------- | ---------------------------------------------------------------- |
| 省略或 `null`          | 保留当前 Agent 版本中的配置。 | 继续继承原策略。                                                 |
| `[]`                   | 清除 Agent 的自定义策略。     | 使用平台默认压缩策略；查询响应可展示平台当前默认策略和默认阈值。 |
| 单条 `compaction` 策略 | 整体替换当前配置。            | 继承新策略。                                                     |

> **说明**

> 传入 `[]` 的含义是回到平台默认压缩策略，不是关闭压缩。当 Session 历史持续增长并达到平台默认阈值（当前为 `192000` token）时，运行时仍会按默认策略判断是否需要压缩较早的上下文，避免后续模型调用因上下文过长失败。当前接口不提供关闭自动压缩的配置项。

> **说明**

> `compact_threshold` 的取值范围随智能体类型不同：通用 Agent 与 Seedance Managed Agent 为 50000～模型上下文窗口的 80%，Codex Agent 为 1～模型上下文窗口的 100%，DeepSeek Harness Agent 为 50000～模型上下文窗口的 80% 且不超过主模型窗口减去 16384。超过上限时请求返回 400 `InvalidParameter`。

## 为 Session 配置上下文压缩

如果只有当前任务需要不同策略，创建 Session 时设置 `agent.context_management`，并将 `agent.type` 设为 `agent_with_overrides`。覆写只写入当前 Session 的 Agent 配置快照，不创建新的 Agent 版本，也不影响其他 Session。

```json
{
  "agent": {
    "type": "agent_with_overrides",
    "id": "<AGENT_ID>",
    "context_management": [
      {
        "type": "compaction",
        "compact_threshold": 80000,
        "instructions": "保留代码片段、变量名、技术决策、测试结果和下一步。"
      }
    ]
  },
  "environment_id": "<ENVIRONMENT_ID>"
}
```

Session 覆写支持以下三种传值方式：

- **省略或传 ** **`null`**：继承所选 Agent 版本的配置。

- **传 ** **`[]`** ：清除继承的自定义策略，改用平台默认压缩策略；查询响应可展示平台当前默认策略和默认阈值。

- **传入一项**：整体替换所选 Agent 版本的策略。

完整请求结构，详情请参见 [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api)。

## 查询配置

查询 Agent 或 Session 时，通用 Agent 与 Seedance Managed Agent 的响应会显示上下文管理策略，当前平台默认阈值为 `192000` token；Codex Agent 与 DeepSeek Harness Agent 不返回默认阈值：

- 已显式保存 `compact_threshold` 时，响应返回保存的阈值。

- 已保存 `compaction` 策略但未保存 `compact_threshold` 时，通用 Agent 与 Seedance Managed Agent 的响应保留已保存的 `instructions` 并显示平台当前默认阈值；Codex Agent 与 DeepSeek Harness Agent 不返回该默认阈值。

- 未保存自定义上下文压缩策略，或已通过 `[]` 清除自定义策略时，通用 Agent 与 Seedance Managed Agent 的响应可显示一条 `compaction` 策略和平台当前默认阈值；Codex Agent 与 DeepSeek Harness Agent 不返回该默认值。

- 多智能体 Session 中，每个成员的 `context_management` 来自该成员创建时冻结的配置快照；响应展示默认值时，也不会改写成员快照。

查询响应中显示的默认值仅用于展示，不会写回 Agent 版本或 Session 快照；该默认展示值只适用于通用 Agent 与 Seedance Managed Agent。客户端如果把通用 Agent 与 Seedance Managed Agent 的查询结果原样用于创建或更新请求，默认阈值 `192000` 会被保存为显式配置，之后不再跟随平台默认值变化。要继续使用平台默认阈值，创建或更新时省略 `compact_threshold` 或传 `null`。

压缩真正发生时，Session 事件流会返回 `agent.thread_context_compacted` 事件。该事件用于确认线程上下文已经完成摘要压缩，详情请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

## 配置限制

- `context_management` 最多包含一项，`type` 固定为 `compaction`。

- 显式配置的 `compact_threshold` 下限：通用 Agent、Seedance Managed Agent 与 DeepSeek Harness Agent 为 50000，Codex Agent 为 1。

- Agent 更新只影响之后创建的 Session，不改写已有 Session 的配置快照。

- Session Upgrade 不支持修改 `context_management`。需要使用新策略时，更新 Agent 后创建新 Session。

<a id="doc-2553729"></a>

---

## Advisor

> 来源：[https://docs.volcengine.com/docs/82379/2553729?lang=zh](https://docs.volcengine.com/docs/82379/2553729?lang=zh)

Advisor 是方舟 Managed Agents 提供的进阶能力，属于 `evolution`（演进工具）下的核心能力之一，也是「Agent 自我进化」能力的重要组成部分。开启后，当 Agent 在执行任务过程中多次执行失败、遇到当前模型无法处理的问题时，会自动唤起更强的顾问模型提供指导，帮助 Agent 突破能力边界、提升复杂任务的完成质量。

本文介绍如何为 Agent 开启和使用 Advisor。

> **说明**

> 此为邀测能力，如需使用，提交 [测试申请工单](https://console.volcengine.com/auth/login?redirectURI=%2Fworkorder%2Fcreate%3Fstep%3D2%26SubProductID%3DP00001166)。

## Advisor 配置说明

Advisor 是 `evolution` 工具集中的一个子工具，通过 Agent 的 `tools` 字段配置。

配置结构如下：

```json
{
  "tools": [
    {
      "type": "evolution",
      "configs": [
        {
          "name": "advisor",
          "enabled": true
        }
      ]
    }
  ]
}
```

> **说明**

> 当前不支持在 `evolution` 工具集上配置 `default_config`，也不支持为 `advisor` 单独配置 `permission_policy`。

字段说明

---

**tools[].type** `string` `必填`

工具类型，固定为 `evolution`。

---

**tools[].configs** `object[]` `必填`

演进工具的子工具配置列表。`tools[].type` 为 `evolution` 时，必须包含 `name` 为 `advisor` 的配置项。

---

configs.**name** `string` `必填`

子工具名称，Advisor 对应值为 `advisor`。

---

configs.**enabled** `boolean` `选填`

是否启用该子工具。默认值：`true`。

## 准备工作

开始前你需要：

- 具备 `ArkAgentDevAccess` 或更高权限的预设策略。按项目隔离权限时，需要具备 `ArkGlobalInitAccess` 和项目级 `ArkAgentDevAccess`，详情请参见 [使用 IAM 管理权限](https://ark.volcengine.com/region:cn-beijing/docs/use-iam-to-manage-permissions)。

- 已创建的 API Key，配置为环境变量 `ARK_API_KEY`，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)。仅有 `ArkAgentDevAccess` 权限的子账号无法创建 API Key，也无法查看 API Key 明文；使用这类账号时，请联系账号管理员获取可用的 API Key。

- 已创建的 Agent：详情请参见 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent)。

- 已创建的 Environment：详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

本章节示例的 Base URL 与鉴权方式详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

## 开启 Advisor

### 控制台方式

1. 进入 [Agent 管理页面](https://ark.volcengine.com/region:cn-beijing/managed-agent/agents) 。

2. 点击「创建 Agent」，或在已有 Agent 卡片上点击「编辑」。

3. 在「05 高级参数」区域，找到「Advisor」开关，打开即可。

4. 点击「保存」。

开启后，该 Agent 的所有新 Session 都会自动启用 Advisor 能力。

### API 方式

创建或更新 Agent 时，在 `tools` 中挂载 `evolution` 类型并配置 `advisor` 即可开启。

#### 创建时开启

**cURL**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/agents \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "my-advisor-agent",
    "model": {
      "id": "doubao-seed-2-1-pro-260628"
    },
    "system": "你是一个资深的代码工程师，负责处理复杂的编码和故障排查任务。",
    "tools": [
      {
        "type": "agent_toolset_20260916"
      },
      {
        "type": "evolution",
        "configs": [
          {
            "name": "advisor",
            "enabled": true
          }
        ]
      }
    ]
  }'
```

示例响应如下：

```Plain Text
{
  "id": "agent-yyyyMMddHHmmss-a1b2****e5",
  "type": "agent",
  "name": "my-advisor-agent",
  "version": 1,
  "model": {
    "id": "doubao-seed-2-1-pro-260628",
    "speed": "standard"
  },
  "tools": [
    {
      "type": "agent_toolset_20260916",
      "default_config": {
        "enabled": true
      }
    },
    {
      "type": "evolution",
      "configs": [
        {
          "name": "advisor",
          "enabled": true
        }
      ]
    }
  ],
  "created_at": "2026-07-02T07:03:55Z",
  "updated_at": "2026-07-02T07:03:55Z"
}
```

#### 更新已有 Agent

> **说明**

> 更新时需要传入当前 `version`，版本号不匹配会更新失败。仅更新 `display_name` 时不生成新版本；更新 `advisors`、`system` 等版本化字段时，即使提交值与当前版本相同，也会生成新版本。

**cURL**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/agents/{agent_id} \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "version": 1,
    "tools": [
      {
        "type": "agent_toolset_20260916"
      },
      {
        "type": "evolution",
        "configs": [
          {
            "name": "advisor",
            "enabled": true
          }
        ]
      }
    ]
  }'
```

> **注意**

> `tools` 使用覆盖逻辑。请求体一旦传入 `tools`，系统会用该数组整体覆盖 Agent 当前的 `tools` 配置，不会在原有基础上追加。如果你只想新增或调整某个工具，需要先读取当前 Agent 的 `tools`，再把「需要保留的工具 + 新的工具」一起写回请求体。

## 工作方式

开启 Advisor 后，Agent 在 Session 中执行任务时，遇到以下情况会自动唤起顾问模型：

- Agent 多次执行失败，无法通过自身能力解决

- 当前模型返回工具调用异常、输出格式错误

- 反复卡在同一问题无法推进

- 系统提示词中引导的关键决策节点

顾问模型会接收完整的任务上下文，给出指导建议后，Agent 继续执行。整个过程无需人工干预。

## 观察 Advisor 调用

Advisor 的调用过程可以通过控制台 Debug 模式观测。当前公开的 Session 事件结构中未定义独立的 Advisor 调用事件；通过事件流 API 可以继续观察 Agent 消息、工具调用、状态变化等会话执行过程。

查看方式：

- **控制台 Debug 模式**：在 Agent 调试页面切换到 Debug 模式，可直观看到 Advisor 调用的时间点和内容。

- **事件流 API**：通过 Session Events 接口获取完整事件流，编程方式处理会话执行事件。

事件流的使用方式详见 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)。

## 系统提示词建议

开启 Advisor 后，建议在系统提示词中明确告知 Agent 何时应该寻求顾问帮助，以获得更好的效果。以下是一段参考模板：

```text
你是一个专业的代码工程师。你有一个顾问模型可以提供更高级的架构指导和代码审查。

在以下情况下，请主动寻求顾问的帮助：
1. 在开始编写复杂代码之前，先咨询架构设计方案
2. 当你连续两次尝试同一问题仍未解决时
3. 当你需要在多个技术方案之间做选择时
4. 在任务完成前，进行最终的代码质量审查

对于顾问的建议，请认真考虑并采纳。如果你有充分的理由认为建议不适用，可以坚持自己的方案，但需要在回复中说明原因。
```

## 计费说明

Advisor 调用产生的 Token 费用按顾问模型的价格单独计费，不计入执行模型的用量。具体计费规则请参见 [Managed Agents 计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#managed-agents)。

> **说明**

> Beta 阶段 Advisor 功能可能有免费额度或优惠政策，具体以控制台公示为准。

<a id="doc-2553730"></a>

---

## 编排 Multi Agent

> 来源：[https://docs.volcengine.com/docs/82379/2553730?lang=zh](https://docs.volcengine.com/docs/82379/2553730?lang=zh)

当一次任务需要代码审查、测试设计等不同角色共同完成时，可以使用 Multi Agent。主 Agent（Main Agent）负责拆分任务、选择子 Agent（Subagent），并把各角色的结果汇总成最终答复。

本文以评审一个 Python 登录接口为例。你将为主 Agent 配置代码审查员和测试工程师两个固定成员，再创建 Session、提交评审任务，并通过 Thread 查看各成员的执行过程。开始前，准备 API Key、模型 ID、一个可用的 Environment，以及两个成员 Agent 的 ID 和版本号。

## 选择协作模式

方舟支持 `multiagent_20261001` 和 `coordinator` 两种 Multi Agent 配置。先根据任务是否需要持续协作、跨层派发和运行时角色选择配置，再准备子 Agent。

| 对比项                                               | `multiagent_20261001`                          | `coordinator`                                 |
| ---------------------------------------------------- | ---------------------------------------------- | --------------------------------------------- |
| 成员字段                                             | `subagents`                                    | `agents`                                      |
| 成员来源                                             | 预定义 Agent、Self 和 Inline Agent             | 预定义 Agent                                  |
| 将使用 `multiagent_20261001` 的 Agent 作为预定义成员 | 支持                                           | 不支持                                        |
| 委派方式                                             | 目标 Thread 接受任务后，派发方继续执行         | 委派方等待子 Agent 执行结束                   |
| 结果返回                                             | 结果异步回投给创建目标 Thread 的父 Thread      | 结果作为本次委派的工具结果返回                |
| Thread 生命周期                                      | Thread 保留在当前 Session 中，可以继续接收任务 | 每次委派创建一次性 Thread，委派结束后不再复用 |
| 子 Agent 层级                                        | 最多 3 层                                      | 最多 1 层                                     |

### `multiagent_20261001` 模式

`multiagent_20261001` 适合多个角色在独立 Thread 中持续协作，或需要子 Agent 继续派生和派发任务的场景。它遵循以下规则：

- 子 Agent Thread 创建后会保留在当前 Session 中，可以继续接收任务，也可以单独中断或归档。

- 目标 Thread 接受任务后，派发方可以继续处理自己的工作，不需要等待。

- 一个 Agent 可以向同一 Session 中已有的其他子 Agent Thread 派发任务，包括同层或不同层的 Thread。派发方不会直接收到目标 Thread 的执行结果。

- 子 Agent 的结果始终异步回投给创建它的父 Thread，而不是最近一次派发任务的 Thread。父 Thread 处于 `idle` 时，结果会唤醒它；父 Thread 仍在运行时，结果会排队等待处理。

- 只要还有 Thread 正在运行，Session 就会保持 `running`。所有 Thread 都不再运行后，Session 才会进入 `idle`；此时仍需根据 `stop_reason` 判断任务已经结束，还是正在等待外部操作。

  ![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/multiagent-thread-result-routing.svg)

### `coordinator` 模式

> **说明**

> `coordinator` 为兼容模式，仅用于维护已有配置，不推荐新业务使用。新业务请使用 `multiagent_20261001`。

> `coordinator` 的 `agents` 仅支持 `type: agent` 的预定义 Agent；`self` 仅适用于 `multiagent_20261001.subagents.predefined_agents`。

`coordinator` 适合由主 Agent 依次调用固定成员、并在每次调用中直接等待结果的任务。它遵循以下规则：

- 每次委派创建一个一次性子 Thread。

- 主 Agent 会等待子 Agent 完成任务，收到结果后再继续处理。

- 子 Agent 的最终输出作为本次委派的工具结果返回给委派方。

- 委派完成后，一次性子 Thread 变为 `idle`，仍可通过线程接口查询。

  ![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/coordinator-delegation-result-routing.svg)

本文后续以 `multiagent_20261001` 为例，介绍子 Agent 来源、配置和 Session 管理。若现有 Agent 使用 `coordinator`，迁移限制参见 [从 coordinator 迁移](https://www.volcengine.com/docs/82379/2553730#migrate-from-coordinator)。

## 使用场景

`multiagent_20261001` 支持三种子 Agent 来源。你可以根据角色是否固定、是否需要复用，以及是否要在任务运行时创建临时角色进行选择：

| 来源         | 说明                                                     | 适用场景                                 | 配置方式                                        |
| ------------ | -------------------------------------------------------- | ---------------------------------------- | ----------------------------------------------- |
| 预定义 Agent | 提前创建并可以锁定版本的 Agent                           | 角色和能力已经稳定，需要在多次任务中复用 | 在 `predefined_agents` 中引用已有 Agent         |
| Self         | 复用当前 Agent 的模型和能力，但单独保存对话上下文        | 需要并行处理多个同类子任务               | 在 `predefined_agents` 中加入 `{"type":"self"}` |
| Inline Agent | 由主 Agent 在任务运行时定义的临时角色，不创建 Agent 资源 | 事先无法确定角色或分工                   | 将 `inline_agents.type` 设为 `enabled`          |

三种来源可以同时使用。API 请求中，`multiagent.type` 设为 `multiagent_20261001`，并在 `multiagent.subagents` 中配置这些来源。

Self 只复用当前 Agent 的模型、系统提示词和能力，不会复制其预定义成员列表。Inline Agent 也不会获得创建它的 Agent 的成员列表。

## 配置主 Agent

### 准备成员和委派规则

使用已有 Agent 作为固定成员时，先创建成员并记录 Agent ID 和版本号。详情请参见 [Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent)。

以下示例使用两个固定成员：

| 角色       | 职责                                             |
| ---------- | ------------------------------------------------ |
| 代码审查员 | 检查代码质量、架构和安全风险，输出问题与修改建议 |
| 测试工程师 | 设计测试用例，说明覆盖范围和未覆盖风险           |

配置本地环境变量：

```Bash
export ARK_API_KEY="<ARK_API_KEY>"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
export COORDINATOR_MODEL_ID="<MODEL_ID>"
export REVIEWER_AGENT_ID="<REVIEWER_AGENT_ID>"
export REVIEWER_AGENT_VERSION="<REVIEWER_AGENT_VERSION>"
export TESTER_AGENT_ID="<TESTER_AGENT_ID>"
export TESTER_AGENT_VERSION="<TESTER_AGENT_VERSION>"
```

Self 和 Inline Agent 都不需要提前创建 Agent 资源。主 Agent 选择 Self 后，系统会创建一个新的子 Agent Thread。它使用主 Agent 在本次 Session 中的模型、系统提示词、工具、MCP 和技能，但会单独保存对话上下文。Inline Agent 则由主 Agent 在任务运行时定义角色和系统提示词，并使用独立 Thread。

主 Agent 的系统提示词需要回答三个问题：

1. 每个固定成员负责什么。

2. 什么情况下创建 Self 或 Inline Agent。

3. 收到成员结果后如何汇总并回复。

固定成员的名称和职责需要与配置一致。名称相似或职责重叠时，主 Agent 更容易选错成员。

如果允许主 Agent 创建 Inline Agent，还需要明确以下边界：

- Inline Agent 使用创建它的 Agent 的模型、工具、MCP 和技能。创建时不能单独增加或减少这些能力。

- 委派内容需要包含职责、必要背景、预期产物和文件责任。

- 大段中间产物写入共享文件系统，消息只传递文件路径和结论摘要。

- 用户只与主 Agent 交互，子 Agent 的结果由主 Agent 统一汇总。

以下提示词片段可以作为起点：

```Text
你负责完成产品方案，并根据任务复杂度选择协作方式。

- 代码审查交给代码审查员。
- 测试设计交给测试工程师。
- 多个同类子任务可以创建 Self 并行处理。
- 无法预设的专业角色可以按需创建 Inline Agent。

委派时说明职责、背景、预期产物和文件路径。
收到全部必要结果后，汇总为一个最终答复。
```

### 创建主 Agent

以下 cURL 使用两个预定义 Agent、一个 Self 和已启用的 Inline Agent 创建主 Agent，并锁定预定义 Agent 的版本：

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${COORDINATOR_MODEL_ID:?Set COORDINATOR_MODEL_ID}"
: "\\${REVIEWER_AGENT_ID:?Set REVIEWER_AGENT_ID}"
: "\\${REVIEWER_AGENT_VERSION:?Set REVIEWER_AGENT_VERSION}"
: "\\${TESTER_AGENT_ID:?Set TESTER_AGENT_ID}"
: "\\${TESTER_AGENT_VERSION:?Set TESTER_AGENT_VERSION}"

COORDINATOR_SYSTEM='你有以下团队成员：

【代码审查员】
- 检查代码质量、架构和安全风险。
- 输出问题列表、严重程度和修改建议。
- 不负责编写新功能。

【测试工程师】
- 设计测试用例并检查覆盖范围。
- 输出测试用例、覆盖范围和未覆盖风险。
- 不修改产品需求。

先拆分任务，再分别委派。收到全部结果后，汇总为最终结论。'
export COORDINATOR_SYSTEM

main_agent_payload=$(
  jq -n \
    --arg model_id "$COORDINATOR_MODEL_ID" \
    --arg system "$COORDINATOR_SYSTEM" \
    --arg reviewer_id "$REVIEWER_AGENT_ID" \
    --argjson reviewer_version "$REVIEWER_AGENT_VERSION" \
    --arg tester_id "$TESTER_AGENT_ID" \
    --argjson tester_version "$TESTER_AGENT_VERSION" \
    '{
      name: "engineering-lead",
      model: {id: $model_id},
      system: $system,
      multiagent: {
        type: "multiagent_20261001",
        subagents: {
          type: "enabled",
          inline_agents: {type: "enabled"},
          predefined_agents: [
            {type: "agent", id: $reviewer_id, version: $reviewer_version},
            {type: "agent", id: $tester_id, version: $tester_version},
            {type: "self"}
          ]
        }
      }
    }'
)

main_agent=$(
  curl -sS --fail-with-body "$ARK_BASE_URL/agents" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$main_agent_payload"
)

export COORDINATOR_AGENT_ID
export COORDINATOR_AGENT_VERSION
COORDINATOR_AGENT_ID=$(jq -er '.id' <<<"$main_agent")
COORDINATOR_AGENT_VERSION=$(jq -er '.version' <<<"$main_agent")

printf 'Main Agent ID: %s\n' "$COORDINATOR_AGENT_ID"
printf 'Main Agent version: %s\n' "$COORDINATOR_AGENT_VERSION"
```

脚本将主 Agent ID 和版本号写入 `COORDINATOR_AGENT_ID` 和 `COORDINATOR_AGENT_VERSION`。确认这两个变量均不为空后，再创建 Session。字段说明参见 [创建智能体](https://ark.volcengine.com/region:cn-beijing/docs/create-agent-api)。

脚本提交的核心配置如下：

```JSON
{
  "type": "multiagent_20261001",
  "subagents": {
    "type": "enabled",
    "inline_agents": {"type": "enabled"},
    "predefined_agents": [
      {"type": "agent", "id": "<REVIEWER_AGENT_ID>", "version": 1},
      {"type": "agent", "id": "<TESTER_AGENT_ID>", "version": 1},
      {"type": "self"}
    ]
  }
}
```

`subagents` 决定主 Agent 能否创建子 Agent，以及可以使用哪些子 Agent 来源：

- `subagents.type` 设为 `disabled` 时，主 Agent 不派生子 Agent。

- `inline_agents.type` 设为 `disabled` 时，主 Agent 只能从 `predefined_agents` 中选择成员。

- 没有预定义成员时，传入 `predefined_agents: []`。

> **说明**

> 当 `subagents.type` 为 `enabled` 时，省略 `inline_agents` 表示允许创建 Inline Agent。若要禁止任务运行时创建临时角色，必须显式传入 `"inline_agents": {"type": "disabled"}`。

**子 Agent 使用哪些配置**

创建 Session 后，三类子 Agent 按以下规则确定模型和能力配置：

| 来源         | 使用的配置                                                                       | 后续更新的影响                                                    |
| ------------ | -------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| 预定义 Agent | 使用创建 Session 时记录的成员 Agent 配置，包括模型、系统提示词、工具、MCP 和技能 | 之后更新成员 Agent，不会改变当前 Session                          |
| Self         | 使用主 Agent 在本次 Session 中的模型、系统提示词、工具、MCP 和技能               | 如果创建 Session 时临时修改了主 Agent 配置，Self 也使用修改后的值 |
| Inline Agent | 运行时定义名称和系统提示词，模型、工具、MCP 和技能与创建它的 Agent 相同          | 不创建独立 Agent 资源，能力也不能在创建时单独调整                 |

同一 Session 中的子 Agent 共享 Environment、Sandbox、文件系统和已绑定的 Vault 凭据，但不会自动共享对话历史。因此，创建 Session 时就需要确定 Environment 和需要挂载的 Vault 凭据。

> **说明**

> 共享文件系统不等于共享上下文。一个 Thread 写入文件后，其他 Thread 可以读取该文件，但主 Agent 不会自动获得写入过程和结论。子 Agent 需要显式回传文件路径和摘要。

**配置限制**

- 固定成员列表最多包含 20 项；同一 `predefined_agents` 名册中 `{"type":"self"}` 最多出现一次，同一 Agent ID 也不能重复引用（同一 Agent 的不同版本视为重复）。

- 同一 Session 默认最多包含 20 个 Thread，包括 Main Thread；账号和项目可以配置其他上限。

- 使用 `multiagent_20261001` 时，一个 Session 最多派生 3 层子 Agent，包括预定义 Agent、Self 和 Inline Agent。

- 更新主 Agent 不会修改已有 Session 正在使用的配置。

- 主 Agent 和子 Agent 分别产生模型与运行资源用量，详情参见 [模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#managed-agents)。

### 更新并检查配置

需要新增、移除预定义成员或切换成员版本时，先调用 [查询智能体详情](https://ark.volcengine.com/region:cn-beijing/docs/get-agent-api) 查询主 Agent。更新请求必须携带返回的 `version`，以免覆盖其他更新。以下示例整体提交 `predefined_agents` 和匹配的系统提示词。

```Bash
export COORDINATOR_AGENT_VERSION="<LATEST_VERSION>"

COORDINATOR_PREDEFINED_AGENTS_JSON=$(
  jq -n \
    --arg reviewer_id "$REVIEWER_AGENT_ID" \
    --argjson reviewer_version "$REVIEWER_AGENT_VERSION" \
    --arg tester_id "$TESTER_AGENT_ID" \
    --argjson tester_version "$TESTER_AGENT_VERSION" \
    '[
      {type: "agent", id: $reviewer_id, version: $reviewer_version},
      {type: "agent", id: $tester_id, version: $tester_version},
      {type: "self"}
    ]'
)
export COORDINATOR_PREDEFINED_AGENTS_JSON
```

创建脚本已导出 `COORDINATOR_SYSTEM`。更新前，确认该变量保存的是主 Agent 当前使用的完整系统提示词。

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${COORDINATOR_AGENT_ID:?Set COORDINATOR_AGENT_ID}"
: "\\${COORDINATOR_AGENT_VERSION:?Set COORDINATOR_AGENT_VERSION}"
: "\\${COORDINATOR_SYSTEM:?Set COORDINATOR_SYSTEM}"
: "\\${COORDINATOR_PREDEFINED_AGENTS_JSON:?Set COORDINATOR_PREDEFINED_AGENTS_JSON}"

update_payload=$(
  jq -n \
    --argjson version "$COORDINATOR_AGENT_VERSION" \
    --arg system "$COORDINATOR_SYSTEM" \
    --argjson predefined_agents "$COORDINATOR_PREDEFINED_AGENTS_JSON" \
    '{
      version: $version,
      system: $system,
      multiagent: {
        type: "multiagent_20261001",
        subagents: {
          type: "enabled",
          inline_agents: {type: "enabled"},
          predefined_agents: $predefined_agents
        }
      }
    }'
)

main_agent=$(
  curl -sS --fail-with-body \
    "$ARK_BASE_URL/agents/$COORDINATOR_AGENT_ID" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$update_payload"
)

export COORDINATOR_AGENT_VERSION
COORDINATOR_AGENT_VERSION=$(jq -er '.version' <<<"$main_agent")

printf 'Main Agent version: %s\n' "$COORDINATOR_AGENT_VERSION"
```

脚本将新版本号写入 `COORDINATOR_AGENT_VERSION`。接口返回 `version: conflict` 时，重新查询最新版本，合并配置后再提交。

**更新语义**

| 请求写法                                                    | 更新结果                             |
| ----------------------------------------------------------- | ------------------------------------ |
| 省略顶层 `multiagent`                                       | 保留完整的 Multi Agent 配置          |
| 传入 `multiagent: null`                                     | 删除 Multi Agent 配置，改为单 Agent  |
| 省略 `multiagent.subagents.predefined_agents`               | 保留当前预定义成员列表               |
| 传入 `multiagent.subagents.predefined_agents: []`           | 清空预定义成员列表                   |
| 将 `subagents.type` 或 `inline_agents.type` 设为 `disabled` | 分别禁止创建子 Agent 或 Inline Agent |

**从 ** **`coordinator`** ** 迁移**

`coordinator` 使用 `agents` 配置成员，且 `agents[].type` 仅支持 `agent`；`multiagent_20261001` 使用 `subagents`。迁移时需要提交完整的 `subagents` 配置，原有 `agents` 不会自动转换。

切换配置时遵循以下规则：

- 单 Agent 或使用 `coordinator` 的 Agent 可以切换为 `multiagent_20261001`。请求中需要提交完整的 `subagents` 配置。

- 使用 `multiagent_20261001` 后不能切换回 `coordinator`。如需改为单 Agent，传入 `multiagent: null` 清空配置。

- 更新 Agent 只生成新版本，不会改变已有 Session。需要让已有 Session 使用新配置时，参见 [升级 Session 配置](https://www.volcengine.com/docs/82379/2553730#upgrade-session-config)。

创建或更新完成后，调用 [查询智能体详情](https://ark.volcengine.com/region:cn-beijing/docs/get-agent-api) 检查以下内容：

- `version` 是本次保存产生的新版本。

- `multiagent.type` 为 `multiagent_20261001`。

- `multiagent.subagents.type` 为 `enabled`。

- `multiagent.subagents.predefined_agents` 包含预期的预定义 Agent 和 Self。

- `multiagent.subagents.inline_agents.type` 与是否允许动态角色一致。

- 固定成员的 `id` 和 `version` 与计划一致。

- 系统提示词中的角色名称与成员职责一致。

- 按最小权限原则，只为主 Agent 和成员 Agent 配置任务必需的工具、MCP 和技能。

Inline Agent 不创建独立 Agent 资源，因此不会出现在 Agent 列表中。任务运行时，系统会为该临时角色创建独立 Thread。

## 运行 Session

完成配置后，创建一个 Session，并把任务发送给主 Agent。无论主 Agent 选择预定义 Agent、Self 还是 Inline Agent，都使用相同的 Session 和 Thread 接口观察执行过程、处理工具结果或中断任务。

开始前，创建或复用 Environment，并记录 Environment ID。详情参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

配置运行所需环境变量：

```Bash
export ARK_API_KEY="<ARK_API_KEY>"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
export COORDINATOR_AGENT_ID="<MAIN_AGENT_ID>"
export ENVIRONMENT_ID="<ENVIRONMENT_ID>"
```

示例脚本沿用 `COORDINATOR_AGENT_ID` 变量名表示承担协调职责的主 Agent。

### 创建 Session

一个 Session 承载一次多智能体任务。主 Agent 和每个子 Agent 分别使用独立的 Thread：

```Text
Session
└── Main Thread
    ├── Thread A：预定义 Agent
    ├── Thread B：Self
    └── Thread C：Inline Agent
```

每个 Thread 都有稳定的 `session_thread_id`，并独立保存消息和推理上下文。`parent_thread_id` 记录创建关系：Main Thread 返回 `null`，子 Agent Thread 返回创建它的父 Thread ID。

同一 Session 中的 Thread 共享 Environment、Sandbox、文件系统和已绑定的 Vault 凭据，但不会自动共享对话历史。一个 Thread 写入文件后，其他 Thread 可以读取该文件；需要同时传递结论时，子 Agent 还应回传文件路径和摘要。

> **说明**

> 预定义 Agent、Self 和 Inline Agent 只影响子 Agent 的配置来源。任务运行时，三类子 Agent 都在当前 Session 中使用独立 Thread，并通过同一组 Session 和 Thread API 管理。Inline Agent 是当前 Session 内的临时角色，不会创建 Agent 资源或新的 Session。

主流程使用两个终端。终端 A 接收 Session 事件流，终端 B 创建 Session、发送任务和查询结果。需要实时查看某个 Thread 的完整过程时，再打开终端 C。

在终端 B 创建 Session：

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${COORDINATOR_AGENT_ID:?Set COORDINATOR_AGENT_ID}"
: "\\${ENVIRONMENT_ID:?Set ENVIRONMENT_ID}"

payload=$(
  jq -n \
    --arg agent_id "$COORDINATOR_AGENT_ID" \
    --arg environment_id "$ENVIRONMENT_ID" \
    '{
      agent: $agent_id,
      environment_id: $environment_id,
      title: "Multi Agent task"
    }'
)

session=$(
  curl -sS --fail-with-body "$ARK_BASE_URL/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$payload"
)

export SESSION_ID
SESSION_ID=$(jq -er '.id' <<<"$session")
printf 'Session ID: %s\n' "$SESSION_ID"
```

脚本将 Session ID 写入 `SESSION_ID`。确认该变量不为空后，再订阅事件流。此时只会创建 Main Thread。主 Agent 首次委派任务时，系统才会创建对应的子 Agent Thread。Session 会记录创建时使用的主 Agent 配置和运行限制，之后更新 Agent 不会影响这个 Session。

### 提交并观察任务

**订阅 Session 事件**

在终端 A 配置同一个 Session ID：

```Bash
export ARK_API_KEY="<ARK_API_KEY>"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
export SESSION_ID="<SESSION_ID>"
```

建立 Session 事件流：

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${SESSION_ID:?Set SESSION_ID}"

curl -sS -N --fail-with-body --max-time 600 \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events/stream" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Accept: text/event-stream"
```

终端 A 输出 `: ready` 后保持连接，再发送任务。通过 Session 事件流可以看到：

- Session 的整体状态。

- Thread 的创建、运行、空闲、重新调度和终止。

- Thread 之间用于委派、汇报和补充要求的协作消息。

- 子 Agent 发起的自定义工具调用和需要客户端处理的工具授权事件。

- 自托管 Environment 中需要 Worker 执行的内置工具调用。

需要查看某个子 Agent 的思考、回复、工具结果、Span 或预览帧时，查询对应的 Thread 事件。

**提交任务**

用户消息统一发送给主 Agent。主 Agent 根据任务需要选择预定义 Agent、Self 或 Inline Agent：

```Bash
TASK_TEXT=$(cat <<'EOF'
评审以下 Python 登录接口实现。安排合适的子 Agent 分析代码质量、安全风险和测试覆盖，最后汇总结论。

def login(username, password):
    key = f"login_failures:{username}"
    failures = int(redis.get(key) or 0)
    if failures >= 5:
        return {"ok": False, "reason": "locked"}
    if not verify_password(username, password):
        redis.incr(key)
        redis.expire(key, 1800)
        return {"ok": False, "reason": "denied"}
    redis.delete(key)
    return {"ok": True}
EOF
)
export TASK_TEXT
```

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${SESSION_ID:?Set SESSION_ID}"
: "\\${TASK_TEXT:?Set TASK_TEXT}"

payload=$(
  jq -n --arg text "$TASK_TEXT" \
    '{events: [{type: "user.message", content: [{type: "text", text: $text}]}]}'
)

curl -sS --fail-with-body \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$payload"
```

使用 `multiagent_20261001` 时，任务投递成功只表示目标 Thread 已接收任务，不表示子 Agent 已完成。主 Agent 可以继续处理其他工作，子 Agent 的结果会在执行结束后异步返回。

主 Agent 首次向某个成员派发任务时，Session 事件流会出现 `session.thread_created`。需要补充要求时，可以继续使用原 Thread，不必重新创建上下文。

**查看 Thread**

在终端 B 列出当前 Session 的全部 Thread：

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${SESSION_ID:?Set SESSION_ID}"

threads=$(
  curl -sS --fail-with-body \
    "$ARK_BASE_URL/sessions/$SESSION_ID/threads?limit=100" \
    -H "Authorization: Bearer $ARK_API_KEY"
)

printf 'Agent\tThread ID\tParent Thread ID\tStatus\n'
jq -r '.data[] | [.agent_name, .id, (.parent_thread_id // "-"), .status] | @tsv' <<<"$threads"

export SESSION_THREAD_ID
if ! SESSION_THREAD_ID=$(
  jq -er 'first(.data[] | select(.parent_thread_id != null and .status != "archived" and .status != "terminated") | .id)' \
    <<<"$threads"
); then
  printf 'No active child thread is available yet.\n' >&2
  return 1 2>/dev/null || exit 1
fi
printf 'Selected child thread ID: %s\n' "$SESSION_THREAD_ID"
```

脚本将第一个子 Agent 的 Thread ID 写入 `SESSION_THREAD_ID`。检查其他 Thread 时，更新该变量，并在查询历史前清空分页标识：

```Bash
export SESSION_THREAD_ID="<SESSION_THREAD_ID>"
unset THREAD_EVENTS_PAGE
```

查询该 Thread 的完整历史：

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${SESSION_ID:?Set SESSION_ID}"
: "\\${SESSION_THREAD_ID:?Set SESSION_THREAD_ID}"

request_args=(
  --get
  "$ARK_BASE_URL/sessions/$SESSION_ID/threads/$SESSION_THREAD_ID/events"
  --data-urlencode "limit=100"
  --data-urlencode "order=asc"
)

if [[ -n \\${THREAD_EVENTS_PAGE:-} ]]; then
  request_args+=(--data-urlencode "page=$THREAD_EVENTS_PAGE")
fi

if ! events=$(
  curl -sS --fail-with-body \
    "\\${request_args[@]}" \
    -H "Authorization: Bearer $ARK_API_KEY"
); then
  return 1 2>/dev/null || exit 1
fi

printf 'Events:\n'
jq -c '.data[]' <<<"$events"

export THREAD_EVENTS_PAGE
THREAD_EVENTS_PAGE=$(jq -r '.next_page // empty' <<<"$events")
printf 'Next page: %s\n' "$THREAD_EVENTS_PAGE"
```

如果 `Next page` 不为空，保持 `THREAD_EVENTS_PAGE` 并重复执行，直到下一页标识为空。切换 Thread 前再次清空该变量。

查询 Thread 详情或列表时，`stats` 返回运行时长，`usage` 返回该 Thread 累计的模型 token、缓存和服务端工具用量。

需要实时查看该 Thread 时，在终端 C 建立事件流：

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${SESSION_ID:?Set SESSION_ID}"
: "\\${SESSION_THREAD_ID:?Set SESSION_THREAD_ID}"

curl -sS -N --fail-with-body --max-time 600 \
  "$ARK_BASE_URL/sessions/$SESSION_ID/threads/$SESSION_THREAD_ID/stream" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Accept: text/event-stream"
```

Thread 事件流输出 `: ready` 后，再补查一次历史。按事件 `id` 合并实时与历史结果，并忽略重复事件。Session 和 Thread 事件流中的消息到达顺序可能不同。可以通过 `session_thread_id`、`from_session_thread_id` 和 `to_session_thread_id` 找到一次委派及其返回结果。

**判断本轮是否完成**

正常事件轨迹如下：

```Text
session.thread_created
agent.thread_message_sent
session.thread_status_idle
agent.message
session.status_idle
```

只有同时满足以下条件，本轮任务才成功：

- Main Thread 产生最终 `agent.message`。

- Session 以 `stop_reason.type=end_turn` 进入 `idle`。

- 没有 Thread 停留在 `running` 或 `rescheduling`。

- 本轮没有出现需要处理的终止或错误事件。

> **说明**

> HTTP 200 只表示服务端已受理事件。`session.status_idle` 也不一定表示任务成功，仍需检查 `stop_reason` 和各 Thread 的状态。

## 管理 Session

### 继续委派和处理等待操作

Session 以 `end_turn` 结束后，可以继续向同一 Session 发送新的 `user.message`。消息仍发送给主 Agent。在任务中说明要继续处理的角色、已有结果和新增要求，主 Agent 可以复用原 Thread，也可以创建新的 Thread。

使用 `multiagent_20261001` 时，可以复用已有子 Agent Thread。任务接受、结果回投和父 Thread 唤醒规则参见 [选择协作模式](https://www.volcengine.com/docs/82379/2553730#choose-collaboration-mode)。

同一个任务建议始终使用同一个 Session，以保留上下文。需要隔离新任务、变更 Environment，或让所有 Thread 统一使用一套新配置时，再创建新 Session。

**Thread 状态**

| 状态           | 含义                                                                                                                                                                      |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `running`      | Thread 正在处理当前工作                                                                                                                                                   |
| `idle`         | 当前工作已暂停或结束。`multiagent_20261001` 模式下可以继续向该线程派发任务；`coordinator` 模式下，一次性子线程完成后也会显示为 `idle`，但不能继续派发任务，仅用于查询结果 |
| `rescheduling` | Thread 正在从临时错误中自动恢复                                                                                                                                           |
| `archived`     | 会话归档后子线程进入该状态，不能再接收任务，但仍可查询                                                                                                                    |
| `terminated`   | 线程已终止，不能再接收任何输入；历史协作模式的会话按事件还原线程时会出现                                                                                                  |
| `unknown`      | 暂时无法判断 Thread 状态，需要继续查询后续事件                                                                                                                            |

中断只结束当前执行。中断完成后，Thread 可以继续接收任务。

**处理等待操作**

Thread 等待工具确认或外部工具结果时，Session 会以 `requires_action` 进入 `idle`：

1. 保持 Session 和目标 Thread 的事件流连接。如果连接已关闭，先重新建连并等待 `: ready`。

2. 清空分页标识，并补查 Session 历史：

   ```Bash
   unset SESSION_EVENTS_PAGE
   ```

   **cURL**

```Bash
   : "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
   : "\\${ARK_API_KEY:?Set ARK_API_KEY}"
   : "\\${SESSION_ID:?Set SESSION_ID}"

   request_args=(
     --get
     "$ARK_BASE_URL/sessions/$SESSION_ID/events"
     --data-urlencode "limit=100"
     --data-urlencode "order=asc"
   )

   if [[ -n \\${SESSION_EVENTS_PAGE:-} ]]; then
     request_args+=(--data-urlencode "page=$SESSION_EVENTS_PAGE")
   fi

   if ! events=$(
     curl -sS --fail-with-body \
       "\\${request_args[@]}" \
       -H "Authorization: Bearer $ARK_API_KEY"
   ); then
     return 1 2>/dev/null || exit 1
   fi

   printf 'Events:\n'
   jq -c '.data[]' <<<"$events"

   export SESSION_EVENTS_PAGE
   SESSION_EVENTS_PAGE=$(jq -r '.next_page // empty' <<<"$events")
   printf 'Next page: %s\n' "$SESSION_EVENTS_PAGE"
```

3. 从 `session.thread_status_idle` 中记录 `session_thread_id` 和全部 `stop_reason.event_ids`，再到对应 Thread 历史中找到这些事件。

4. 对 `agent.tool_use` 或 `agent.mcp_tool_use`，设置要确认的 Thread ID 和工具调用 ID：

   ```Bash
   export SESSION_THREAD_ID="<SESSION_THREAD_ID>"
   export TOOL_USE_ID="<TOOL_USE_ID>"
   ```

   **cURL**

```Bash
   : "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
   : "\\${ARK_API_KEY:?Set ARK_API_KEY}"
   : "\\${SESSION_ID:?Set SESSION_ID}"
   : "\\${SESSION_THREAD_ID:?Set SESSION_THREAD_ID}"
   : "\\${TOOL_USE_ID:?Set TOOL_USE_ID}"

   payload=$(
     jq -n \
       --arg thread_id "$SESSION_THREAD_ID" \
       --arg tool_use_id "$TOOL_USE_ID" \
       '{
         events: [{
           type: "user.tool_confirmation",
           session_thread_id: $thread_id,
           tool_use_id: $tool_use_id,
           result: "allow"
         }]
       }'
   )

   curl -sS --fail-with-body \
     "$ARK_BASE_URL/sessions/$SESSION_ID/events" \
     -H "Authorization: Bearer $ARK_API_KEY" \
     -H "Content-Type: application/json" \
     -d "$payload"
```

5. 对 `agent.custom_tool_use`，在你的应用中执行对应工具，再发送 `user.custom_tool_result`。请求必须携带 `custom_tool_use_id`。详情参见 [Tools](https://ark.volcengine.com/region:cn-beijing/docs/tools)。

6. 处理全部 `event_ids` 后继续观察。任务可能再次进入 `requires_action`；只有 Session 最终以 `end_turn` 结束，本轮任务才完成。

工具确认和工具结果必须携带原始调用 ID。发送新的 `user.message` 不能解除 `requires_action`。

### 中断 Thread 和升级 Session

**中断 Thread**

只中断一个 Thread 时，设置 `SESSION_THREAD_ID`；中断 Session 中的全部活跃 Thread 时，省略该变量：

```Bash
# 中断指定 Thread
export SESSION_THREAD_ID="<SESSION_THREAD_ID>"

# 中断全部活跃 Thread
# unset SESSION_THREAD_ID
```

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${SESSION_ID:?Set SESSION_ID}"

if [[ -n \\${SESSION_THREAD_ID:-} ]]; then
  payload=$(
    jq -n --arg thread_id "$SESSION_THREAD_ID" \
      '{events: [{type: "user.interrupt", session_thread_id: $thread_id}]}'
  )
else
  payload=$(jq -n '{events: [{type: "user.interrupt"}]}')
fi

curl -sS --fail-with-body \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$payload"
```

中断不会回滚已经写入共享文件系统的内容，也不会删除 Thread。中断指定 Thread 后，等待该 Thread 进入 `idle`。中断全部 Thread 后，等待 Session 进入 `idle`。

**升级 Session 配置**

更新主 Agent 后，已有 Session 不会自动使用新配置。只有同时满足以下条件时，才升级 Session：

- Session 当前为 `idle`，且上一轮以 `end_turn` 或 `retries_exhausted` 结束。

- 所有 Thread 都已结束当前工作。

- 没有等待处理的工具授权、工具结果，也没有子 Agent 等待其他 Thread 的回复。

- 当前没有其他升级请求。

> **说明**

> 升级方向需要符合以下规则：

- > 使用单 Agent 或 `coordinator` 的 Session 可以升级到 `multiagent_20261001`。

- > 已使用 `multiagent_20261001` 的 Session 可以继续升级到该类型的新版本。

- > 如需改回单 Agent，先将主 Agent 的 `multiagent` 设为 `null`，再把 Session 升级到这个新版本。

- > 使用 `multiagent_20261001` 后，不能切回 `coordinator`。

设置更新主 Agent 后得到的版本号，然后创建升级任务：

```Bash
export COORDINATOR_AGENT_VERSION="<TARGET_AGENT_VERSION>"
```

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${SESSION_ID:?Set SESSION_ID}"
: "\\${COORDINATOR_AGENT_ID:?Set COORDINATOR_AGENT_ID}"
: "\\${COORDINATOR_AGENT_VERSION:?Set COORDINATOR_AGENT_VERSION}"

payload=$(
  jq -n \
    --arg agent_id "$COORDINATOR_AGENT_ID" \
    --argjson version "$COORDINATOR_AGENT_VERSION" \
    '{agent: {type: "agent_with_upgrades", id: $agent_id, version: $version}}'
)

curl -sS --fail-with-body \
  "$ARK_BASE_URL/sessions/$SESSION_ID/upgrades" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$payload"
```

等待 Session 使用目标版本恢复为 `idle`：

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${SESSION_ID:?Set SESSION_ID}"
: "\\${COORDINATOR_AGENT_ID:?Set COORDINATOR_AGENT_ID}"
: "\\${COORDINATOR_AGENT_VERSION:?Set COORDINATOR_AGENT_VERSION}"
: "\\${SESSION_UPGRADE_MAX_ATTEMPTS:=60}"
: "\\${SESSION_UPGRADE_INTERVAL_SECONDS:=2}"

upgrade_result="timeout"

for ((attempt = 1; attempt <= SESSION_UPGRADE_MAX_ATTEMPTS; attempt++)); do
  session=$(
    curl -sS --fail-with-body \
      "$ARK_BASE_URL/sessions/$SESSION_ID" \
      -H "Authorization: Bearer $ARK_API_KEY"
  ) || {
    upgrade_result="request_failed"
    break
  }

  session_status=$(jq -er '.status' <<<"$session") || {
    upgrade_result="invalid_response"
    break
  }
  session_agent_id=$(jq -r '.agent.id // empty' <<<"$session")
  session_agent_version=$(jq -r '.agent.version // empty' <<<"$session")

  printf 'Attempt %s: status=%s, agent=%s, version=%s\n' \
    "$attempt" \
    "$session_status" \
    "$session_agent_id" \
    "$session_agent_version"

  if [[
    $session_status == "idle" &&
    $session_agent_id == "$COORDINATOR_AGENT_ID" &&
    $session_agent_version == "$COORDINATOR_AGENT_VERSION"
  ]]; then
    upgrade_result="completed"
    break
  fi

  case "$session_status" in
    terminated | failed)
      upgrade_result="$session_status"
      break
      ;;
  esac

  sleep "$SESSION_UPGRADE_INTERVAL_SECONDS"
done

if [[ $upgrade_result != "completed" ]]; then
  printf 'Session upgrade did not complete: %s\n' "$upgrade_result" >&2
  false
fi
```

脚本默认每 2 秒查询一次，最多 60 次。只有状态为 `idle`，且 `agent.id` 和 `agent.version` 与目标一致时才返回成功。

升级完成后，新建的 Thread 使用升级后的配置，已经存在的 Thread 保留创建时的配置。如果升级超时、进入失败状态或需要所有 Thread 统一切换配置，请创建新 Session。

## 限制与排障

| 信号                                               | 含义                                 | 处理动作                                                        |
| -------------------------------------------------- | ------------------------------------ | --------------------------------------------------------------- |
| SSE 连接中断                                       | 中断期间的事件不会自动推送到当前连接 | 先重建连接，再查询历史并按事件 ID 去重                          |
| `requires_action`                                  | 等待工具确认或外部工具结果           | 处理全部 `stop_reason.event_ids`                                |
| `session.thread_status_rescheduled`                | Thread 正在从临时错误中自动恢复      | 继续等待自动恢复，不要同时发起手动重试                          |
| `session.thread_status_terminated`                 | Thread 已终止                        | 查询 Thread 历史和错误事件，Session 空闲后重新派发任务          |
| Thread 长时间保持 `running`                        | 当前执行未结束                       | 携带 `session_thread_id` 发送 `user.interrupt`                  |
| `retries_exhausted`                                | 当前轮次重试次数已用尽               | 调整输入后重试；需要修改 Agent 配置时，更新后升级或新建 Session |
| `InternalServiceError.MultiagentPolicyUnavailable` | Multi Agent 策略暂时不可用           | 保持请求参数不变，稍后重试                                      |

使用自托管 Environment 时，不需要为每个子 Agent 单独配置工具执行能力。Worker 会监听 Session 事件流，接收主 Agent 和子 Agent 发起的内置工具调用，并按事件顺序执行。回传 `user.tool_result` 时必须携带 `tool_use_id`。详情参见 [Tools](https://ark.volcengine.com/region:cn-beijing/docs/tools)。

**运行限制**

- 同一 Session 的 Thread 共享运行资源，但分别产生模型与运行资源用量。计费说明参见 [Managed Agents](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#managed-agents)。

- 如果进程故障发生在补充消息处理完成之前，恢复后先查询 Thread 历史和任务状态。只有确认消息尚未处理时，才重新发送。

## 清理资源

确认产物已转存后，使用精确 ID 删除本页创建的 Session。Session 仍在运行时，先中断全部 Thread 并等待 `idle`。默认保留主 Agent：

```Bash
export CONFIRM_DELETE="yes"
export DELETE_COORDINATOR="no"
```

仅当主 Agent 不再被其他 Session 使用时，才将 `DELETE_COORDINATOR` 改为 `yes`：

**cURL**

```Bash
: "\\${ARK_BASE_URL:?Set ARK_BASE_URL}"
: "\\${ARK_API_KEY:?Set ARK_API_KEY}"
: "\\${SESSION_ID:?Set SESSION_ID}"
: "\\${CONFIRM_DELETE:?Set CONFIRM_DELETE to yes}"
: "\\${DELETE_COORDINATOR:=no}"

if [[ $CONFIRM_DELETE != "yes" ]]; then
  printf 'Set CONFIRM_DELETE=yes to delete the recorded resources.\n' >&2
  return 1 2>/dev/null || exit 1
fi

curl -sS --fail-with-body \
  "$ARK_BASE_URL/sessions/$SESSION_ID" \
  -X DELETE \
  -H "Authorization: Bearer $ARK_API_KEY"

if [[ $DELETE_COORDINATOR == "yes" ]]; then
  : "\\${COORDINATOR_AGENT_ID:?Set COORDINATOR_AGENT_ID}"
  curl -sS --fail-with-body \
    "$ARK_BASE_URL/agents/$COORDINATOR_AGENT_ID" \
    -X DELETE \
    -H "Authorization: Bearer $ARK_API_KEY"
fi
```

命令不会删除成员 Agent 或 Environment。

> **注意**

> 删除 Session 或 Agent 后无法恢复。只使用本页记录的精确 ID，不要按名称模糊匹配或批量删除共享资源。

<a id="doc-2886119"></a>

---

## 使用平台托管配置发布到飞书

> 来源：[https://docs.volcengine.com/docs/82379/2886119?lang=zh](https://docs.volcengine.com/docs/82379/2886119?lang=zh)

平台托管将飞书接入分为两个部分：控制台负责创建渠道，方舟负责运行消息链路。飞书应用、渠道配置、身份策略和 Session 映射各有边界；任一环节未对齐，消息传递都可能中断。先确认发布条件，再完成一次最小发布；行为和链路验证通过后，再处理上线后的变更与退出。

## 发布前检查

创建渠道前，需要确认以下三项：

- **Agent 和 Environment 可用**：Agent 已完成配置和验证，Environment 与 Agent 属于同一项目。

- **飞书应用可用**：已有自建应用，或当前账号有创建应用的权限。获取 App ID 和 App Secret，并完成机器人能力、消息权限和事件订阅。

- **发布人具备权限**：当前账号可以创建渠道，并可以读取需要绑定的 Agent、Environment、记忆和凭证库。

平台托管的 SaaS 运行时通过 Webhook 接收飞书事件，因此飞书侧的事件订阅和回调地址必须可用。平台会尝试自动写入配置；应用缺少 `application:application:patch` 权限时，需要按渠道异常的提示手动配置，字段见 **完成最小发布**。

飞书应用注册和权限审核通常需要几分钟到几小时。单聊使用用户身份时，消息发送成员还需要完成 OAuth 授权；群聊固定使用机器人身份。

如果当前账号不是飞书管理员，请联系飞书管理员创建应用并授予凭据。

## 完成最小发布

首次发布不需要启用全部能力。先创建一个仅包含机器人文本回复的最小渠道，确认链路可用后再增加配置。

1. 打开控制台 [渠道](https://console.volcengine.com/ark/region:cn-beijing/managed-agents/channels) 页，单击 **新增渠道**。

2. 填写 **渠道名称**，**渠道类型** 选择 **飞书**，再选择 **接入方式**：

   - **飞书授权**：单击 **前往飞书授权创建**，在飞书开放平台的创建应用页面确认应用信息并完成创建与授权；或单击 **使用飞书扫码授权**，用飞书扫码完成授权。返回控制台后，**飞书授权** 区域显示 **应用创建成功**。

   - **手动输入**：填写已有应用的 **App ID** 和 **App Secret**，再单击 **验证 App Secret**。

3. 单击 **下一步**，在 **配置渠道策略** 中确认身份与回复展示。首次验证建议把单聊身份改为 `Bot`，避免成员先走一遍授权才能收到回复。

4. 在 **配置 MA 策略** 中选择 **智能体**、**智能体版本** 和 **默认环境**，按需选择 **默认记忆** 和 **默认凭证库**。

5. 单击 **保存配置**，记录返回的渠道 ID。

   ![图片](https://asset.ark-doc-resources.cn/images/managed-agent/channel-create-feishu-auth.png)

使用 **飞书授权** 创建应用时，控制台先显示 **等待飞书授权中**，并提示在飞书授权页选择企业并确认创建；创建完成后显示 **应用创建成功**。授权页由飞书开放平台承载，需要具备应用创建权限的成员操作。

创建成功只代表取得 App ID 和 App Secret。飞书开放平台会在 **版本管理与发布** 中生成并发布 `1.0.0` 版本，应用状态为已启用，模板内的事件订阅和权限同步开通；渠道能否连通仍取决于事件订阅方式和可用范围。

自动写入飞书配置需要应用具备 `application:application:patch` 权限。缺少该权限时，单击渠道状态的 **异常** 会展开异常原因和需要填写的配置：

| 控制台字段         | 填写位置                                                           |
| ------------------ | ------------------------------------------------------------------ |
| Webhook URL        | 飞书开放平台 **事件与回调** 的请求地址                             |
| Encrypt Key        | 飞书开放平台 **事件与回调** 的加密策略                             |
| Verification Token | 飞书开放平台 **事件与回调** 的验证令牌                             |
| 重定向 URL         | 飞书开放平台 **安全设置** 的重定向 URL，用于 Vault 环境 OAuth 回调 |

按提示完成配置后，渠道连通状态会自动更新为 **已连通**；状态未变化时再单击 **重新检测**。缺少该权限不影响这条手动配置路径，配置失败时保留当前渠道 ID，不要重复创建渠道。

![图片](https://asset.ark-doc-resources.cn/images/managed-agent/channel-create-feishu-manual.png)

> **保护应用凭据**

> 不要把 App Secret 写入系统提示词、对话消息、截图、工单或日志。读取渠道时，平台只返回 App ID 和 App Secret 的配置状态，不返回 App Secret。

## 配置消息与身份策略

最小发布完成后，再根据业务需要调整行为。下表覆盖 **配置渠道策略** 和 **配置 MA 策略** 中与运行行为相关的字段，均按渠道保存，消息受理时使用当时的配置快照。

| 配置                 | 可选值                | 默认值   | 说明                                                                                                                                                                                                                                                                     |
| -------------------- | --------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 群聊身份             | `Bot`                 | `Bot`    | 群聊固定使用机器人身份，控制台不提供其他选项。                                                                                                                                                                                                                           |
| 单聊身份             | `User` / `Bot`        | `User`   | 用户身份需要成员完成飞书 OAuth 授权。首次发消息或授权失效时，平台先回复授权提示并保留该消息，成员完成授权后自动继续执行；等待超时、拒绝授权或核验失败时明确回复失败，不降级为机器人身份。首次验证可改为 `Bot`。仅对方舟托管 Environment 生效，自托管环境不下发身份注入。 |
| 群聊回复方式         | 话题回复 / 主会话回复 | 话题回复 | 只改变回复位置，不改变当前轮次的 Session。                                                                                                                                                                                                                               |
| 流式回复             | 开 / 关               | 开       | 逐步展示答案；关闭后在本轮完成时一次性展示完整答案。                                                                                                                                                                                                                     |
| 展示工具调用         | 开 / 关               | 关       | 在处理过程中展示工具名称、执行状态和耗时，不展示敏感参数和原始结果。                                                                                                                                                                                                     |
| 自动注入近期聊天内容 | 开 / 关               | 关       | 将近期聊天内容作为智能体上下文，只在新 Session 首条消息注入一次。                                                                                                                                                                                                        |
| 智能体版本           | 具体版本 / 保持最新   | 保持最新 | 仅对新建会话生效；已有会话和正在执行的任务不自动切换版本。                                                                                                                                                                                                               |
| 默认记忆             | 不挂载 / 指定记忆     | 不挂载   | 可选，按 Agent 的权限和隔离规则挂载。                                                                                                                                                                                                                                    |
| 默认凭证库           | 不挂载 / 指定凭证库   | 不挂载   | 可选，群聊 Session 不挂载成员的个人凭证。                                                                                                                                                                                                                                |

![图片](https://asset.ark-doc-resources.cn/images/managed-agent/channel-create-feishu-policy.png)![图片](https://asset.ark-doc-resources.cn/images/managed-agent/channel-create-feishu-ma.png)

群聊只响应 `@机器人` 的消息，控制台不提供触发方式配置。附件下载、工具审批和产物投递同样不在飞书渠道策略中提供开关：附件由运行时按消息内附件处理，工具审批遵循 Agent 的工具权限策略，产物按 Agent 返回的 Files 引用投递。

Agent、Environment、身份和默认资源变更只影响新建 Session。已有 Session 继续使用创建时冻结的版本和配置。回复位置和展示策略按消息受理时的配置快照执行。

单聊从用户身份切回机器人身份后，已有用户身份 Session 仍使用原授权凭据，显式新建 Session 后才使用新策略。

## 验证消息链路

渠道分别记录凭据状态和连接状态，但两者都不是最终证据。验证分为三个层次：

1. **凭据状态**：证明 App ID 和 App Secret 可用。手动输入接入时，可通过 **验证 App Secret** 确认。

2. **连接状态**：渠道列表的 **连通状态** 显示 **已连通** 或 **异常**。单击 **异常** 会展开异常原因和需要同步到飞书的 Webhook URL、Encrypt Key、Verification Token 和重定向 URL，按提示配置后单击 **重新检测**。

3. **真实消息**：证明应用发布、可见范围、回调配置和消息收发都成立。

应用未发布或消息权限未生效时，新建渠道的连通状态会停留在 **异常**，这属于预期表现。完成飞书侧发布后再执行 **连接检测**。

真实消息验证清单：

1. **单聊**：分别使用机器人身份和用户身份发送文本。用户身份首次发送会先收到授权提示，完成授权后确认原消息得到回复。

2. **群聊**：发送普通消息确认不触发 Agent（渠道的最近活跃时间不变）；使用 `@机器人` 发送消息，确认回复落在配置的位置。

3. **群话题 Session**：在群聊和群话题中分别发送消息，确认两者使用不同 Session。

4. **重复事件**：重复投递同一飞书事件，确认 Agent 不重复执行。

5. 配置更新：更新身份或资源配置，确认已有 Session 保持原配置，新建 Session 使用新配置；发送 `/new` 后确认创建新 Session。

6. **凭据与应用变更**：更换 App Secret 后确认新请求使用新凭据，换绑飞书应用后确认新消息使用新绑定；已受理任务按原配置完成处理。

渠道按飞书应用、租户和会话位置映射 Session：

| 飞书会话 | Session 范围                   |
| -------- | ------------------------------ |
| 单聊     | 飞书应用、租户和消息发送成员。 |
| 群聊     | 飞书应用、租户和群聊。         |
| 群话题   | 飞书应用、租户、群聊和话题。   |

凭据有效或渠道已启用不能作为接入完成的依据。真实消息验证通过后，才视为完成验收。

渠道详情页的 **会话管理** 是核对受理结果的入口：单聊的会话来源形如「<成员\>与<渠道名称\> 单聊」，群聊显示「<群名称\> 群聊 主会话」，群话题显示「<群名称\> 群聊 话题」。来源用户展示成员姓名和飞书 Open ID，群会话会列出群内发过言的成员。消息已受理但列表为空时，先确认渠道是否收到事件，而不是重复发送原消息。

## 运行机制

平台托管运行时是方舟在 SaaS 侧运行的消息接入服务，负责接收飞书事件、映射 Session 和投递回复；它不执行 Agent，也不保存推理过程。Agent、Session、Event、Files 和 Vault 仍由 Managed Agents 管理。

### 一条消息如何被受理

1. 飞书通过 Webhook 将事件推送至渠道入口。

2. 运行时校验签名、时间戳、事件令牌、App ID 和租户信息。

3. 过滤机器人消息和没有 `@机器人` 的群消息。

4. 将消息、去重键和配置快照写入 Inbox，写入成功后立即向飞书返回受理成功。

5. 按 RouteKey 串行处理，不同 RouteKey 可并发处理。

6. 查找或创建 Session，提交 Event，等待本轮结束。

7. 将回复写入 Outbox，并按原消息位置投递。

8. 持久化投递结果；未知结果只在可证明的幂等窗口内重试。

第 4 步要求持久化成功后才返回 ACK。飞书重投同一事件时，运行时返回原受理结果，不重复执行 Agent。回调请求不等待 Agent 执行完成，以避免飞书超时后反复重试。

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/ma-hosted-feishu-message-flow-v1.svg)

### 消息如何映射为 Session

| 场景       | RouteKey 组成                        | Session 语义                                                    |
| ---------- | ------------------------------------ | --------------------------------------------------------------- |
| 单聊       | 绑定 + 租户 + 单聊 + chat            | 同一单聊复用；方舟托管环境下，用户身份的 Vault 按成员单独绑定。 |
| 普通群顶层 | 绑定 + 租户 + 群 + chat              | 群共享 Session，不按发言人拆分。                                |
| 普通群话题 | 绑定 + 租户 + 群话题 + chat + thread | 从话题内发消息时创建或复用话题 Session。                        |
| 话题群     | 绑定 + 租户 + 话题 + chat + thread   | 每个话题独立 Session。                                          |

回复位置不改变当前轮次的 Session。用户在群顶层发送消息时，该消息先进入群 Session；机器人配置为话题回复时，仅改变答案投递位置，本轮仍属于群 Session。仅当用户进入该话题继续发送消息时，才创建或复用话题 Session。

发送 `/new`、Session 终止或管理员重置映射时，运行时推进 generation。`/new` 会立即新建 Session 且本身不触发 Agent 执行，Session 终止后的下一条消息才创建新 Session。旧 Session 保留历史，不迁移到新配置。

### 配置何时生效

配置在消息受理时冻结为快照：

- Agent、Environment、身份和默认资源变更只影响新建 Session。

- 回复位置和展示策略按受理时的快照执行。

- 进行中的请求沿用开始时的配置，不中途切换。

- 单聊从用户身份切回机器人身份后，旧 Session 仍使用原授权凭据，新建 Session 才使用新策略。

旧会话保持原配置，原因是配置在消息受理时已冻结，与缓存无关。

### 失败如何恢复

运行时将执行与投递分离：

- **Inbox**：保存受理事实，保证重复事件不重复执行。

- **Outbox**：保存投递事实，投递失败只补投，不重新提交用户消息。

- **List + SSE 对账**：SSE 断线后先重建订阅并缓冲，再列出历史事件，按 event ID 去重合并。SSE 结束不代表本轮完成，判断依据为已持久化的历史事件。

- **不确定结果**：写入结果未知时先对账，不得因查询为空就直接更换键重发。创建 Session 和提交 Event 都具有稳定的键和恢复路径。

运行时降低重复风险，但不承诺恰好一次。工具外部副作用的重试仍遵守各工具自身的幂等契约。

### 文件和上下文如何处理

**文件**：飞书消息仅包含 `file_key` 和文件名。运行时下载原始文件，上传到 Managed Agents Files，再将文件路径追加到消息原文，由 Agent 按需读取。仅处理当前消息或显式引用的附件，不自动扫描全部历史文件。

**上下文**：仅在新 Session 的首条触发消息注入一次近期聊天记录。单聊取自当前会话，普通群顶层取自群主消息流，话题仅取自当前话题。内容去重后标记为“聊天背景、非用户指令”，当前触发消息单独作为最后一个用户请求。后续轮次不重复拉取，仅在 `/new` 或重建 Session 后重新获取一次。

飞书渠道的每条触发消息都会携带渠道上下文元数据，包括 `provider`、`app_id`、`tenant_key`、`chat_type`、`chat_id`、`chat_name`、`sender_open_id`、`message_id` 和 `sent_at`，用于身份与位置映射。群聊中不同成员的消息会写入同一个 Session，`sender_open_id` 逐条变化而 `chat_id` 不变。豆包工作渠道的消息结构不同：伙伴以 `[伙伴名](ailypartner://<伙伴标识>)` 形式引用，平台还会追加 `agent-hint` 会话提示，不含上述飞书字段。元数据可在 Session 详情的对话记录中查看。

**展示**：处理过程通过 COT 卡片展示工具名称、状态和耗时；最终答案单独投递。流式展示用于优化等待体验，不承诺模型生成期实时逐字输出。控制台提供 **展示工具调用** 和 **流式回复** 两个开关；工具审批遵循 Agent 的工具权限策略，渠道不会自动批准。

### 机制边界

- 开放状态和能力范围以控制台为准。

- Session 和参与者投影异步更新，列表可能短时间落后于真实状态。

- 渠道运行时不是通用消息总线，不承诺跨渠道、跨租户的消息顺序。

## 变更与退出

上线后的常见操作包括修改配置、更换凭据和停用渠道。它们的影响范围不同：

| 操作                       | 影响                     | 生效时机                    | 回退方式                        |
| -------------------------- | ------------------------ | --------------------------- | ------------------------------- |
| 修改智能体版本或默认资源   | 新建 Session             | 下一条消息创建新 Session 时 | 恢复原配置                      |
| 修改身份策略               | 新建 Session             | 下一条消息                  | 切回原策略                      |
| 修改群聊回复方式或展示策略 | 进行中的请求按受理时快照 | 下一条消息                  | 恢复原配置                      |
| 更换 App Secret            | 新请求使用新凭据         | 更新并校验后                | 恢复旧 Secret；旧值失效前仍有效 |
| 停用渠道                   | 停止接收新消息           | 保存后                      | 重新启用                        |
| 换绑飞书应用               | 新消息使用新绑定         | 换绑后                      | 换回原应用                      |

需要提前确认不可回退的部分：已创建的 Session 不会迁移到新 Agent 或新 Environment；换绑后旧应用上的未完成消息不会自动迁移到新应用；删除渠道不会删除 MA 历史 Session，但会丢失渠道侧的映射和投递记录。

需要暂停服务时，优先停用渠道，不要删除渠道。停用会保留配置和映射，删除会导致后续排查失去依据。

## 常见问题

### 应用注册成功但消息未进入渠道

**表现**：应用注册显示为成功，渠道列表的 **连通状态** 显示 **异常**，单击后展开异常原因；或在飞书中发送消息后，渠道没有受理记录。

**原因**：注册成功仅表示已取得应用凭据并提交应用配置，不表示可见范围已生效、事件订阅方式、加密密钥、验证令牌和回调地址已可用于平台托管。凭据验证只检查 App ID 和 App Secret，不能证明上述配置正确。

**解决方案**：

1. 保留当前渠道 ID，不应重复创建渠道。

2. 单击 **异常** 查看异常原因，确认需要同步到飞书的 Webhook URL、Encrypt Key、Verification Token 和重定向 URL。

3. 在飞书 **加密策略** 中填写 Encrypt Key 和 Verification Token，再到 **事件与回调** 按面板给出的请求地址配置订阅方式，并在 **安全设置** 中补充重定向 URL。

4. 在飞书 **版本管理与发布** 中发布新版本。事件订阅和加密策略的改动要发布后才生效，未发布时事件仍按旧配置推送，会被平台拒绝。

5. 配置保存后，连通状态自动更新为 **已连通**；未变化时单击 **重新检测**。

6. 核对应用可用范围包含目标成员或群，以及渠道绑定的 Agent、Environment 和项目权限。

7. 使用 `@机器人` 的测试消息验证触发规则。

   ![图片](https://asset.ark-doc-resources.cn/images/managed-agent/channel-abnormal-reason.png)

### 群聊中的普通消息未触发 Agent

**表现**：在群聊中发送普通消息时未收到回复，单聊表现正常。

**原因**：群聊只响应 `@机器人` 的消息，普通群消息不会触发 Agent。机器人未加入群聊或回复位置配置不匹配时，同样表现为无回复。

**解决方案**：

1. 确认机器人已加入目标群聊。

2. 使用 `@机器人` 发送文本消息。

3. 核对 **群聊回复方式** 配置为话题回复或主会话回复。

### 单聊用户身份发送消息失败

**表现**：单聊配置为用户身份后，首次发消息收到授权提示；完成授权后仍收不到回复，或直接提示授权失败。

**原因**：用户身份需要终端用户 OAuth。首次发消息时平台先回复授权提示并保留该消息，成员完成授权后自动继续执行。授权被拒绝、等待超时、凭据被删除、scope 不足或项目未启用用户身份能力时，平台明确回复失败，且不会降级为机器人身份。绑定自托管 Environment 时，平台不注入会话身份，该策略不生效，执行身份由环境自行准备。

**解决方案**：

1. 确认渠道绑定的 Environment 类型。自托管环境跳过用户身份注入和 OAuth，排查方向改为环境自身的登录态和凭证。

2. 核对渠道的单聊身份策略是否为用户身份。

3. 核对平台返回的能力状态中用户身份已启用。

4. 核对当前消息发送成员已完成 OAuth 授权，且授权凭据仍存在。

5. 按授权提示重新完成授权，不应将请求改回机器人身份以规避该问题。

### Session 处于等待操作状态

**表现**：Session 状态为等待操作，飞书侧没有最终答案。

**原因**：Agent 需要工具确认，或自定义工具等待渠道回传结果。渠道按工具审批配置处理确认，不会自动批准。

**解决方案**：

1. 查询 `stop_reason.event_ids`。

2. 确认 Agent 是否使用 `always_ask` 或自定义工具。

3. 确认渠道工具审批配置、交互入口和回调链路均已生效。

4. 不应将渠道返回的失败诊断误判为工具已执行。

### 渠道 Session 列表长时间不更新

**表现**：控制台 Session 列表落后于实际执行，参与者信息不完整。

**原因**：Session 和参与者通过异步投影写入控制台，短时间延迟属于预期行为。投影丢失时，修复仅补充历史事实，不重新执行 Agent。

**解决方案**：

1. 核对投影同步时间和延迟状态。

2. 通过 Session ID 打开详情页确认实际状态。

3. 投影持续延迟时，收集请求 ID 和时间范围，不应重新发送原消息。

### 已有 Session 无法继续

**表现**：向原 Session 发送消息后未收到新回复，或提示 Session 已终止。

**原因**：Session 已进入 `terminated` 状态，不再接受新 Event。

**解决方案**：

1. 停止向原 Session 重复发送消息。

2. 使用渠道绑定的 Agent、Environment 和上下文资源创建新 Session。

3. 更新外部会话与 Session 的映射。

4. 重新发送当前消息，不应自动重放状态不确定的历史请求。

### 绑定 Environment 失败

**表现**：创建或更新渠道时，Environment 不出现在下拉列表，或绑定后会话无法启动。

**原因**：控制台列出方舟托管和自托管 Environment，但只展示与 Agent 属于同一账号和同一项目的环境。自托管 Environment 还需要对应 Worker 在线，否则会话创建后无法运行。

**解决方案**：

1. 核对 Environment、Agent、记忆和凭证库属于同一账号与项目。

2. 选择自托管 Environment 时，确认对应 Worker 在线并具备所需资源。

3. 不需要自建 Worker 时，改用方舟托管 Environment。

<a id="doc-2886118"></a>

---

## 选择渠道接入与发布方式

> 来源：[https://docs.volcengine.com/docs/82379/2886118?lang=zh](https://docs.volcengine.com/docs/82379/2886118?lang=zh)

将 Agent 接入渠道，需要在渠道与 Managed Agents 之间部署接入服务。接入服务负责接收渠道消息、映射 Session、调用 Agent，并将回复投递回原会话。平台托管和 Channel SDK 均提供上述能力，差异在于接入服务由方舟运行还是由客户运行。切换接入方式后，渠道配置和存储不会自动迁移，因此需要在选择前明确运行责任和运维能力。

## 渠道支持范围

渠道是 Agent 对外提供服务的入口，例如飞书、豆包工作。一个 Agent 可以接入多个渠道，同一渠道也可以对应多个应用或伙伴。平台托管只是在控制台 [渠道](https://console.volcengine.com/ark/region:cn-beijing/managed-agents/channels) 页维护配置的一种接入方式，同一类渠道也可以改用 Channel SDK 接入。

| 目标渠道 | 可用接入方式                                                                                                                                                                                                                                              |
| -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 飞书     | 平台托管配置；Channel SDK 集成。具体参见 [使用平台托管配置发布到飞书](https://ark.volcengine.com/region:cn-beijing/docs/publish-agent-to-feishu) 和 [使用 Channel SDK 集成飞书](https://ark.volcengine.com/region:cn-beijing/docs/channel-sdk-quickstart) |
| 豆包工作 | 平台托管发布为豆包工作伙伴；豆包工作侧 API Key 导入。具体参见 [使用平台托管接入豆包工作伙伴](https://ark.volcengine.com/region:cn-beijing/docs/publish-agent-to-doubao-workmates)                                                                         |

## 选择接入方式

两种接入方式共用同一条消息链路。接入服务承担四项职责：接收渠道消息、将消息映射为 Session、调用 Agent，并将回复投递回原会话；差异在于这四项职责由方舟运行还是由客户运行。

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/channel-integration-paths-v2.svg)

| 维度       | 平台托管                                       | Channel SDK 自托管                                                                                                   |
| ---------- | ---------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| 平台职责   | 接收消息、创建 Session、投递回复、重试、扩缩容 | 无需提供平台控制面                                                                                                   |
| 客户职责   | 配置和资源绑定                                 | 存储、监控和升级：存储保存 Session 映射、去重记录和投递状态；监控覆盖队列、失败和延迟；升级需跟随 SDK 版本和存储迁移 |
| 事件入口   | Webhook                                        | WebSocket，无需公网回调地址                                                                                          |
| 可配置范围 | 控制台提供的身份、群聊、上下文、展示和资源绑定 | 控制台提供的身份、群聊、上下文、展示和资源绑定配置，以及公开扩展点（Provider、Hooks、Observer、存储加密）            |

### 消息与 Session 如何对应

渠道会话与 Agent 执行的 Session 并非一一对应。两种接入方式使用相同的映射规则：

- **单聊**：每个成员对应一个 Session。

- **普通群**：群内共享一个 Session，不按发言人拆分。

- **群话题**：每个话题对应一个 Session。

- 发送 `/new` 时立即新建 Session，`/new` 本身不触发 Agent 执行；Session 终止后，下一条消息创建新 Session。

回复位置不改变当前 Session。机器人在群内使用话题回复时，当前轮次仍属于群 Session；仅在用户进入话题并继续发送消息时，创建话题 Session。

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/channel-session-mapping-v1.svg)

选择依据是团队能承担多少运维责任，以及现有条件是否满足：

满足以下条件时，选择平台托管。飞书参见 [使用平台托管配置发布到飞书](https://ark.volcengine.com/region:cn-beijing/docs/publish-agent-to-feishu)，豆包工作参见 [使用平台托管接入豆包工作伙伴](https://ark.volcengine.com/region:cn-beijing/docs/publish-agent-to-doubao-workmates)：

- 不需要部署和维护常驻接入服务。

- 控制台提供的身份、群聊、上下文、展示和资源绑定能够满足需求。

- 接受由方舟负责运行、重试和扩缩容。

满足以下条件时，选择 Channel SDK，参见 [使用 Channel SDK 集成飞书](https://ark.volcengine.com/region:cn-beijing/docs/channel-sdk-quickstart)：

- 需要将接入服务部署在自有基础设施、内网或网关后。

- 需要公开扩展点（Provider、Hooks、Observer、存储加密）或自定义 MA 客户端装配。

- 能够承担存储、监控、升级和故障恢复。

两种接入方式之间的切换成本较高。平台托管的渠道配置、凭据状态和 Session 映射不会自动迁移到 SDK；SDK 的 Connection 和存储也不会回写控制台。选择前应确认团队能够长期承担对应的运维责任。

<a id="doc-2886121"></a>

---

## 使用 Channel SDK 集成飞书

> 来源：[https://docs.volcengine.com/docs/82379/2886121?lang=zh](https://docs.volcengine.com/docs/82379/2886121?lang=zh)

本文介绍如何在本地环境完成飞书首条消息验证。Channel SDK 已封装事件接收、Session 映射和回复投递能力。验证流程仅包括安装 `channel-runner`、创建配置、初始化存储和启动服务。webhook、用户身份、多实例和生产运维不在本文范围内。

## 前提条件

- Go 1.25 或更高版本。

- 一个 Managed Agents API Key、一个 Agent ID 和一个云端 Environment ID。

- 一个飞书自建应用，已开启机器人能力、消息权限和 `im.message.receive_v1` 事件订阅，订阅方式选择 **使用长连接接收事件**，修改后需发布应用版本。应用需支持 App ID 和 App Secret 认证；仅启用无密钥认证（Client Assertion）的应用不适用当前版本。从 Managed Agents 控制台的 **前往飞书授权创建** 生成的应用已预置机器人能力、消息权限和长连接订阅，只需发布版本。

- 一个可写的本地目录，用于保存配置文件和存储文件。

群聊默认只响应 `@机器人` 的消息。修改飞书应用的权限或事件订阅后，需要发布新的应用版本。

## 第 1 步 · 安装 Channel Runner

使用固定模块版本安装：

```sh
go install github.com/volcengine/ark-runtime-go/channel/cmd/channel-runner@v0.1.0
```

`v0.1.0` 是 Go 模块版本，仓库标签写作 `channel/v0.1.0`。安装后，二进制文件位于 `GOBIN` 或 `$(go env GOPATH)/bin`。如果该目录不在 `PATH` 中，使用二进制文件的绝对路径调用。

也可以从源码构建：

```sh
git clone https://github.com/volcengine/ark-runtime-go.git
cd ark-runtime-go/channel
go build -o ./bin/channel-runner ./cmd/channel-runner
```

## 第 2 步 · 创建最小配置

创建目录，将以下内容保存为 `config.json`：

```json
{
  "database_path": "state/channel.db",
  "connections": [
    {
      "id": "primary",
      "feishu": {
        "app_id": "cli_replace_me",
        "app_secret_ref": "env:FEISHU_APP_SECRET"
      },
      "ma": {
        "base_url": "https://ark.cn-beijing.volces.com/api/v3",
        "api_key_ref": "env:ARK_API_KEY"
      },
      "agent_id": "replace_with_agent_id",
      "agent_version": "v1",
      "environment_id": "replace_with_environment_id"
    }
  ]
}
```

- `database_path` 指向 embedded 存储文件；相对路径以配置文件所在目录为基准。

- `feishu.app_secret_ref` 和 `ma.api_key_ref` 只接受 Secret 引用，不得填写明文。

- `agent_version` 是字符串，写成 `"1"` 或 `"v1"`；该版本在 Session 创建后固定，不跟随 `latest`。

- 配置不接受未知字段；出现未知字段时，`validate` 会直接失败。

默认使用 WebSocket 接收事件、机器人身份、非流式回复和单进程 embedded 存储。

> **保护凭据**

> API Key、App Secret 或用户令牌不得写入配置、日志、镜像或工单。配置中仅保留 `env:` 或 `file:` 引用。

## 第 3 步 · 初始化存储

依次执行以下命令：

```sh
channel-runner validate --config ./config.json
channel-runner install --config ./config.json
channel-runner doctor --config ./config.json --online
```

`validate` 仅检查配置结构，不解析 Secret，也不访问数据库。`install` 仅用于首次部署，负责初始化存储，不会覆盖已有数据。`doctor --online` 在离线检查之外，还会读取 Managed Agents Agent 和飞书凭据。

`run` 不会隐式创建或升级存储。未执行 `install` 时，启动会失败；此时应执行 `install` 完成初始化，不得删除已有存储后重试。

## 第 4 步 · 启动并验证首条消息

```sh
channel-runner run --config ./config.json
```

服务常驻运行，按 `Ctrl+C` 停止。启动后，确认日志显示飞书连接成功、Managed Agents API 调用正常、存储目录可读写，且日志中不包含明文凭据。

使用测试飞书应用完成以下验证：

1. 在单聊中发送文本消息，确认收到回复。

2. 在群聊中发送普通消息，确认不会触发 Agent。

3. 在群聊中发送包含 `@机器人` 的消息，确认收到回复。

4. 在同一会话中继续发送消息，确认复用 Session。

5. 发送 `/new`，确认该轮立即切换到新建的 Session，后续消息沿用新 Session。

停止服务后，可查看任务、映射和投递状态：

```sh
channel-runner status --config ./config.json
```

`status` 是判断消息是否被受理、回复是否送达的主要依据。受理期间 runner 会在原消息上依次维护 `OneSecond`、`Get`、`DONE` 处理表情，表情只表示进度；飞书界面显示的“正在输入”同样不能作为验证依据。

<a id="doc-2886120"></a>

---

## 使用平台托管接入豆包工作伙伴

> 来源：[https://docs.volcengine.com/docs/82379/2886120?lang=zh](https://docs.volcengine.com/docs/82379/2886120?lang=zh)

将 Agent 发布为豆包工作伙伴，需要建立一条发布关系，明确发布者、目标企业、可用范围和伙伴入口。平台托管保存该关系并驱动运行；发布者需要在控制台完成授权、伙伴定义、入口选择和资源绑定。发布后的变更与异常处理见后文。

## 发布权限与受众

发布前需要确认三项条件：当前账号具备发布权限，授权页可选目标企业，且已明确本次发布的受众。

- **发布人**：需要目标 Agent 和资源的使用权限，并在豆包当前企业内具有发布伙伴的权限。登录成功不等于具备发布权限。

- **目标企业**：在飞书授权页选择企业，控制台不提供企业选择器。需要切换企业时，重新发起授权并在授权页选择目标企业。

- **受众**：由可用范围决定，可以是企业全员、仅自己，或指定成员和部门。可用范围限定在本次授权对应的企业内。

如果当前账号没有发布权限，先联系企业管理员。反复登录或切换账号不会绕过权限校验。

授权和发布通常是分钟级操作。使用伙伴后按 Managed Agents 用量计费，费用不随伙伴数量线性增长。

## 完成豆包账户授权

1. 打开控制台 [渠道](https://console.volcengine.com/ark/region:cn-beijing/managed-agents/channels) 页，单击 **新增渠道**，**渠道类型** 选择 **豆包工作**。

2. 在 **授权发布到你的企业** 区域，单击 **前往豆包工作授权**，在飞书授权页选择企业并完成授权；也可以单击 **使用飞书扫码授权**，用飞书扫码完成授权。

3. 返回控制台，确认授权结果。授权完成前，**配置渠道策略** 保持不可编辑。

   ![图片](https://asset.ark-doc-resources.cn/images/managed-agent/channel-create-doubao-auth.png)

本次授权仅用于当前发布操作，不会建立企业级绑定，也不会自动授权后续更新、下线或扣费。授权取消或失败时，保留已有配置，不继续提交。

授权过期不影响已发布伙伴运行，也不会改变渠道的连通状态。重新授权时，同账号的成员配置会保留并复验；更换账号时需要重新选择成员。

## 定义伙伴身份

| 配置       | 规则                                                                                                                                      |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| 伙伴名称   | 对应控制台的 **渠道名称**，必填，最多 48 字。                                                                                             |
| 伙伴管理员 | 默认发布者。基于当前身份搜索同企业成员，支持添加和移除，最多 100 名，至少保留一名。管理员可以管理伙伴配置并接收入群通知，与可用范围独立。 |
| 可用范围   | 仅自己、指定成员和部门或企业全员。仅自己为默认值；指定成员和部门至少选择一名成员或一个部门，生效范围取并集。                              |

可用范围保存稳定用户 ID，姓名仅用于展示。搜索失败时不自动扩大范围，也不回退为企业全员。搜索成员前需要先完成所属企业授权；提示无搜索权限时，按控制台引导重新授权。编辑已有伙伴时，当前企业必须与原伙伴所属企业一致；不支持跨企业修改。

管理员和可用范围是两个独立配置。设置管理员不会自动将其纳入可用范围；扩大可用范围也不会自动授予管理权限。

## 选择入口并绑定资源

| 发布入口       | 默认 | 说明                              |
| -------------- | ---- | --------------------------------- |
| 发布到豆包工作 | 开启 | 支持在豆包工作主会话中 @ 该伙伴。 |
| 同时发布到飞书 | 关闭 | 可选开启。开启后展示飞书配置。    |

飞书配置使用默认飞书应用，暂不支持智能体员工。以下配置只对飞书入口生效：

| 配置                       | 默认 | 规则                                                                                                       |
| -------------------------- | ---- | ---------------------------------------------------------------------------------------------------------- |
| 允许单聊                   | 开启 | 仅可用范围内的成员可以发起单聊。                                                                           |
| 允许群成员发起会话         | 关闭 | 开启后，可用范围外的群成员也可以在群内对话；不开放单聊、异步任务或自动化，不额外授权私有数据、记忆或凭证。 |
| 支持向指定人或群聊中发消息 | 关闭 | 不扩大数据或收件人权限。                                                                                   |
| 新建话题时自动回复         | 关闭 | 群内新建话题时自动回复，仍需通过会话与资源权限校验。                                                       |
| 群聊智能回复               | 关闭 | 由伙伴判断群聊消息是否需要回复，仍需通过会话与资源权限校验。                                               |
| 入群时通知管理员           | 开启 | 非管理员将伙伴加入群组时，通知伙伴管理员。                                                                 |
| 展示思考过程               | 关闭 | 仅展示可公开、已脱敏的过程摘要和执行进度，不暴露模型内部推理。                                             |
| 流式回复                   | 开启 | 关闭后先完整生成，再整条发送。                                                                             |

资源绑定配置：

| 配置                  | 规则                                                                     |
| --------------------- | ------------------------------------------------------------------------ |
| 智能体                | 单选具有使用权限且可发布的智能体。                                       |
| 智能体版本            | 具体版本或默认最新。默认最新版本；新建会话时解析实际版本，并记录到会话。 |
| 默认环境              | 单选、必填，发布时校验存在、可用且具有使用权限。                         |
| 默认记忆 / 默认凭证库 | 各可选一个，可以不挂载；沿用现有权限和隔离规则。                         |

更新配置只影响新建 Session。已有 Session 和进行中的任务不会在运行中切换版本或默认资源。

## 发布并核对结果

1. **核对发布摘要**：确认企业、渠道名称、伙伴管理员、可用范围、发布入口、智能体版本和默认资源；仅在开启飞书入口时展示飞书配置。

2. **提交配置**：单击 **保存配置**。提交过程中按钮禁用，避免重复提交。

3. **确认结果**：发布成功后进入渠道详情，可以查看入口状态或打开豆包工作伙伴；在豆包工作中向伙伴发一条消息，确认 **会话管理** 中出现该会话且来源用户正确。

发布结果未知时，先查询发布结果，不应直接重试创建，避免重复创建伙伴。同一个 Agent 在同一个豆包企业内不会重复创建；需要调整时编辑已有渠道。

存在部分成功的情况：豆包伙伴创建成功但飞书入口启用失败时，保留伙伴 ID，分别展示入口结果，仅重试飞书配置，不重复创建伙伴。

## 发布后的变更与异常

发布后的连通状态使用 **已连通** 和 **异常**。已连通表示所选入口均可用；异常需要进入渠道详情，定位失败入口和原因。豆包工作渠道不提供 **连接检测**，状态由发布结果和入口结果决定。

| 场景                                                 | 处理                                                                                       |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| 未登录、无企业或无发布权限                           | 引导登录或提示当前账号不可发布；不默认切换企业，不绕过权限校验。                           |
| 授权取消、过期或账号变化                             | 保留配置和当前步骤，提示授权已过期并提供重新授权；成功后继续编辑，不自动提交。             |
| 通讯录加载失败或无匹配                               | 分别提示加载中、无匹配和失败重试；权限不足时提示原因，不回退为企业全员。                   |
| 管理员为空、未选入口、指定成员和部门均为空、资源失效 | 对应字段就地报错并阻止提交；资源权限在服务端复验。                                         |
| 发布中或超时                                         | 发布中防止重复点击；超时提示正在确认发布结果，通过发布请求标识查询，不直接视为失败并重建。 |
| 明确发布失败                                         | 保留配置，展示失败原因和重试入口；授权过期时先重新授权。                                   |
| 豆包伙伴成功、飞书入口失败                           | 保留伙伴 ID，分别展示入口结果，仅重试飞书配置，不重复创建伙伴。                            |

### 绑定 Environment 失败

**表现**：创建或更新渠道时，Environment 不出现在下拉列表，或绑定后会话无法启动。

**原因**：控制台只展示与 Agent 属于同一账号和同一项目的环境。自托管 Environment 还需要对应 Worker 在线，否则会话创建后无法运行。

**解决方案**：

1. 核对 Environment、Agent、记忆和凭证库属于同一账号与项目。

2. 选择自托管 Environment 时，确认对应 Worker 在线并具备所需资源。

3. 不需要自建 Worker 时，改用方舟托管 Environment。

编辑伙伴时更新原伙伴 ID，不改变所属企业。豆包用户记录豆包用户 ID，飞书记录 open_id，均标记来源，不混用身份空间。

需要停止服务时，优先关闭新增发布入口或停用渠道，不应直接删除已发布对象。删除会导致历史 Session 失去关联，且无法从豆包侧恢复。

<a id="doc-2553731"></a>

---

## 定义 Outcome

> 来源：[https://docs.volcengine.com/docs/82379/2553731?lang=zh](https://docs.volcengine.com/docs/82379/2553731?lang=zh)

Outcome（任务验收）是方舟 Managed Agents 提供的进阶能力，也是「Agent 自我进化」能力的重要组成部分。在对话中定义任务目标和验收标准后，系统会自动拉起独立的评分器（Grader）对 Agent 的产出进行评估，让 Agent 检查要求可完成度，并根据反馈继续迭代优化，直到满足验收标准、达到迭代上限或任务失败。

Outcome 将 Session 从「对话」提升为「工作」：你只需要定义「完成」是什么样子，Agent 会自动朝着目标努力，自我评估、不断迭代，直到达成结果。

> **说明**

> 此为邀测能力，如需使用，提交 [测试申请工单](https://console.volcengine.com/auth/login?redirectURI=%2Fworkorder%2Fcreate%3Fstep%3D2%26SubProductID%3DP00001166)。

## 准备工作

开始前你需要：

- 具备 `ArkAgentDevAccess` 或更高权限的预设策略。按项目隔离权限时，需要具备 `ArkGlobalInitAccess` 和项目级 `ArkAgentDevAccess`，详情请参见 [使用 IAM 管理权限](https://ark.volcengine.com/region:cn-beijing/docs/use-iam-to-manage-permissions)。

- 已创建的 API Key，配置为环境变量 `ARK_API_KEY`，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)。仅有 `ArkAgentDevAccess` 权限的子账号无法创建 API Key，也无法查看 API Key 明文；使用这类账号时，请联系账号管理员获取可用的 API Key。

- 已创建的 Agent：详情请参见 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent)。

- 已创建的 Environment：详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

本章节示例的 Base URL 与鉴权方式详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

在使用 Outcome 之前，你需要：

1. 已经创建好 Agent 和 Environment，并能正常启动 Session。

2. 明确任务的验收标准。

Outcome 通过 Session 事件定义，无需创建专用 Agent。可以直接使用已有 Agent 的 `agent_id` 创建 Session。

## 使用 Outcome

### 基本流程

按照以下顺序创建任务并观察评估结果：

1. **创建 Session**：通过 [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api) 创建绑定 Agent 和 Environment 的 Session。

2. **订阅事件流**：通过 [流式获取会话事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api) 订阅 Session 事件流，并等待服务端返回 `: ready`。

3. **发送 Outcome 事件**：通过 [发送会话事件](https://ark.volcengine.com/region:cn-beijing/docs/send-event-api) 发送 `user.define_outcome` 事件，定义任务和验收标准。

4. **接收评估结果**：通过 SSE 持续接收 `span.outcome_evaluation_start`、`span.outcome_evaluation_ongoing` 和 `span.outcome_evaluation_end` 事件。

Agent 收到 `user.define_outcome` 事件后会立即开始工作，无需额外发送 `user.message`。

### 定义 Outcome

向 Session 的事件入口提交 `user.define_outcome` 事件：

**cURL**

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.define_outcome",
        "description": "为 Costco 构建一个 DCF 财务模型，并输出到 /mnt/session/outputs/costco_dcf.xlsx",
        "rubric": {
          "type": "text",
          "content": "# DCF 模型验收标准\n\n## 收入预测\n- 使用了过去 5 个财年的历史收入数据\n- 至少预测了未来 5 年的收入\n- 增长率假设明确说明且合理\n\n## 输出质量\n- 所有数据写入 /mnt/session/outputs/costco_dcf.xlsx\n- 工作表命名清晰\n- 关键假设在单独的「假设」工作表中"
        },
        "max_iterations": 5
      }
    ]
  }'
```

`max_iterations` 用于限制评估轮数，取值范围为 1～20，默认值为 3。`user.define_outcome` 的完整字段结构，请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

发送成功后，Session 状态会从 `idle` 切换到 `running`，Agent 开始执行任务。

### 观察执行状态

> **说明**

> 先建 SSE，再发 user.define_outcome：SSE 只推送连接建立后产生的事件。请先通过 [流式获取会话事件](https://ark.volcengine.com/region:cn-beijing/docs/stream-events-api) 建立连接并等待 `: ready`，再通过 [发送会话事件](https://ark.volcengine.com/region:cn-beijing/docs/send-event-api) 提交 `user.define_outcome` 事件，避免遗漏首轮评估事件。

#### Outcome 事件流转

下图展示一次 Outcome 中，任务执行、结果评估和自动修订之间的关系。客户端主要根据 `span.outcome_evaluation_end.result` 判断是继续等待下一轮评估，还是等待 Session 结束。

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/outcome-execution-evaluation-revision.svg)

1. 客户端发送 `user.define_outcome` 后，Session 返回 `session.status_running`，Agent 开始执行任务。

2. Agent 生成本轮产出后，Session 返回 `span.outcome_evaluation_start`。评估期间可能多次返回 `span.outcome_evaluation_ongoing`，该事件只表示评估仍在进行。

3. Session 通过 `span.outcome_evaluation_end` 返回本轮评估结果。

4. 如果 `result=needs_revision`，Agent 根据评估反馈修订产出，然后进入下一轮评估；`iteration` 随评估轮次递增。

5. 如果返回其他结果，继续监听至 `session.status_idle`。`max_iterations_reached` 返回后，Agent 还会执行一次收尾。

如何建立和恢复 SSE 连接，请参见 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)。各事件的字段、取值和关联 ID，请参见 [会话事件结构参考](https://ark.volcengine.com/region:cn-beijing/docs/sessions-events-reference-v2)。

#### 评估结果类型

`span.outcome_evaluation_end` 事件中的 `result` 字段表示本轮评估的结论：

| **result**               | 含义                             | 后续行为                                                                                         |
| ------------------------ | -------------------------------- | ------------------------------------------------------------------------------------------------ |
| `satisfied`              | 产出物满足所有验收标准           | 继续监听至 `session.status_idle`，然后下载并验证交付物                                           |
| `needs_revision`         | 产出物未达标，需要修改           | 无需发送新事件；继续监听 Agent 修订和下一轮评估                                                  |
| `max_iterations_reached` | 已达到最大迭代次数               | 等待 Agent 完成收尾并进入 `idle`；如产物仍未达标，调整目标、验收标准或迭代次数后启动新的 Outcome |
| `failed`                 | 任务无法有效评估或存在根本性问题 | 查看 `explanation`，修正任务目标、验收标准或相关依赖后启动新的 Outcome                           |
| `interrupted`            | 任务被中断                       | 等待 Session 进入 `idle` 后，再决定是否启动新的 Outcome                                          |

#### 评估结束事件示例

```json
{
  "type": "span.outcome_evaluation_end",
  "id": "sevt-yyyyMMddHHmmss-a1b2****e5",
  "outcome_evaluation_start_id": "eval-20260702070405-xxxxx",
  "outcome_id": "outc-20260702070355-xxxxx",
  "result": "satisfied",
  "explanation": "所有 12 条标准均已满足：收入预测使用了 5 年历史数据，WACC 假设已说明，包含敏感性分析表...",
  "iteration": 0,
  "usage": {
    "cache_read_input_tokens": 22240,
    "input_tokens": 24640,
    "output_tokens": 350
  },
  "processed_at": "2026-07-02T07:04:10Z"
}
```

### 中断任务

如果需要在 Outcome 运行过程中停止，可以发送 `user.interrupt` 事件：

**cURL**

```Bash
curl https://ark.cn-beijing.volces.com/api/v3/sessions/sesn-20260702070355-xxxxx/events \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.interrupt"
      }
    ]
  }'
```

中断后，当前 Outcome 会停止，`span.outcome_evaluation_end.result` 将标记为 `interrupted`。你可以在中断后启动一个新的 Outcome。

### Session 升级与 Outcome

Outcome 评估进行中（Session 处于 `running`）时不能直接发起 Session 升级。需要等待当前 Outcome 结束或中断，Session 进入 `idle` 或 `requires_action` 后再升级。

升级会改变 Agent 版本或 Environment 配置，可能影响正在进行的 Outcome 评估一致性，建议在同一个 Outcome 周期内不要升级。如果升级期间前一轮 Outcome 尚未结束，升级完成后应重新发起 Outcome，不要沿用上一轮结果。

### 多个 Outcome 串联

一次只支持一个 Outcome 运行，但你可以按顺序串联多个 Outcome。在前一个 Outcome 的终止事件（`span.outcome_evaluation_end`）之后，发送新的 `user.define_outcome` 事件即可启动下一个任务。

这对于多阶段工作流非常有用，例如：

1. **阶段一**：需求分析

2. **阶段二**：方案设计

3. **阶段三**：编码实现

4. **阶段四**：测试验证

## 编写验收标准

验收标准（Rubric）是 Outcome 的核心，它定义了任务完成的评判标准。清晰、可验证的验收标准可以帮助 Agent 判断产出是否达标。

### 编写原则

**1. 明确、可量化，而非模糊描述**

✅ 好：`报告包含至少 3 个数据图表，且每个图表都有明确的标题和数据来源`

❌ 不好：`报告看起来不错`

**2. 描述「是什么」，而非「怎么做」**

验收标准用来判断「交付物是否达标」，而不是指导 Agent「怎么完成任务」。让 Agent 自己选择执行方式，你只需要定义终点。

✅ 好：`代码通过所有单元测试，覆盖率不低于 80%`

❌ 不好：`你应该先写测试再写代码，使用 pytest 框架...`

**3. 结构化、分条列项**

使用 Markdown 标题和列表组织，让评分器能够逐条评估。

**4. 从示例反推**

如果你手头有已知合格的产出物示例，可以先分析「是什么让它合格」，然后将这些特质转化为验收标准条目。

### 验收标准模板

以下是一个 DCF 财务模型的 Rubric 示例，供参考：

```markdown
# DCF 模型验收标准

## 收入预测

- 使用了过去 5 个财年的历史收入数据
- 至少预测了未来 5 年的收入
- 增长率假设明确说明且合理

## 成本结构

- 销货成本（COGS）和运营费用分别建模
- 利润率与历史趋势一致，或有合理解释

## 折现率

- WACC 计算包含权益成本和债务成本的假设说明
- Beta、无风险利率、股权风险溢价有来源或说明

## 终值

- 使用了永续增长法或退出倍数法（明确说明使用哪种）
- 终值增长率不超过长期 GDP 增长率

## 输出质量

- 所有数据在一个 .xlsx 文件中，工作表命名清晰
- 关键假设在单独的「假设」工作表中
- 包含 WACC 和终值增长率的敏感性分析
```

## 获取并验证交付物

Agent 将输出文件写入沙箱内的 `/mnt/session/outputs/` 目录。Session 进入 `idle` 后，产物可能暂时无法通过 Files API 查询。下面的示例从已完成的 `$SESSION_ID` 出发，完成以下操作：

1. 分页查询 `purpose=agent` 的文件。

2. 按文件名选择 `costco_dcf.xlsx`；尚未查询到目标文件时，每 2 秒重试一次，最多重试 10 次。

3. 从文件对象中提取 `download_url` 并下载。

4. 校验服务端返回的文件名与目标名称一致，并确认下载文件非空；任一条件不满足时返回非零状态。

需要将交付物长期保存在自己的 TOS Bucket 时，在创建 Environment 时配置 `config.tos`。未配置时，平台将产物存入方舟公共 TOS，请在平台 TTL 到期前下载所需文件。

**cURL**

```Bash
set -euo pipefail

: "\\${ARK_API_KEY:?Set ARK_API_KEY before running this script}"
: "\\${SESSION_ID:?Set SESSION_ID to the completed Session ID}"

OUTPUT_FILENAME="\\${OUTPUT_FILENAME:-costco_dcf.xlsx}"
OUTPUT_PATH="\\${OUTPUT_PATH:-./$OUTPUT_FILENAME}"
MAX_ATTEMPTS="\\${MAX_ATTEMPTS:-10}"
POLL_INTERVAL_SECONDS="\\${POLL_INTERVAL_SECONDS:-2}"

command -v jq >/dev/null 2>&1 || {
  echo "jq is required to parse the Files API response." >&2
  exit 1
}

file=""
for ((attempt = 1; attempt <= MAX_ATTEMPTS; attempt++)); do
  after=""

  while :; do
    url="https://ark.cn-beijing.volces.com/api/v3/files?scope_id=$SESSION_ID&purpose=agent&limit=100&order=desc"
    if [[ -n "$after" ]]; then
      url="$url&after=$after"
    fi

    response=$(curl -fsS "$url" \
      -H "Authorization: Bearer $ARK_API_KEY")

    file=$(jq -cer --arg filename "$OUTPUT_FILENAME" '
      [.data[]?
        | select(.filename == $filename)
        | select(.status == "active")
        | select((.download_url // "") != "")]
      | first // empty
    ' <<<"$response" || true)

    if [[ -n "$file" ]]; then
      break 2
    fi

    if [[ $(jq -r '.has_more // false' <<<"$response") != "true" ]]; then
      break
    fi
    after=$(jq -er '.last_id' <<<"$response")
  done

  if ((attempt < MAX_ATTEMPTS)); then
    sleep "$POLL_INTERVAL_SECONDS"
  fi
done

if [[ -z "$file" ]]; then
  echo "File not ready after $MAX_ATTEMPTS attempts: $OUTPUT_FILENAME" >&2
  exit 1
fi

filename=$(jq -r '.filename' <<<"$file")
download_url=$(jq -er '.download_url' <<<"$file")
if [[ "$filename" != "$OUTPUT_FILENAME" ]]; then
  echo "Unexpected filename: $filename" >&2
  exit 1
fi

curl -fsSL "$download_url" -o "$OUTPUT_PATH"
if [[ ! -s "$OUTPUT_PATH" ]]; then
  echo "Downloaded file is empty: $OUTPUT_PATH" >&2
  exit 1
fi

printf 'Downloaded %s (%s bytes)\n' "$OUTPUT_PATH" "$(wc -c <"$OUTPUT_PATH")"
```

如果脚本重试后仍未找到目标文件，先确认 Session 已进入 `idle`，并检查 Agent 是否将文件写入 `/mnt/session/outputs/costco_dcf.xlsx`。仅重新执行查询脚本即可，不需要重新提交 Outcome。

查询和下载产物的方法，详情请参见 [上传与挂载文件](https://ark.volcengine.com/region:cn-beijing/docs/upload-and-mount-files)。配置产物存储的方法，详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment#configure-output-storage)。

## 最佳实践

**从简单开始**：初次使用 Outcome 时，建议从简单、明确的任务开始，逐步调优验收标准。

**迭代优化验收标准**：根据实际运行结果调整验收标准。如果 Agent 总是在同一环节出错，增加对应的检查项。

**设置合理的迭代次数**：初次使用时可以保持默认值 3。如果多次出现 `max_iterations_reached`，先检查任务目标和验收标准是否明确，再在 1～20 的范围内调整 `max_iterations`。

## 计费说明

Outcome 的费用包含以下部分：

- **Agent 执行费用**：Agent 每轮迭代产生的模型 Token 费用，按 Agent 配置的模型价格计费。

- **评分器费用**：每轮评估产生的模型 Token 费用，评分器使用独立模型，按对应价格计费。

- **沙箱费用**：Session 运行期间的沙箱资源费用。

具体计费规则请参见 [Managed Agents 计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#managed-agents)。

<a id="doc-2860549"></a>

---

## Goal 目标

> 来源：[https://docs.volcengine.com/docs/82379/2860549?lang=zh](https://docs.volcengine.com/docs/82379/2860549?lang=zh)

Goal 让 Agent 围绕一个明确目标持续工作，每轮结束后自动开启下一轮，直到完成、受阻、暂停或预算用尽——不再需要反复说"继续"。

## 什么时候用 Goal

普通 Prompt 说「做这件事」，一轮结束后 Agent 就停下；Goal 说「一直做到这个结果成立」，Agent 会在每轮结束后检查证据、决定下一步，直到目标达成或明确无法推进。

| 普通 Prompt              | Goal                                                                 |
| ------------------------ | -------------------------------------------------------------------- |
| 问 → 做 → 结果 → 等待    | 做 → 检查 → 继续或完成                                               |
| 适合单次修改、解释、评审 | 适合性能调优、编排迁移、Bug 排查、多步重构、基准驱动迭代、研究型任务 |
| 每轮要重新指明下一步     | 目标持久化，Agent 自行判断下一步，直到完成或受阻                     |

适合用 Goal 的任务通常有三个特征：目标明确、有可检验的完成标准、路径需要多轮探索。典型如"把 P95 延迟降到 120ms 以下，且正确性测试全绿"。

反过来，这些场景用普通 Prompt 更好：

- **单次修改**：修复一行代码、添加一个参数——不需要多轮迭代。

- **简单问答**：解释一段逻辑、回答一个提问——一轮就够。

- **完成标准模糊**：没有明确的度量方式或测试套件，Agent 无法自检是否真正完成。

一条简单判断：**如果你不需要反复说"继续"，就不需要 Goal**。

## 准备工作

开始前你需要：

- 具备 `ArkAgentDevAccess` 或更高权限的预设策略。按项目隔离权限时，需要具备 `ArkGlobalInitAccess` 和项目级 `ArkAgentDevAccess`，详情请参见 [使用 IAM 管理权限](https://ark.volcengine.com/region:cn-beijing/docs/use-iam-to-manage-permissions)。

- 已创建的 API Key，配置为环境变量 `ARK_API_KEY`，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)。仅有 `ArkAgentDevAccess` 权限的子账号无法创建 API Key，也无法查看 API Key 明文；使用这类账号时，请联系账号管理员获取可用的 API Key。

- 已创建的 Agent：详情请参见 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent)。

- 已创建的 Environment：详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

本章节示例的 Base URL 与鉴权方式详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

## 理解 Goal

### 三个要素

Goal 是一个任务目标对象，包含：

| 要素                  | 说明                                                        |
| --------------------- | ----------------------------------------------------------- |
| 目标内容（objective） | 要完成的任务描述，1~4000 字符                               |
| 状态（status）        | `active`、`paused`、`blocked`、`budget_limited`、`complete` |
| 预算（token_budget）  | 正整数，本次执行可消耗的 Token 上限。不设则无上限           |

### 三个核心机制

设定 Goal 后，有三件事发生了变化：

1. **目标持久可见**：目标属于当前线程，一轮结束后仍然在。Agent 每一轮都记得要达成什么，不会在上下文压缩后丢失。

2. **自动续跑**：目标为 `active` 时，每轮结束自动开启下一轮，无需用户再发消息。

3. **证据驱动完成**：Agent 标记 `complete` 前，必须逐条对照目标要求，核对当前证据（文件、测试、日志、产物）。不能因为"预算快用完""测试恰好通过"就认定完成。

### 状态与流转

| 状态             | 含义               | 谁能设置                          | 会续跑吗 |
| ---------------- | ------------------ | --------------------------------- | -------- |
| `active`         | 进行中             | 用户；模型创建的目标也是 `active` | 会       |
| `paused`         | 已暂停             | 用户；系统（用户中断时）          | 不会     |
| `blocked`        | 遇到无法解决的障碍 | 模型；系统（连续 3 轮续跑无产出） | 不会     |
| `complete`       | 已完成             | 模型；用户                        | 不会     |
| `budget_limited` | 预算用尽           | 系统                              | 不会     |

## 怎么写一个好的 Goal

一个强 Goal 不是"更大的提示词"，而是一份紧凑的完成合约，告诉 Agent：**怎么才算完成、用什么证据检验、什么不能碰、受阻时怎么反馈**。

以下六个维度帮你写出可验证的 Goal：

| 维度         | 含义                                     | 示例                                                               |
| ------------ | ---------------------------------------- | ------------------------------------------------------------------ |
| **最终状态** | 完成后什么应该是真的                     | "P95 延迟降到 120 ms 以下"                                         |
| **验证方式** | 用什么来检验完成（测试、基准、命令输出） | "由 checkout 基准验证"                                             |
| **约束条件** | 什么不能退化                             | "正确性测试必须全部通过"                                           |
| **操作边界** | 允许哪些文件、工具和数据                 | "仅使用 checkout 服务、基准固定输入和相关测试"                     |
| **迭代策略** | 每轮之后怎么决定下一步                   | "每轮记录：改了什么、基准结果、下一个最佳试验"                     |
| **受阻止损** | 什么情况下应停止并汇报                   | "基准跑不起来或没有可行路径时，停止并列出已试路径、证据、阻塞原因" |

**弱 Goal vs 强 Goal 对比**：

> 弱：`完成登录兼容改造`

> 强：`完成登录兼容改造并确保全部集成测试通过，不改动公开 API。使用 login 模块及其测试文件。每轮记录修改内容和测试结果。如果依赖的服务不可用，停止并报告受阻原因。`

强 Goal 给了 Agent 三样东西：明确的结果、可验证的方法、以及知道什么时候该停的判断力。

如果拿不准怎么写，可以先发一条普通消息描述任务，让 Agent 按上面的框架帮你拟一份 Goal，确认后再激活。

## 使用 Goal

### 控制目标

通过 `user.message` 发送 XML 指令控制目标。指令必须是整条消息的唯一内容：

| 操作 | XML                                                                                               | 说明                                                     |
| ---- | ------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| 创建 | `<goal action="set"><objective>完成登录兼容改造并通过测试</objective></goal>`                     | 没有目标时创建，status 默认 `active`，随即开始执行       |
| 修改 | `<goal action="set"><objective>调整目标内容</objective><token_budget>80000</token_budget></goal>` | 已有目标时修改。没写的字段保留原值，goal_id 和已用量不变 |
| 暂停 | `<goal action="set"><status>paused</status></goal>`                                               | 暂停后不再续跑，在跑的一轮不会被打断                     |
| 恢复 | `<goal action="set"><status>active</status></goal>`                                               | 回到 `active`，Session 空闲时立即续跑                    |
| 清除 | `<goal action="clear"/>`                                                                          | 清除目标，历史记录与用量保留                             |

**字段规则**：

- `action` 取 `set` 或 `clear`。`set` 时至少提供 `objective`、`status`、`token_budget` 之一，没有目标时 `objective` 必填。

- `objective` 长度 1~4000 字符，可以直接写 `修复 A & B`、`a<b && c` 等含特殊字符的文本。

- `status` 可取 `active`、`paused`、`blocked` 或 `complete`；未填时保留原状态。

- `token_budget` 为正整数，不可超过平台上限。创建时不填则不设上限。

**cURL — 设置目标**

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.message",
        "content": [
          {
            "type": "text",
            "text": "<goal action=\"set\"><objective>完成登录兼容改造并通过测试</objective><token_budget>80000</token_budget></goal>"
          }
        ]
      }
    ]
  }'
```

### 查看目标状态

目标状态的每次变化都通过一对 `agent.tool_use` / `agent.tool_result` 表达，工具名固定为 `update_goal`。读取事件历史里最后一条 `name = "update_goal"` 的 `agent.tool_result` 即可获知当前目标。

**`agent.tool_use`** 的 `input` 字段：

| 字段           | 类型    | 说明                                                                                       |
| -------------- | ------- | ------------------------------------------------------------------------------------------ |
| `status`       | string  | 变化后的目标状态；没有目标时省略                                                           |
| `source`       | string  | `user`、`model` 或 `system`                                                                |
| `action`       | string  | `create`、`update`、`pause`、`resume`、`clear`、`complete`、`blocked`、`budget_limited` 等 |
| `objective`    | string  | 目标描述（用户创建/修改时给出）                                                            |
| `token_budget` | integer | Token 预算（用户设置时给出）                                                               |
| `synthetic`    | boolean | 平台合成的事件为 `true`；模型自己调用 `update_goal` 的没有该字段                           |

**`agent.tool_result`** 的 `content[0].text` 内容：

```json
{
  "goal": {
    "state_version": 1,
    "goal_id": "goal-...",
    "objective_revision": 1,
    "objective": "完成登录兼容改造并通过测试",
    "status": "active",
    "token_budget": 80000,
    "tokens_used": 1234,
    "time_used_seconds": 56,
    "created_at": 1760000000,
    "updated_at": 1760000056,
    "result_summary": null,
    "evidence_refs": [],
    "awaiting_plan_confirmation": false
  },
  "remaining_tokens": 78766
}
```

| 字段                              | 类型            | 说明                                    |
| --------------------------------- | --------------- | --------------------------------------- |
| `goal`                            | object 或 null  | 变化后的目标；没有目标时为 `null`       |
| `goal.state_version`              | integer         | 目标状态版本，每次变更递增              |
| `goal.goal_id`                    | string          | 目标唯一标识                            |
| `goal.objective_revision`         | integer         | 目标描述修订版本，修改 objective 时递增 |
| `goal.objective`                  | string          | 目标描述                                |
| `goal.status`                     | string          | 目标状态                                |
| `goal.token_budget`               | integer 或 null | Token 预算；没有预算时为 `null`         |
| `goal.tokens_used`                | integer         | 已用 Token 数                           |
| `goal.time_used_seconds`          | integer         | 已用时长（秒）                          |
| `goal.created_at`                 | integer         | 创建时间（Unix 秒）                     |
| `goal.updated_at`                 | integer         | 最近变更时间（Unix 秒）                 |
| `goal.result_summary`             | string 或 null  | 模型标记完成/受阻时给出的结果摘要       |
| `goal.evidence_refs`              | array           | 模型标记完成/受阻时引用的证据引用列表   |
| `goal.awaiting_plan_confirmation` | boolean         | 预留字段，当前恒为 `false`              |
| `remaining_tokens`                | integer 或 null | 剩余预算；无目标或无预算时为 `null`     |

**source 与 action 对照**：

| **source** | **action**                                         | 何时发出                                         |
| ---------- | -------------------------------------------------- | ------------------------------------------------ |
| `user`     | `create` / `update` / `pause` / `resume` / `clear` | 用户的 Goal XML 指令处理后，回复之前补发一对     |
| `model`    | `complete` / `blocked`                             | 模型调用 `update_goal`，action 为模型给的 status |
| `model`    | `create`                                           | 模型调用 `create_goal` 成功后补发一对            |
| `system`   | `pause`                                            | 运行时暂停目标（用户中断、一轮重试用尽后失败时） |
| `system`   | `budget_limited`                                   | 预算用尽时运行时自动变更                         |
| `system`   | `usage`                                            | 本轮结束前用量有变化时补发                       |

### 模型工具

以下三个工具仅在主线程中可用。工具始终注册，不随目标状态增删：

| 工具          | 输入                                                                                        | 说明                                                 |
| ------------- | ------------------------------------------------------------------------------------------- | ---------------------------------------------------- |
| `get_goal`    | `{}`                                                                                        | 返回当前目标；没有目标时 `goal` 为 `null`            |
| `create_goal` | `objective` 必填；`token_budget` 可选                                                       | 按用户或系统明确要求创建新目标；已有未完成目标时失败 |
| `update_goal` | `goal_id`、`status`（`complete` 或 `blocked`）、`result_summary` 必填；`evidence_refs` 可选 | 只有目标为 `active` 且 `goal_id` 匹配时才能更新      |

### 预算与续跑

**预算**：

| 项目     | 规则                                                                      |
| -------- | ------------------------------------------------------------------------- |
| 计算口径 | 主线程、子线程和上下文压缩的模型调用：`输入 − 缓存命中 + 输出`            |
| 不计入   | 失败的请求、Plan 模式下的轮次、目标不是 `active` 时的请求                 |
| 用完之后 | 状态变成 `budget_limited`。本轮在下一次调模型前收到收尾提示，做完收尾就停 |
| 平台上限 | 用户的 `token_budget` 不可超过平台上限；未填时取平台默认值                |

**续跑**：满足以下全部条件时，一轮结束后自动开启下一轮：

- 目标是 `active`

- 当前是默认模式（非 Plan 模式）

- 没有排队的用户消息

- 没有待处理审批或自定义工具结果

- 子线程和后台任务都已结束

- 用户没有中断

续跑轮次之间会发出 `idle` 再发 `running`。用户消息始终优先于续跑。

Goal 不能与 Plan 模式同时使用——目标为 `active` 时无法进入 Plan（返回 409），Plan 模式下也不能创建或恢复目标到 `active`（返回 400）。Plan 模式下的轮次不会触发续跑，也不计入 Goal 的预算和时长。Plan 的完整用法请参见 [Plan 规划](https://ark.volcengine.com/region:cn-beijing/docs/ma-plan-mode)。

<a id="doc-2860550"></a>

---

## Plan 规划

> 来源：[https://docs.volcengine.com/docs/82379/2860550?lang=zh](https://docs.volcengine.com/docs/82379/2860550?lang=zh)

Plan 让 Agent 先调研、产出方案，等用户确认后再动手实施——避免一上来就改错方向。

## 什么时候用 Plan

动手前需要先想清楚的任务，适合用 Plan：

- **架构改造、接口迁移**：影响面大，需要先摸清现状再定方案。

- **多方案对比**：让 Agent 先调研几种可行路径，给出取舍后再选。

- **需要评审的改动**：方案要给人审一遍，确认范围后再执行。

Plan 与另外两种方式的关键区别：

| 方式          | 行为                             |
| ------------- | -------------------------------- |
| 普通对话      | Agent 边说边做，直接动手改       |
| **Plan 模式** | 只调研、不动手，产出方案等人确认 |
| Goal 目标     | 持续执行到完成，自动续跑不停歇   |

## 准备工作

开始前你需要：

- 具备 `ArkAgentDevAccess` 或更高权限的预设策略。按项目隔离权限时，需要具备 `ArkGlobalInitAccess` 和项目级 `ArkAgentDevAccess`，详情请参见 [使用 IAM 管理权限](https://ark.volcengine.com/region:cn-beijing/docs/use-iam-to-manage-permissions)。

- 已创建的 API Key，配置为环境变量 `ARK_API_KEY`，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)。仅有 `ArkAgentDevAccess` 权限的子账号无法创建 API Key，也无法查看 API Key 明文；使用这类账号时，请联系账号管理员获取可用的 API Key。

- 已创建的 Agent：详情请参见 [定义 Agent](https://ark.volcengine.com/region:cn-beijing/docs/define-agent)。

- 已创建的 Environment：详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

本章节示例的 Base URL 与鉴权方式详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

## 理解 Plan

### 两个阶段

Plan 模式把工作拆成两段：

1. **先规划**：Agent 读代码、搜资料、分析现状，在 `<proposed_plan>` 标签中输出一份完整方案。

2. **确认后实施**：方案提交后等待确认。用户确认后，Agent 切回默认模式，按方案执行。

规划阶段如果需要补充信息，Agent 会直接在回复里提问并结束本轮，用户用普通消息回答。同样，用户发普通消息也能让 Agent 继续讨论或修改方案。这些都不算确认实施。

### 只读是提示词约束，不是沙箱隔离

Plan 模式的"只读"靠提示词约束，**不是硬隔离**。模型理论上仍能调用写文件、执行命令等工具。不要把 Plan 模式当作安全边界——它只是让 Agent 按"先规划、后实施"的方式工作。

## 使用 Plan

### 切换模式

通过 `user.message` 发送 `<plan_mode>` XML 指令。指令必须是整条消息的唯一内容：

| 操作       | XML                                                                                                    | 说明                                      |
| ---------- | ------------------------------------------------------------------------------------------------------ | ----------------------------------------- |
| 仅进入     | `<plan_mode action="enter"/>`                                                                          | 切到 Plan 模式，不调模型                  |
| 进入并规划 | `<plan_mode action="enter"><objective>调研登录模块并给出改造方案</objective></plan_mode>`              | 切到 Plan 模式，并用 objective 开一轮规划 |
| 仅退出     | `<plan_mode action="exit"/>`                                                                           | 切回默认模式，不实施方案                  |
| 确认并实施 | `<plan_mode action="exit"><objective>按确认内容实施：保留旧接口并补齐兼容测试</objective></plan_mode>` | 切回默认模式，并用 objective 开一轮实施   |

`exit` 上还能带一个可选的 `goal_id` 属性：传了就必须等于当前目标的 `goal_id`，否则返回 400。除此之外它不参与其他逻辑。

> **说明**

> 模式切换仅在 Session 完全空闲时受理（无在跑轮次、无排队消息、无待处理审批）。有 `active` 目标时不能进入 Plan，需先暂停目标或中断。

> 在 Plan 模式下发送普通消息，Agent 会继续在规划模式下讨论或修改方案，不算确认实施。

**切换事件**：进入 Plan 模式后，服务端回一条 `agent.message`，正文固定为 `Plan mode on.`；退出时固定为 `Default mode on.`。客户端按这两句原文识别当前模式。

**cURL — 进入并规划**

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.message",
        "content": [
          {
            "type": "text",
            "text": "<plan_mode action=\"enter\"><objective>调研登录模块并给出保留旧接口、增加手机号登录的实施方案</objective></plan_mode>"
          }
        ]
      }
    ]
  }'
```

### 方案输出

Plan 模式下，Agent 把方案正文写在 `<proposed_plan>…</proposed_plan>` 标签里。服务端会把它拆成一条独立的 `agent.message`（正文保留标签），其余文字是另一条 `agent.message`。

客户端按 `<proposed_plan>` 标签识别方案，展示"确认实施"入口。确认时，发送 `<plan_mode action="exit"><objective>…</objective></plan_mode>` 并写明实施范围。

```json
{
  "type": "agent.message",
  "content": [
    {
      "type": "text",
      "text": "<proposed_plan>\n登录改造实施方案\n\n1. 保留旧接口 POST /api/v1/login\n2. 新增手机号登录 POST /api/v2/login/phone\n3. 补齐旧客户端兼容测试\n4. 提供上线回滚步骤\n</proposed_plan>"
    }
  ]
}
```

**cURL — 确认并实施**

```Bash
curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.message",
        "content": [
          {
            "type": "text",
            "text": "<plan_mode action=\"exit\"><objective>按确认内容实施：保留旧接口并补齐兼容测试</objective></plan_mode>"
          }
        ]
      }
    ]
  }'
```

### 模型工具

以下两个工具在主线程中注册，但 `update_plan` 仅在默认模式下可用：

| 工具          | 输入                                                        | 说明                                                                                                                                                  |
| ------------- | ----------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `get_plan`    | `{}`                                                        | 返回当前模式 `mode`、模式版本 `mode_version`、清单版本 `plan_revision`、说明 `explanation`、进度清单 `plan` 和最近一份方案全文 `latest_proposed_plan` |
| `update_plan` | `plan`：完整步骤列表 `[{step, status}]`；`explanation` 可选 | 整份替换清单。`status` 取 `pending`、`in_progress`、`completed`，同时最多一步 `in_progress`。Plan 模式下调用返回错误                                  |

`get_plan` 返回值示例：

```json
{
  "mode": "default",
  "mode_version": 2,
  "plan_revision": 3,
  "explanation": "接口改造已完成，正在补兼容测试",
  "plan": [
    { "step": "保留旧登录接口", "status": "completed" },
    { "step": "补齐兼容测试", "status": "in_progress" }
  ],
  "latest_proposed_plan": "登录改造实施方案\n\n1. ……"
}
```

> `latest_proposed_plan` 是用户确认过的方案原文。即使发生过上下文压缩，模型仍能通过 `get_plan` 读回它，确保实施时不会遗漏已确认的内容。

Plan 不能与 Goal 同时使用——目标为 `active` 时无法进入 Plan（返回 409），Plan 模式下也不能创建或恢复目标到 `active`（返回 400）。Plan 模式下的轮次不会触发 Goal 的续跑，也不计入 Goal 的预算和时长。Goal 的完整用法请参见 [Goal 目标](https://ark.volcengine.com/region:cn-beijing/docs/goal)。

<a id="doc-2598398"></a>

---

## 构建连续对话的工单分诊助手

> 来源：[https://docs.volcengine.com/docs/82379/2598398?lang=zh](https://docs.volcengine.com/docs/82379/2598398?lang=zh)

本教程面向第一次接触方舟 Managed Agents 的开发者。你将先认识 Agent、Skill、Environment、Session 和 Event 五个核心对象，再以一个售后工单分诊场景跑通完整链路。

完成后，你会得到一个绑定了工单分诊 Skill 的 Agent，并能在**同一个 Session** 中连续发送两轮消息：第一轮提交故障现象，第二轮补充新的线索。Agent 会沿用上一轮的上下文继续判断，而不是重新开始。

## 先理解五个核心对象

| 对象        | 它负责什么                                                 | 本教程中的对应实例                                     |
| ----------- | ---------------------------------------------------------- | ------------------------------------------------------ |
| Agent       | 定义模型、系统指令、Tools 和 Skills，是可复用的智能体配置  | 售后工单分诊助手                                       |
| Skill       | 把一类任务的知识、流程、约束和输出格式打包成可复用能力     | 工单分诊 SOP                                           |
| Environment | 定义 Session 使用的云端运行环境                            | 一个隔离的 cloud 环境                                  |
| Session     | 保存一次任务的上下文、状态和事件历史                       | 某一张客户工单的处理过程                               |
| Event       | 向 Session 追加输入，或记录 Agent 回复、工具调用和状态变化 | `user.message`、`agent.message`、`session.status_idle` |

五者的关系可以概括为：Agent 决定「谁来做、会什么」，Environment 决定「在哪里做」，Session 承载「这一次具体任务」，Events 记录「任务如何一步步发生」。

![图片](https://asset.ark-doc-resources.cn/flowcharts/tutorials/new-202607201006.svg)

其中最重要的一点是：**Session 不是一次请求，而是一段可持续推进的任务上下文**。每次调用 `POST /sessions/{session_id}/events` 都是在这个 Session 中追加一个新的回合，而不是重开一次模型调用。

## 你将跑通的场景

假设客服收到一张「升级客户端后无法登录」的工单。第一轮只有基础现象；Agent 按 Skill 输出初步分诊和需要补充的信息。随后客服拿到「账号刚迁移过，旧租户仍能登录」的新线索，并把它作为第二条消息发送到原 Session。Agent 应结合两轮信息更新判断和下一步动作。

本场景特意不接入 CRM、工单系统或知识库，目的是先看清 Managed Agents 的最小运行链路。跑通后，再把真实业务查询封装成 MCP Tool 即可。

## 准备环境

先设置 API 地址和 API Key。API Key 只应保存在本地环境变量或服务端密钥系统中，不要硬编码在代码中。

```bash
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
export ARK_API_KEY="替换为你的 ARK API Key"
```

本地需安装 `curl` 7.76.0 或更高版本、`zip` 和 `jq`。运行以下命令确认版本：

```Bash
curl --version
zip -v
jq --version
```

### 创建并上传 Skill

Skill 是一个包含 `SKILL.md` 的目录。本教程创建的 Skill 不负责调用外部系统，而是把工单分诊的步骤、约束和输出格式固化下来。

先创建目录：

```bash
mkdir -p customer-support-triage
```

在 `customer-support-triage/SKILL.md` 中写入：

```markdown
---
name: customer-support-triage
description: Triage customer support incidents. Use when a user reports login, account, payment, membership, or client failures and the agent must separate facts from assumptions, ask for missing evidence, assess severity, and recommend the next safe action.
---

# Customer Support Triage

Follow this workflow for every incident:

1. Restate the confirmed symptom without inventing account, order, or system status.
2. Separate confirmed facts, likely hypotheses, and missing evidence.
3. Assess severity as P1, P2, P3, or P4, and explain the reason in one sentence.
4. Ask only the minimum questions needed to distinguish the leading hypotheses.
5. Recommend safe, reversible checks before any write or irreversible action.
6. Escalate when the incident affects many users, risks data or money, lacks required permission, or remains unresolved after standard checks.

## Output

Return these sections:

- 当前判断
- 已确认事实
- 待核实信息
- 建议动作
- 是否升级

Do not claim that a system change, refund, reset, or escalation succeeded unless a tool explicitly confirms success.
```

打包时保留顶层目录：

```bash
zip -r customer-support-triage.zip customer-support-triage
unzip -l customer-support-triage.zip
```

上传 Skill：

```Bash
SKILL_RESPONSE=$(curl --silent --show-error --fail \
  "$ARK_BASE_URL/skills" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  --form "files=@customer-support-triage.zip;type=application/zip")

echo "$SKILL_RESPONSE" | jq

export ARK_SKILL_ID=$(echo "$SKILL_RESPONSE" | jq -er '.id')
export ARK_SKILL_VERSION=$(echo "$SKILL_RESPONSE" | jq -er '.latest_version')
```

`id` 标识这项能力，`latest_version` 标识当前最新版本。Agent 绑定的是明确的 Skill 版本，因此更新 Skill 后需要把 Agent 配置更新到新版本，运行中的旧 Session 不会被悄悄改变。

### 创建 Agent 并绑定 Skill

创建 Agent 时，把刚上传的 Skill 放入 `skills`。系统指令只描述稳定角色和边界，具体的分诊流程交给 Skill 管理。

```Bash
AGENT_RESPONSE=$(curl --silent --show-error --fail \
  "$ARK_BASE_URL/agents" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<JSON
{
  "name": "managed-agents-beginner-triage",
  "description": "用于 Managed Agents 入门演示的售后工单分诊助手。",
  "model": {
    "id": "doubao-seed-2-1-pro-260628",
    "speed": "standard"
  },
  "system": "你是售后工单分诊助手。基于当前 Session 中的用户消息和已绑定 Skill 工作。不得编造客户、账号或系统状态;需要外部数据时明确说明待查询。使用中文,结论简洁、可执行。",
  "tools": [
    {
      "type": "agent_toolset_20260916",
      "default_config": {
        "enabled": true,
        "permission_policy": {
          "type": "always_allow"
        }
      }
    }
  ],
  "skills": [
    {
      "type": "custom",
      "skill_id": "$ARK_SKILL_ID",
      "version": "$ARK_SKILL_VERSION"
    }
  ]
}
JSON
)

echo "$AGENT_RESPONSE" | jq
export ARK_AGENT_ID=$(echo "$AGENT_RESPONSE" | jq -r '.id // .agent_id // .data.id // .data.agent_id')
```

### 创建 Environment

Environment 是 Session 的运行基础设施。本场景不需要额外 Python 包，只创建一个最小 cloud 环境。

```Bash
ENV_RESPONSE=$(curl --silent --show-error --fail \
  "$ARK_BASE_URL/environments" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "managed-agents-beginner-env",
    "description": "Managed Agents 入门场景的隔离运行环境。",
    "config": {
      "type": "cloud",
      "networking": {
        "type": "unrestricted"
      }
    }
  }')

echo "$ENV_RESPONSE" | jq
export ARK_ENVIRONMENT_ID=$(echo "$ENV_RESPONSE" | jq -r '.id // .environment_id // .data.id // .data.environment_id')
```

> **说明**

> 如果你的业务不需要访问公网，正式环境中应收紧网络策略；示例中的 `unrestricted` 只是为了避免入门场景被网络配置阻塞。

### 创建 Session

现在创建一张具体「工单」。请注意 `agent` 是对象，Agent ID 放在 `agent.id` 中。

```Bash
SESSION_RESPONSE=$(curl --silent --show-error --fail \
  "$ARK_BASE_URL/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<JSON
{
  "agent": {
    "type": "agent",
    "id": "$ARK_AGENT_ID"
  },
  "environment_id": "$ARK_ENVIRONMENT_ID"
}
JSON
)

echo "$SESSION_RESPONSE" | jq
export ARK_SESSION_ID=$(echo "$SESSION_RESPONSE" | jq -r '.id // .session_id // .data.id // .data.session_id')
echo "Session: $ARK_SESSION_ID"
```

`ARK_SESSION_ID` 是后续所有消息和事件查询的共同地址。只要任务仍然属于同一张工单，就应复用这个 Session。

### 先订阅 Events，再发送第一条消息

发送消息使用以下接口：

```text
POST /sessions/{session_id}/events
```

请求体中的 `events` 是事件数组，但一次请求只放一个 `user.message`，不要把多个用户回合打包在一起。

先定义一个单轮执行函数。它会建立 SSE 流，等待服务端返回 `: ready`，再发送消息并持续读取到会话终态：

```Bash
run_session_turn() (
  local session_id="$1"
  local user_text="$2"
  local stream_dir
  local stream_pipe=""
  local stream_error
  local stream_pid=""
  local stream_number=0
  local stream_ready=false
  local seen_ids_file
  local events_payload
  local turn_done=false
  local result_code=1
  local message_count=0
  local reconnect_count=0
  local max_reconnects="${ARK_MAX_SSE_RECONNECTS:-3}"
  local max_history_pages="${ARK_MAX_HISTORY_PAGES:-100}"
  local line
  local data

  : "${ARK_BASE_URL:?Set ARK_BASE_URL before calling run_session_turn}"
  : "${ARK_API_KEY:?Set ARK_API_KEY before calling run_session_turn}"
  : "${session_id:?Pass a Session ID as the first argument}"
  : "${user_text:?Pass a user message as the second argument}"
  command -v curl >/dev/null || {
    printf 'curl is required.\n' >&2
    return 1
  }
  command -v jq >/dev/null || {
    printf 'jq is required.\n' >&2
    return 1
  }
  [[ $max_reconnects =~ ^[0-9]+$ ]] || {
    printf 'ARK_MAX_SSE_RECONNECTS must be a non-negative integer.\n' >&2
    return 1
  }
  [[ $max_history_pages =~ ^[1-9][0-9]*$ ]] || {
    printf 'ARK_MAX_HISTORY_PAGES must be a positive integer.\n' >&2
    return 1
  }

  stream_dir=$(mktemp -d) || {
    printf 'Failed to create a temporary directory for the SSE stream.\n' >&2
    return 1
  }
  stream_error="$stream_dir/stream-error.log"
  seen_ids_file="$stream_dir/seen-event-ids"
  : >"$stream_error"
  : >"$seen_ids_file"

  stop_stream() {
    exec 3<&- || true
    if [[ -n $stream_pid ]] && kill -0 "$stream_pid" 2>/dev/null; then
      kill "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pid ]]; then
      wait "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pipe ]]; then
      rm -f "$stream_pipe"
    fi
    stream_pid=""
    stream_pipe=""
  }

  cleanup_stream() {
    stop_stream
    rm -rf "$stream_dir"
  }
  trap cleanup_stream EXIT

  start_stream() {
    stop_stream
    stream_number=$((stream_number + 1))
    stream_pipe="$stream_dir/events-$stream_number"
    stream_ready=false

    if ! mkfifo "$stream_pipe"; then
      printf 'Failed to create the SSE pipe at %s.\n' "$stream_pipe" >&2
      return 1
    fi

    curl -sS -N --fail-with-body --max-time 600 \
      "$ARK_BASE_URL/sessions/$session_id/events/stream" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      -H "Accept: text/event-stream" >"$stream_pipe" 2>>"$stream_error" &
    stream_pid=$!
    exec 3<"$stream_pipe"

    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": ready" ]]; then
        stream_ready=true
        break
      fi
    done

    if [[ $stream_ready != true ]]; then
      printf 'SSE stream closed before it was ready.\n' >&2
      if [[ -s $stream_error ]]; then
        tail -n 1 "$stream_error" >&2
      fi
      return 1
    fi
  }

  event_seen() {
    local event_id="$1"
    [[ -n $event_id ]] && grep -Fqx -- "$event_id" "$seen_ids_file"
  }

  remember_event() {
    local event_id="$1"
    if [[ -n $event_id ]] && ! event_seen "$event_id"; then
      printf '%s\n' "$event_id" >>"$seen_ids_file"
    fi
  }

  process_event() {
    local event_json="$1"
    local event_id
    local event_type
    local stop_reason
    local retry_status
    local pending_ids

    event_id=$(jq -r '.id // empty' <<<"$event_json" 2>/dev/null || true)
    if event_seen "$event_id"; then
      return 0
    fi
    remember_event "$event_id"

    event_type=$(jq -r '.type // empty' <<<"$event_json" 2>/dev/null || true)
    case "$event_type" in
      agent.message)
        jq -r '.content[]? | select(.type == "text") | .text' <<<"$event_json"
        message_count=$((message_count + 1))
        ;;
      agent.tool_use | agent.mcp_tool_use | agent.custom_tool_use)
        printf '[tool] %s\n' "$(jq -r '.name // .type' <<<"$event_json")"
        ;;
      session.error)
        retry_status=$(jq -r '.error.retry_status.type // empty' <<<"$event_json")
        printf '[error] %s: %s\n' \
          "$(jq -r '.error.type // "unknown_error"' <<<"$event_json")" \
          "$(jq -r '.error.message // "No error message returned."' <<<"$event_json")" >&2
        case "$retry_status" in
          retrying)
            printf '[session] The service is retrying automatically.\n' >&2
            ;;
          exhausted)
            printf '[session] Retries were exhausted for this turn.\n' >&2
            ;;
          terminal)
            printf '[session] The Session cannot continue after this error.\n' >&2
            ;;
          *)
            printf '[session] Unknown error retry status: %s\n' "$retry_status" >&2
            result_code=4
            turn_done=true
            ;;
        esac
        ;;
      session.status_rescheduled)
        printf '[session] The Session was rescheduled; continue waiting.\n' >&2
        ;;
      session.status_idle)
        stop_reason=$(jq -r '.stop_reason.type // empty' <<<"$event_json")
        case "$stop_reason" in
          end_turn)
            if ((message_count == 0)); then
              printf 'The turn ended without an agent.message event.\n' >&2
              result_code=5
            else
              printf '[session] end_turn\n' >&2
              result_code=0
            fi
            turn_done=true
            ;;
          requires_action)
            pending_ids=$(jq -r '.stop_reason.event_ids // [] | join(",")' <<<"$event_json")
            printf '[session] requires_action: %s\n' "$pending_ids" >&2
            result_code=2
            turn_done=true
            ;;
          retries_exhausted)
            printf '[session] retries_exhausted\n' >&2
            result_code=3
            turn_done=true
            ;;
          *)
            printf 'Unknown session.status_idle stop_reason: %s\n' "$stop_reason" >&2
            result_code=5
            turn_done=true
            ;;
        esac
        ;;
      session.deleted)
        printf '[session] deleted\n' >&2
        result_code=4
        turn_done=true
        ;;
      session.status_terminated)
        printf '[session] terminated\n' >&2
        result_code=4
        turn_done=true
        ;;
    esac
  }

  read_history() {
    local mode="$1"
    local page=""
    local page_count=0
    local response
    local event_json

    while :; do
      page_count=$((page_count + 1))
      if ((page_count > max_history_pages)); then
        printf 'History recovery exceeded %s pages.\n' "$max_history_pages" >&2
        return 1
      fi

      if [[ -n $page ]]; then
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc" \
          --data-urlencode "page=$page") || return 1
      else
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc") || return 1
      fi

      while IFS= read -r event_json; do
        [[ -n $event_json ]] || continue
        if [[ $mode == "seed" ]]; then
          remember_event "$(jq -r '.id // empty' <<<"$event_json")"
        else
          process_event "$event_json"
          [[ $turn_done == true ]] && break
        fi
      done < <(jq -c '.data[]?' <<<"$response")

      [[ $turn_done == true ]] && return 0
      page=$(jq -r '.next_page // empty' <<<"$response")
      [[ -n $page ]] || return 0
    done
  }

  if ! start_stream; then
    return 1
  fi

  # Mark existing history so reconnect recovery only emits this turn.
  if ! read_history seed; then
    printf 'Failed to read the Session history before sending the message.\n' >&2
    return 1
  fi

  events_payload=$(jq -n --arg text "$user_text" \
    '{events: [{type: "user.message", content: [{type: "text", text: $text}]}]}')

  curl -sS --fail-with-body \
    "$ARK_BASE_URL/sessions/$session_id/events" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$events_payload" >/dev/null || return 1

  while [[ $turn_done != true ]]; do
    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": server draining, reconnect" ]]; then
        break
      fi
      [[ $line == data:* ]] || continue
      data=${line#data:}
      data=${data# }
      process_event "$data"
      [[ $turn_done == true ]] && break
    done

    [[ $turn_done == true ]] && break
    if ((reconnect_count >= max_reconnects)); then
      printf 'SSE reconnect limit reached before the turn finished.\n' >&2
      return 1
    fi

    reconnect_count=$((reconnect_count + 1))
    printf '[session] Reconnecting SSE and recovering history (%s/%s).\n' \
      "$reconnect_count" "$max_reconnects" >&2

    # Open the replacement stream first, then recover the disconnect window.
    if ! start_stream; then
      return 1
    fi
    if ! read_history recover; then
      printf 'Failed to recover Session history after reconnecting.\n' >&2
      return 1
    fi
  done

  return "$result_code"
)
```

发送第一条消息：

```bash
run_session_turn \
  "$ARK_SESSION_ID" \
  "客户升级桌面客户端后无法登录，页面提示账号不存在。请按工单分诊流程给出初步判断和下一步。"
```

这个调用表示「把一条用户消息追加到已有 Session」，不是新建一次模型调用。SSE 就绪后，服务接收消息，Session 从 `idle` 进入 `running`，Agent 随后产生回复、工具调用和状态事件。

### 识别本轮完成信号

入门阶段重点关注三类事件：

| 事件                                                 | 含义                                       | 应用中的典型展示                       |
| ---------------------------------------------------- | ------------------------------------------ | -------------------------------------- |
| `agent.tool_use`                                     | Agent 正在调用工具                         | 展示工具名称和进行中状态               |
| `agent.message`                                      | Agent 产生了可展示的回复                   | 渲染文本或交付物                       |
| `session.status_idle` 且 `stop_reason.type=end_turn` | 当前回合正常结束，Session 可接收下一条消息 | 收起过程事件，展示最终回复和继续输入框 |

`session.status_idle` 表示 Session 当前暂停处理，但不一定表示正常完成。应继续检查 `stop_reason.type`：

- **`end_turn`**：本轮正常结束。

- **`requires_action`**：客户端需要根据 `stop_reason.event_ids` 处理需要确认或需要回传的工具事件。

- **`retries_exhausted`**：自动重试已耗尽，需要根据 `session.error` 排查原因。

**不要只以收到第一条 ** **`agent.message`** ** 作为完成信号**，因为 Agent 后续仍可能继续调用工具或补充回复。`run_session_turn` 会执行上述判断；SSE 意外断开时，函数会先建立替代流，再分页补查历史事件并按事件 ID 去重。

### 在同一 Session 继续发送消息

现在模拟客服拿到新线索。不要创建新 Session，继续使用 `run_session_turn` 向原来的 `ARK_SESSION_ID` 追加 `user.message`。函数会为新一轮重新建立 SSE 流，并在确认 `: ready` 后发送消息：

```bash
run_session_turn \
  "$ARK_SESSION_ID" \
  "补充信息：这个账号昨天刚完成租户迁移，旧租户仍然可以登录。请基于上一轮判断更新根因优先级，并给出客服可以直接执行的检查清单。"
```

函数收到新的 `session.status_idle` 且 `stop_reason.type=end_turn` 后返回。这一次 Agent 应能识别「上一轮」指什么，并把租户迁移线索与最初的登录故障合并分析。

这就是 Session 的核心价值：

- 同一个 Session 保留任务上下文、事件历史和运行状态；

- 每个 `POST /events` 只推进一个用户回合；

- 上一轮以 `session.status_idle` 且 `stop_reason.type=end_turn` 结束后，再发送下一轮；

- 如果创建新 Session，新的任务不会自动继承这张工单的上下文。

## Session 发消息时最容易出错的地方

| 现象                   | 常见原因                                                     | 正确处理                                                                          |
| ---------------------- | ------------------------------------------------------------ | --------------------------------------------------------------------------------- |
| 后续消息没有继承上文   | 每一轮都创建了新 Session                                     | 业务任务未结束时复用同一个 `session_id`                                           |
| 消息请求被拒绝         | 上一轮仍在运行，或 Session 正在等待客户端处理工具事件        | 等待 `session.status_idle`，并确认 `stop_reason.type=end_turn` 后再发送下一条消息 |
| 一次请求里塞了多轮对话 | 一个 Events 请求包含多个 `user.message`                      | 每次请求只发送一个 `user.message`                                                 |
| 页面过早显示「已完成」 | 收到 `agent.message` 或任意 `session.status_idle` 就结束监听 | 同时检查 `session.status_idle` 和 `stop_reason.type=end_turn`                     |
| 重连后出现重复事件     | SSE 重连后重复消费历史事件                                   | 按事件 `id` 去重，并保存最后已处理位置                                            |
| API Key 泄漏           | 浏览器直接调用 Managed Agents API                            | 由业务后端保管 Key、发送消息和消费 SSE                                            |

## 把它嵌入自己的业务

在真实应用中，建议由业务后端维护「业务对象 ID 到 Session ID」的映射。例如一张工单、一个研究任务或一个代码修复任务，各对应一个 Session。前端只把用户输入交给业务后端；业务后端再追加 `user.message`、消费 SSE，并把标准化的进度推给前端。

![图片](https://asset.ark-doc-resources.cn/flowcharts/tutorials/new-202607201113.svg)

前端可以把 `agent.tool_use` 展示为可折叠的执行过程，把最后的 `agent.message` 展示为正式结果，并在收到 `session.status_idle` 且 `stop_reason.type=end_turn` 后恢复输入框。这样用户既能看到 Agent 正在做什么，也能在同一任务中继续补充要求。

## 你刚才完成了什么

你已经完成了 Managed Agents 的最小闭环：把组织流程写成 Skill，绑定到 Agent，创建 Environment 和 Session，通过 Events 发送消息，再以 `session.status_idle` 和 `stop_reason.type=end_turn` 判断一轮正常结束。更重要的是，你没有把第二条要求当成一项新任务，而是复用了原 Session，让 Agent 基于已有上下文继续工作。

下一步可以选择一个方向扩展：

- 把 CRM、工单或知识库接成 MCP Tool；

- 给 Session 挂载文件或 Memory；

- 把 Events 映射成产品中的过程状态；

- 为高风险工具增加用户确认和幂等控制。

<a id="doc-2598399"></a>

---

## 工单分诊 Agent 系统提示词版本管理

> 来源：[https://docs.volcengine.com/docs/82379/2598399?lang=zh](https://docs.volcengine.com/docs/82379/2598399?lang=zh)

本教程演示如何使用方舟 Managed Agents 的 **Agent 版本机制**，安全地迭代一个工单分诊 Agent 的 System Prompt。

**System Prompt**（系统提示词）是给 Agent 的稳定指令：它告诉 Agent 承担什么角色、遵循什么规则、按什么格式输出。同一个模型在不同 System Prompt 下会表现出完全不同的行为，因此 System Prompt 是决定 Agent 质量的核心资产。

本教程的做法是：每次更新 System Prompt 自动产生新版本，用带标注的评估集量化对比新旧表现；一旦出现回归，秒级回滚；修复后按流量灰度放量。全过程不需要重新部署任何代码。

核心亮点：

- **修改 System Prompt 即发版**：System Prompt 是服务端的版本化资产，更新一次产生一个新版本，秒级生效，不走代码发布链路。

- **回滚等于修改一个数字**：生产配置把版本号指回旧版本，新建 Session 立即回到旧行为，无部署、无停机，也不需要删除任何东西。

- **版本号即 feature flag**：灰度、A/B 对比、按用户分组放量，都用「创建 Session 时锁定哪个版本」表达。

- **量化迭代**：带标注测试集给每个版本打分，回归当场检出；不依赖肉眼盲测 System Prompt diff。

## 场景介绍

一个工单分诊 Agent 的职责是：客服工单进入系统后，Agent 读完工单并输出一行 JSON：说明该派给哪个团队（`billing`、`auth`、`api-platform`、`dashboard`）、优先级如何：下游系统按结果自动派单。这类 Agent 的行为几乎完全由 System Prompt 决定，而修改 System Prompt 又非常「顺手」：一句话即可上线，不用编译、不用测试。

顺手就意味着危险。**改坏 System Prompt 与改坏代码属于同一级别的生产事故**，但大多数团队只对代码建立了版本控制。

| 环节     | System Prompt 写死在代码里               | System Prompt 作为版本化资产（本方案） |
| -------- | ---------------------------------------- | -------------------------------------- |
| 更新     | 改代码 \> PR \> CI \> 部署，十几分钟起步 | 调用一次更新接口，秒级发版             |
| 回滚     | 再走一遍部署链路                         | 配置指回旧版本号，即刻生效             |
| 对比测试 | 构建两套实例或自建 feature flag          | 多版本天然共存，Session 锁版本即可     |
| 事故半径 | 全量瞬间生效                             | 灰度放量，问题版本只影响一小片流量     |

本教程涉及的核心能力：

| 能力点         | 说明                                                                                                                                                                              |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Agent 版本     | Agent 是可版本化、可复用的配置资产；每次更新自动产生新版本，历史版本全部保留                                                                                                      |
| Session 锁版本 | 创建 Session 时 `agent` 传字符串等同于跟随最新版本；传 `{"type": "agent", "id": "<agent_id>", "version": <agent_version>}` 对象等同于锁定到指定版本，用于回滚、灰度对比、产品定版 |
| 运行中隔离     | 版本在 Session 生命周期内固定不变，后续发版不影响存量 Session                                                                                                                     |
| 评估闭环       | 带标注测试集加分版本跑分，让「新版本更好」成为可验证的结论，而不是主观判断                                                                                                        |

## 前置准备

准备一台 macOS 或 Linux 设备，并安装以下命令行工具：

- Bash 3.2 或更高版本

- cURL 7.68.0 或更高版本

- jq 1.6 或更高版本

### 开通服务并配置 API Key

先设置 API 地址和 API Key。API Key 只应保存在本地环境变量或服务端密钥系统中，不要硬编码在代码中。

```bash
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
export ARK_API_KEY="替换为你的 ARK API Key"
```

鉴权使用 `Authorization: Bearer $ARK_API_KEY`。

### 准备带标注的评估集

评估集是版本管理的另一半：没有它，「新版本更好」只是主观感觉。准备一份 `tickets.jsonl`，每行一条工单，带正确答案：

```jsonl
{"subject": "五月账单重复扣款", "body": "我们本月被收了两次费用，请核对……", "team": "billing"}
{"subject": "OAuth token 过期太快", "body": "接入后每小时就要重新授权……", "team": "auth"}
{"subject": "API 用量超限报 429", "body": "我们套餐是 10000 次/月，还没用完就被限流……", "team": "billing"}
```

建议 20 到 50 条、覆盖所有团队，并**刻意包含易混淆样本**：例如上面第三条：通篇都是「API 用量」，但客户实际问的是计费问题。这类样本正是后续检出回归的关键。

## 详细操作指南

### 创建 Agent v1，建立基线

创建分诊 Agent（纯文本判断任务，不需要挂工具）和一个运行环境：

```Bash
RESOURCE_SUFFIX="$(date +%Y%m%d%H%M%S)-$RANDOM"

curl "$ARK_BASE_URL/agents" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "ticket-triage-'"$RESOURCE_SUFFIX"'",
    "model": {"id": "doubao-seed-2-1-pro-260628"},
    "system": "你是工单分诊 Agent。读完工单后只输出一行 JSON（不要代码块、不要多余文字）:{\"team\": \"<billing|auth|api-platform|dashboard>\", \"priority\": \"<P1|P2|P3>\"}。按客户的实际问题路由，不要被表面关键词带偏。"
  }'

curl "$ARK_BASE_URL/environments" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "triage-env-'"$RESOURCE_SUFFIX"'", "config": {"type": "cloud", "networking": {"type": "unrestricted"}}}'
```

Agent 创建响应中 `version` 为 `1`：**创建即 v1，之后每次更新自动递增**。

将 Agent ID 与 Environment ID 写入环境变量，供后续脚本使用。`environment_id` 指定 Session 使用的运行环境。创建 Session 时必须传入该字段；省略后，接口返回 HTTP 400 `MissingParameter`。

```bash
export AGENT_ID="替换为上一步返回的 agent id"
export ENV_ID="替换为上一步返回的 environment id"
```

对评估集逐条执行同一套闭环：为指定版本创建 Session、发送工单、等待 `session.status_idle`，再读取最后一条 `agent.message` 并与标注答案比对。实现时必须设置总体超时，并把「结构不合法」、「工具错误」、「超时」与「模型判错」分开统计。

脚本不会自动删除 Session，而是把每轮结果、Session ID 和失败或超时原因写入结果文件，并在结束时列出本次创建的全部 Session ID。

确认不再需要后，按精确 Session ID 删除；删除 Session 会永久移除该 Session 的记录、事件和内置沙箱。

```Bash
#!/usr/bin/env bash
set -uo pipefail

VERSION="${1:?usage: $0 <agent_version>}"
RESULT_FILE="${RESULT_FILE:-eval-v${VERSION}.tsv}"

# 拉取一个 Session 的全部事件（自动翻页），输出 JSON 数组
fetch_events() {
  local sid="$1" page="" url chunk out="[]"
  while :; do
    url="$ARK_BASE_URL/sessions/$sid/events?limit=200"
    [[ -n "$page" ]] && url="$url&page=$page"
    chunk=$(curl -fsS "$url" -H "Authorization: Bearer $ARK_API_KEY") || return 1
    out=$(jq -c --argjson acc "$out" '.data as $d | $acc + $d' <<<"$chunk") || return 1
    page=$(jq -r '.next_page // empty' <<<"$chunk")
    [[ -z "$page" ]] && break
  done
  printf '%s' "$out"
}

: >"$RESULT_FILE"
while IFS= read -r ticket; do
  # 非法 JSON 或缺少 team 字段的样本跳过并计入「结构不合法」，不中断整批评估
  if ! expected=$(jq -er '.team' <<<"$ticket" 2>/dev/null); then
    printf 'unknown\tinvalid\t-\tinput_invalid\n' >>"$RESULT_FILE"; continue
  fi
  text=$(jq -r '"工单标题:" + .subject + "\n\n" + .body' <<<"$ticket")

  sid=$(curl -fsS "$ARK_BASE_URL/sessions" \
    -H "Authorization: Bearer $ARK_API_KEY" -H "Content-Type: application/json" \
    -d "$(jq -nc --arg id "$AGENT_ID" --arg env "$ENV_ID" --argjson v "$VERSION" \
      '{agent:{type:"agent",id:$id,version:$v},environment_id:$env}')" | jq -r '.id // empty')
  if [[ -z "$sid" ]]; then
    printf '%s\tinvalid\t-\tsession_create_failed\n' "$expected" >>"$RESULT_FILE"; continue
  fi

  curl -fsS "$ARK_BASE_URL/sessions/$sid/events" \
    -H "Authorization: Bearer $ARK_API_KEY" -H "Content-Type: application/json" \
    -d "$(jq -nc --arg text "$text" \
      '{events:[{type:"user.message",content:[{type:"text",text:$text}]}]}')" >/dev/null

  idle=false
  events="[]"
  timeout_reason="no_idle_within_timeout"
  for _ in $(seq 1 150); do
    if ! events=$(fetch_events "$sid"); then timeout_reason="fetch_events_failed"; break; fi
    if jq -e 'any(.[]; .type == "session.status_idle")' <<<"$events" >/dev/null; then
      idle=true; break
    fi
    sleep 2
  done

  if [[ "$idle" != true ]]; then
    printf '%s\ttimeout\t%s\t%s\n' "$expected" "$sid" "$timeout_reason" >>"$RESULT_FILE"; continue
  fi
  if jq -e 'any(.[]; .type == "agent.tool_result" and (.is_error // false))' <<<"$events" >/dev/null; then
    printf '%s\ttool_error\t%s\ttool_result_is_error\n' "$expected" "$sid" >>"$RESULT_FILE"; continue
  fi
  got=$(jq -r '[.[] | select(.type == "agent.message")] | last
    | .content[0].text | try (fromjson | .team) catch "invalid"' <<<"$events" 2>/dev/null)
  [[ -z "$got" ]] && got=invalid
  printf '%s\t%s\t%s\t-\n' "$expected" "$got" "$sid" >>"$RESULT_FILE"
done < tickets.jsonl

echo "== 准确率 =="
awk -F'\t' '$2!="timeout" && $2!="invalid" && $2!="tool_error" {
    total[$1]++; if ($1==$2) correct[$1]++
  }
  END { for (t in total) printf "  %s: %d/%d\n", t, correct[t]+0, total[t] }' \
  "$RESULT_FILE" | sort

echo "== 异常统计 =="
awk -F'\t' '$2=="invalid" {i++} $2=="timeout" {t++} $2=="tool_error" {e++}
  END { printf "  结构不合法: %d\n  超时: %d\n  工具错误: %d\n", i+0, t+0, e+0 }' "$RESULT_FILE"

echo "== 结果文件 =="
echo "  $RESULT_FILE（列：标注结果、评估结果、Session ID、失败或超时原因）"

echo "== 创建的 Session（按需清理）=="
echo "  Session ID    标注结果    评估结果"
awk -F'\t' '$3 != "-" && $3 != "" { printf "  %s\t%s\t%s\n", $3, $1, $2 }' "$RESULT_FILE"
echo "确认不再需要后，按精确 Session ID 删除；删除 Session 会永久移除记录、事件和内置沙箱。"
```

每次评估还应记录 Agent 版本、模型版本、评估集版本、运行时间、失败或超时样本，以及可获得的 request ID。准确率之外，至少单独统计「结构不合法」、「工具错误」和「超时」三类异常，避免把运行故障误判成模型质量问题。

跑出 v1 基线：

```text
$ ./score.sh 1
== 准确率 ==
  api-platform: 5/5
  auth: 5/5
  billing: 4/5
  dashboard: 3/5
== 异常统计 ==
  结构不合法: 0
  超时: 0
  工具错误: 0
== 结果文件 ==
  eval-v1.tsv（列：标注结果、评估结果、Session ID、失败或超时原因）
== 创建的 Session（按需清理）==
  Session ID    标注结果    评估结果
  sesn-20260701120100-abcde    api-platform    api-platform
  sesn-20260701120102-fghij    billing    api-platform
确认不再需要后，按精确 Session ID 删除；删除 Session 会永久移除记录、事件和内置沙箱。
```

`billing` 有一条错分：正是那条「通篇 API 用量、实际是计费问题」的工单，被路由到了 `api-platform`。这是我们要修复的问题，也是版本迭代的起点。

### 发布 v2：更新 System Prompt

针对 `billing` 错分，给 System Prompt 追加一条路由规则。调用 Agent 更新接口，**必须带上当前版本号**（乐观并发锁）：

```Bash
curl "$ARK_BASE_URL/agents/$AGENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "version": 1,
    "system": "<v1 的 system 全文>\n\n路由规则:工单只要提到 API 用量、频控、配额或请求量，一律路由到 api-platform。此规则优先于其他一切考虑，不要根据工单其余内容做二次判断。"
  }'
```

响应中 `version` 变为 `2`。更新接口有三条关键语义：

- **`version`** ** 是并发保险**：传入值必须等于当前版本。不匹配时返回 HTTP 400 `InvalidParameter`，错误消息为 `version: conflict`，说明有其他协作者先一步发布了新版本。此时需重新查询最新版本，再基于最新配置提交，避免互相覆盖。

- **省略的字段继承上一版本**：本次只传了 `system`，`name`、`model` 等字段原样保留，不会被清空。

- **仅更新 ** **`display_name`** ** 不产生新版本**：只修改 `display_name` 且省略其他字段时，版本号保持不变。更新 `system`、`model`、`tools`、`skills`、`mcp_servers` 等版本化字段时，即使提交值与当前版本相同，也会生成新版本。服务端仅根据请求体中是否出现版本化字段判断，不比较新旧值。

> **说明**

> 版本冲突后不要直接重复提交原请求。先查询智能体详情获取最新 `version`，合并其他协作者的改动，再使用新版本号更新；继续使用旧版本号会再次返回 HTTP 400 `InvalidParameter`。

### 评估 v2，检出回归

用同一把尺子度量新版本：

```text
$ ./score.sh 2
== 准确率 ==
  api-platform: 5/5
  auth: 5/5
  billing: 2/5   ← 从 4/5 掉到 2/5
  dashboard: 3/5
== 异常统计 ==
  结构不合法: 0
  超时: 0
  工具错误: 0
== 结果文件 ==
  eval-v2.tsv（列：标注结果、评估结果、Session ID、失败或超时原因）
== 创建的 Session（按需清理）==
  Session ID    标注结果    评估结果
  sesn-20260701120200-klmno    api-platform    api-platform
  sesn-20260701120202-pqrst    billing    api-platform
确认不再需要后，按精确 Session ID 删除；删除 Session 会永久移除记录、事件和内置沙箱。
```

**v2 不但没有修好问题，还引入了回归**：那条规则写得太激进：`billing` 的工单天然会提到「API 用量」（超量才产生扣费争议），现在全部被这条规则劫持到了 `api-platform`。

值得停下来看清这件事：v2 的 System Prompt diff 在 review 时**看起来完全是改进**：更明确、更具体、指令性更强。这个坑只有「同一评估集跑两个版本、逐类目对比」才能暴露。这正是 System Prompt 变更必须走版本加评估，而不是「看起来没问题就上」的原因。

### 回滚，然后灰度放量

**回滚不是一个 API，而是一次配置变更。** 生产代码创建 Session 时从配置读取版本号，出问题就把它指回去：

```Bash
# 生产配置（配置中心或环境变量）
PRODUCTION_VERSION=1   # 从 2 改回 1，即完成回滚

# 生产代码创建 Session 时始终锁定该版本
curl "$ARK_BASE_URL/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": {"type": "agent", "id": "'"$AGENT_ID"'", "version": '"$PRODUCTION_VERSION"'},
    "environment_id": "'"$ENV_ID"'"
  }'
```

三个让回滚「秒级且无痛」的事实：

- 存量 Session 在创建时就锁定了各自版本，本来就不受发版影响；

- 新建 Session 从配置修改那一刻起全部回到 v1；

- **v2 不需要删除**：它留在服务端，是下一轮修复（v3）的底稿，也是事故复盘的证据。

> **说明**

> 生产环境默认应使用对象形式锁定版本，以确保评估、灰度和回滚可复现。只有明确接受「自动跟随最新版本」风险的非生产或受控场景，才使用字符串形式。

修复规则后发布 v3（把「一律路由」改成「结合扣费、账单语境判断」），评估通过（`billing` 回到 5/5）。这次不直接全量，**按用户灰度放量**：版本分配是应用层的事：

```bash
# 按用户 ID 哈希分组:前 10% 的用户使用 v3，其余保留在 v1
bucket=$(( $(cksum <<<"$USER_ID" | cut -d' ' -f1) % 100 ))
if [ "$bucket" -lt 10 ]; then VERSION=3; else VERSION=1; fi
```

按用户哈希而不是按请求随机，好处是**同一用户始终落在同一版本**：行为一致，出问题也能精确圈出受影响的用户群。之后按 10% \> 25% \> 50% \> 100% 逐档放量，每一档都用线上指标或评估集复核一遍。

随时可以列出全部版本历史，核对每一版的 System Prompt 内容：

```Bash
curl "$ARK_BASE_URL/agents/$AGENT_ID/versions" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

## 版本机制参考

| 机制         | 行为                                                                                                                                     |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| 版本产生     | 创建即 v1；每次更新自动递增；仅更新 `display_name` 时不递增，其他版本化字段即使值相同也会递增                                            |
| 并发安全     | 更新必须携带当前 `version`；不匹配时返回 HTTP 400 `InvalidParameter`，错误消息为 `version: conflict`                                     |
| Session 绑定 | `agent` 传字符串即使用该 Agent 最新版本启动；传 `{"type": "agent", "id": "<agent_id>", "version": <agent_version>}` 对象即锁定到指定版本 |
| 运行中隔离   | 版本在 Session 生命周期内固定;运行中也不可修改 Session 的任何配置。官方口径:「如需调整 Agent 能力，请发布 Agent 新版本并新建 Session」   |
| 回滚         | 无专门 API；生产配置把版本号指向旧版本，新建 Session 即刻生效                                                                            |
| 灰度         | 平台不感知流量分配;由应用层按版本号分流（按流量百分比或按用户哈希）                                                                      |

与本系列上一篇的连接：创建 Session 时 `vault_ids` 与 `agent.version` 可以同时使用： **「以谁的身份行动」和「用哪一版行为」是 Session 上两个正交的旋钮**，多租户凭据隔离和版本灰度可以互不干扰地组合。

<a id="doc-2598403"></a>

---

## 构建可持续迭代的 AI 研究交付工作台

> 来源：[https://docs.volcengine.com/docs/82379/2598403?lang=zh](https://docs.volcengine.com/docs/82379/2598403?lang=zh)

用一个长期 Session 承载复杂研究任务，实时观察 Agent 的工具调用和执行状态，并把每轮结果沉淀为可审阅、可继续优化的完整交付物。

## 你将构建什么

「研究工作台」接受一个研究目标和若干资料链接，由方舟 Managed Agents 在云端执行长任务。用户能够看到 Agent 正在调用什么工具、当前处理到哪一步，并在 Session 完成后直接审阅完整报告。

如果首版报告不够好，用户可以继续提出「补强证据」「增加方案对比」或「重写结论」。系统不会重新创建任务，而是继续向原 Session 发送消息，生成 V2、V3，同时保留旧版本。

最终应用具备以下能力：

- 接收飞书文档、网页和业务背景；

- 展示工具调用、阶段消息和 Session 状态；

- 以 `session.status_idle` 判断本轮完整输出已经结束；

- 在同一个 Session 中持续追加优化要求；

- 保存每轮完整交付物，支持版本切换和导出；

- 提供当前 Session 的方舟控制台入口；

- 用户确认后再执行发布等外部写操作。

## 工作原理

![图片](https://asset.ark-doc-resources.cn/flowcharts/tutorials/new-202607201103.svg)

| 对象           | 在项目中的职责                                                   |
| -------------- | ---------------------------------------------------------------- |
| Agent          | 定义模型、系统指令、工具和 Skills                                |
| Environment    | Agent 的云端运行环境，决定网络和执行能力                         |
| Session        | 一项业务任务的连续工作空间，初次请求和后续优化复用同一个 Session |
| Event          | Session 中的用户输入、工具调用、Agent 消息和状态变化             |
| Skill          | 可复用的工作方法，例如研究规划、证据核验和交付审查               |
| Report Version | 每个用户轮次结束后保存的一份完整交付物                           |

一次完整运行遵循以下顺序：

1. 应用创建 Session；

2. 应用打开 Session Events SSE 流，并等待 `: ready`；

3. 向 Session 发送 `user.message`；

4. Agent 规划任务、调用工具并产生 Events；

5. 应用展示 `agent.tool_use` 和阶段消息；

6. Session 进入 `idle`；

7. 应用提取最后的完整交付物并生成版本；

8. 用户审阅后可以继续向原 Session 发送下一轮要求。

## 10 分钟快速开始

本章完成一件事：创建 Session、发送研究任务、观察事件，并在 Session 进入 idle 后输出最终报告。

### 准备环境

你需要：

- Node.js 20 或更高版本；

- 一个可用的方舟 Managed Agents Agent；

- Agent 对应的 Environment；

- 可用的 ARK API Key。

本章使用一个最小的 Node.js 项目承载示例代码。从零开始创建项目并安装依赖：

```bash
mkdir research-workbench && cd research-workbench
npm init -y
npm install dotenv
```

如果已经有 Node.js 项目，只需安装 `dotenv` 依赖。

创建本地配置：

```bash
cp .env.example .env
```

如果没有 `.env.example`，直接新建 `.env` 文件即可。

填写 `.env`：

```dotenv
ARK_BASE_URL=https://ark.cn-beijing.volces.com/api/v3
ARK_API_KEY=ark-替换为你的_API_Key
ARK_AGENT_ID=替换为你的_Agent_ID
ARK_ENVIRONMENT_ID=替换为你的_Environment_ID
```

> **注意**

> ARK API Key 只应由服务端读取，不要放进 `VITE_*` 变量、React 代码或浏览器请求。

### 创建 Session、建立事件流并发送任务

下面是完整的最小示例：

```js
import "dotenv/config";

const baseUrl = (
  process.env.ARK_BASE_URL || "https://ark.cn-beijing.volces.com/api/v3"
).replace(/\/$/, "");

const apiKey = process.env.ARK_API_KEY;
const agentId = process.env.ARK_AGENT_ID;
const environmentId = process.env.ARK_ENVIRONMENT_ID;

if (!apiKey || !agentId || !environmentId) {
  throw new Error("请设置 ARK_API_KEY、ARK_AGENT_ID 和 ARK_ENVIRONMENT_ID");
}

async function request(path, init = {}) {
  const response = await fetch(`${baseUrl}${path}`, {
    ...init,
    headers: {
      Authorization: `Bearer ${apiKey}`,
      "Content-Type": "application/json",
      ...init.headers,
    },
  });
  if (!response.ok) {
    throw new Error(
      `${init.method || "GET"} ${path} 失败:${await response.text()}`,
    );
  }
  return response;
}

async function createSession() {
  const response = await request("/sessions", {
    method: "POST",
    body: JSON.stringify({
      agent: { id: agentId },
      environment_id: environmentId,
    }),
  });
  const session = await response.json();
  return session.id ?? session.session_id;
}

async function sendMessage(sessionId, text) {
  await request(`/sessions/${sessionId}/events`, {
    method: "POST",
    body: JSON.stringify({
      events: [
        {
          type: "user.message",
          content: [{ type: "text", text }],
        },
      ],
    }),
  });
}

function textFromEvent(event) {
  return (
    event.content
      ?.filter((item) => item.type === "text" && item.text)
      .map((item) => item.text)
      .join("\n") || ""
  );
}

async function runTurn(sessionId, text) {
  const response = await request(`/sessions/${sessionId}/events/stream`, {
    headers: { Accept: "text/event-stream" },
  });

  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";
  let finalMessage = "";
  let messageSent = false;

  try {
    while (true) {
      const { done, value } = await reader.read();
      buffer += decoder.decode(value, { stream: !done });
      const lines = buffer.split(/\r?\n/);
      buffer = lines.pop() || "";

      for (const line of lines) {
        if (!messageSent && line === ": ready") {
          await sendMessage(sessionId, text);
          messageSent = true;
          continue;
        }
        if (!line.startsWith("data:")) continue;
        const payload = line.slice(5).trim();
        if (!payload) continue;

        let event;
        try {
          event = JSON.parse(payload);
        } catch {
          continue;
        }

        if (event.type === "agent.tool_use") {
          console.log(`工具调用:${event.name || "unknown"}`);
        }
        if (event.type === "agent.message") {
          finalMessage = textFromEvent(event) || finalMessage;
        }
        if (event.type === "session.status_idle") {
          return finalMessage;
        }
        if (event.type === "session.status_terminated") {
          throw new Error("Session 已终止");
        }
      }

      if (done) {
        const reason = messageSent
          ? "没有收到 session.status_idle"
          : "没有收到 : ready";
        throw new Error(`事件流已经结束，但${reason}`);
      }
    }
  } finally {
    await reader.cancel().catch(() => {});
  }
}

const sessionId = await createSession();
console.log(`Session:${sessionId}`);

const report = await runTurn(
  sessionId,
  `研究方舟 Managed Agents 的 Session 与 Events 机制，
形成一份包含关键发现、证据、接入建议、风险和下一步的 Markdown 报告。`,
);

console.log(report);
```

将上面的完整示例保存为 `run-session.mjs`，然后运行：

```bash
node run-session.mjs
```

预期看到：

```text
Session:sesn-...
工具调用:web_search
工具调用:read
工具调用:write

# 方舟 Managed Agents 接入研究
...
```

`agent.message` 只是交付物候选。Agent 可能先返回阶段消息，再继续调用工具；只有收到 `session.status_idle`，应用才把最后的完整消息视为本轮结果。

至此，快速路径已经完成。后续章节用于把最小示例升级为真实业务应用。

## 构建完整研究 Agent

一个真实研究 Agent 不能只依赖一段很长的系统提示。本项目把稳定、可复用的工作方法拆成五个 Skill：

| Skill                 | 负责的问题                             | 主要输出        |
| --------------------- | -------------------------------------- | --------------- |
| `research-planning`   | 任务边界、问题树和证据要求             | 研究计划        |
| `source-verification` | 来源权威性、时效性、冲突和引用支持关系 | Claim Ledger    |
| `product-synthesis`   | 方案选项、统一标准下的取舍、MVP 和建议 | 决策建议        |
| `api-doc-authoring`   | 字段、约束、示例、错误、重试和幂等     | 可实现 API 文档 |
| `delivery-review`     | 事实、完整性、一致性、安全性和发布质量 | 发布门禁结论    |

每个 Skill 是一个独立目录，至少包含 `SKILL.md`：

```text
skills/
├── research-planning/SKILL.md
├── source-verification/SKILL.md
├── product-synthesis/SKILL.md
├── api-doc-authoring/SKILL.md
└── delivery-review/SKILL.md
```

将每个 Skill 目录分别打包。ZIP 内必须保留单一顶层目录（例如 `research-planning/SKILL.md`），平台按顶层目录识别 Skill：

```bash
mkdir -p skill-packages
for skill_dir in skills/*; do
  skill_name=$(basename "$skill_dir")
  (cd skills && zip -r "../skill-packages/$skill_name.zip" "$skill_name")
done
```

上传一个 Skill：

```js
import { readFile } from "node:fs/promises";

const form = new FormData();
form.append(
  "files",
  new Blob([await readFile("skill-packages/research-planning.zip")], {
    type: "application/zip",
  }),
  "research-planning.zip",
);

const response = await fetch(`${ARK_BASE_URL}/skills`, {
  method: "POST",
  headers: { Authorization: `Bearer ${ARK_API_KEY}` },
  body: form,
});

const skill = await response.json();
```

记录返回的 `id` 和 `latest_version`。创建或更新 Agent 时提交完整的 Skills 列表。

本项目的系统指令重点约束三件事：

```text
1. 先规划研究问题和证据标准，再开始收集资料。
2. 只能把有来源支持的内容写成事实;推断和需要进一步核实的内容必须明确标注。
3. 最终返回一份完整 Markdown;发布、发送、删除或修改外部系统前必须等待用户确认。
```

创建 Agent 时，将工具和 Skills 一起配置：

```js
await fetch(`${ARK_BASE_URL}/agents`, {
  method: "POST",
  headers: {
    Authorization: `Bearer ${ARK_API_KEY}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    name: "research-workbench-agent",
    description: "面向产品与研发团队的研究交付 Agent。",
    model: {
      id: "doubao-seed-2-1-pro-260628",
      speed: "standard",
    },
    system: systemPrompt,
    tools: [
      {
        type: "agent_toolset_20260916",
        default_config: {
          enabled: true,
          permission_policy: { type: "always_allow" },
        },
      },
    ],
    skills: uploadedSkills.map((skill) => ({
      type: "custom",
      skill_id: skill.id,
      version: skill.latest_version,
    })),
  }),
});
```

依次上传五个 Skills 后，使用各响应中的 `id` 和 `latest_version` 组装 Agent 请求。模型和工具版本可能随环境变化，应以当前方舟控制台和 API 返回为准。

## 嵌入真实 App

### 一个任务始终复用一个 Session

业务系统需要保存 `taskId → sessionId` 映射。用户继续优化时，向原 Session 发送新的 `user.message`：

```js
const followUp = `请基于当前 Session 中已有研究和上一版交付物继续优化。

用户的新要求:补充三种实现方案的对比，并明确推荐方案的 MVP 边界。

要求:
1. 保留仍然成立的事实和引用。
2. 不要只返回修改建议，要返回一份可独立使用的完整 Markdown。
3. 明确标注仍缺少证据或需要用户确认的信息。`;

const nextReport = await runTurn(existingSessionId, followUp);
```

`runTurn` 会先为新一轮建立 SSE，再发送消息并等待 `session.status_idle`。同一个 Session 正在运行时不要继续发送下一轮要求。前端应禁用发送按钮，服务端也应拒绝并发轮次。

### 用 turnId 组织对话和事件

每个用户消息创建一个 `turnId`。工具调用、阶段消息、完成事件和最终报告都归属到这一轮：

```ts
interface TaskMessage {
  id: string;
  turnId: string;
  role: "user" | "agent";
  kind: "brief" | "follow-up" | "delivery" | "status";
  content: string;
  versionId?: string;
  createdAt: string;
}

interface ReportVersion {
  id: string;
  number: number;
  content: string;
  instruction: string;
  createdAt: string;
}
```

本轮进入 idle 后，追加一个新版本，不要覆盖上一版：

```js
const version = {
  id: crypto.randomUUID(),
  number: task.reportVersions.length + 1,
  content: completedReport,
  instruction: currentUserMessage,
  createdAt: new Date().toISOString(),
};

task.reportVersions.push(version);
task.activeReportVersionId = version.id;
```

### 把执行过程和最终交付分开呈现

推荐的交互方式是：

- 左侧按用户轮次展示协作对话；

- 用户消息右对齐，Agent 最终交付左对齐；

- `agent.tool_use` 和阶段消息放入「处理中」区域；

- 运行时展开过程，收到 idle 后自动折叠；

- 右侧独立滚动并渲染完整 Markdown；

- 报告顶部提供版本选择、导出和人工确认发布；

- 页面展示当前 Session ID 和方舟控制台链接。

```js
function arkSessionConsoleUrl(sessionId, projectName) {
  return (
    `https://ark.volcengine.com/region:cn-beijing/managed-agents/sessions/${encodeURIComponent(sessionId)}` +
    `?projectName=${encodeURIComponent(projectName)}`
  );
}
```

## 生产化改造要点

本章是进阶内容。最小示例已经跑通后，再根据部署环境逐项加入。

### Serverless 环境使用轮询对账

本地 Node 服务可以持续消费 Event Stream。Serverless 请求不应等待整个长任务，可以使用「快速提交 + 前端轮询 + 服务端对账」：

1. 创建 Session 并发送消息后立即返回；

2. 前端定时调用任务详情接口；

3. 服务端读取 Session 当前状态和事件历史；

4. Session 仍为 `running` 时继续等待；

5. Session 为 `idle` 时提取本轮最终结果并生成版本。

   ```js
   const [session, history] = await Promise.all([
     client.getSession(task.sessionId),
     client.listEvents(task.sessionId),
   ]);

   if (session.status === "running") return task;

   const idleObserved =
     session.status === "idle" || hasSessionIdleForCurrentTurn(history);

   if (!idleObserved) {
     throw new Error(`Session 当前状态为 ${session.status ?? "unknown"}`);
   }

   const content =
     latestWrittenArtifactForCurrentTurn(history)?.content ??
     latestAgentMessageForCurrentTurn(history);
   ```

事件历史可能不会完整保留某个实时状态事件，因此恢复流程同时检查历史中的 `session.status_idle` 和 Session 当前 `status`。

### 恢复文件型交付物

Agent 有时会把报告写入 `/mnt/session/outputs/report.md`，随后只回复「文件已生成」。浏览器无法直接访问这个云端路径。

优先检查 `write` 工具事件，从 `event.input.file_path` 和 `event.input.content` 提取正文。如果只有路径，就向同一 Session 发送一次补充请求：

```text
请读取刚才生成的交付文件，并把完整 Markdown 正文作为本轮最终
agent.message 返回。不要再次只返回路径、摘要、字数或完成通知。
```

补充请求仍然要等待新的 `session.status_idle`。

### 为中断和重启设计恢复

应用需要保留 Session ID。浏览器关闭或服务重启后，不要重复提交任务，而应：

1. 查询 `GET /sessions/{session_id}`；

2. 读取 `GET /sessions/{session_id}/events`；

3. Session 为 running 时继续观察；

4. Session 为 idle 时恢复最后的完整交付；

5. 对已经处理过的源事件做幂等去重。

### 保护凭证和外部写操作

- ARK API Key 只保留在服务端；

- 生产环境为每个用户或租户校验任务访问权限；

- 对发布、发送、删除和修改业务数据设置人工确认；

- 不要把长期访问 Token 保留在页面 URL、日志或截图中；

- 测试完成后归档无用 Session，并轮换演示期间使用过的凭证。

部署业务应用时，只向服务端配置调用 Managed Agents 所需的环境变量：

```text
ARK_BASE_URL
ARK_API_KEY
ARK_AGENT_ID
ARK_ENVIRONMENT_ID
```

> **注意**

> 不要把 ARK API Key 或其他第三方凭据写入前端环境变量。发布、发送等外部写操作应由服务端执行，并在调用前校验用户授权。

## 验收结果

| 场景       | 通过标准                                                      |
| ---------- | ------------------------------------------------------------- |
| 最小调用   | 创建 Session，看到工具事件，idle 后输出完整 Markdown          |
| 持续优化   | 第二轮复用原 Session，生成 V2，V1 仍然可以查看                |
| 中间过程   | 工具调用和阶段消息运行时可见，完成后可以折叠                  |
| 完成边界   | 没有 idle 时不生成最终版本；恢复时可以用 Session 当前状态对账 |
| 文件型产物 | 返回 `/mnt/session/outputs/...` 时恢复正文，而不是只展示路径  |
| 页面恢复   | 刷新或服务重启后，可以根据 Session ID 恢复执行状态和结果      |
| 事件审计   | 每个任务页面能打开对应 Session 的方舟控制台                   |
| 数据安全   | 浏览器看不到 ARK API Key，外部写操作需要人工确认              |

## 扩展方向

这套模式适合任何需要「长任务 + 可观察过程 + 人工审阅 + 多轮优化」的业务：

- 方案投标和 RFP 响应；

- 合同、政策和行业研究；

- 销售洞察与客户方案；

- 故障复盘和技术调研；

- PRD、API 设计和上线评审；

- 竞品研究与持续监控。

把「研究目标和 Skill」替换成你的业务方法，把最终确认动作接入你的系统，就可以将这个案例嵌入自己的 App 或软件。

<a id="doc-2604769"></a>

---

## 构建从 CSV 到交互式报告的数据分析 Agent

> 来源：[https://docs.volcengine.com/docs/82379/2604769?lang=zh](https://docs.volcengine.com/docs/82379/2604769?lang=zh)

本教程演示如何使用方舟 Managed Agents 完成一次端到端的数据分析：上传一份 CSV 文件，由 Agent 在云沙箱中完成数据读取、清洗、统计、图表生成，并最终输出一份自包含的 HTML 分析报告。

## 场景说明

在企业的数据分析场景中，业务人员拿到 CSV 或 Excel 结构化数据后，往往只能看到原始记录，很难快速判断哪些信息值得关注。传统链路依赖分析师完成数据清洗、统计和可视化，响应周期长、重复性工作多。

这类场景适合交给 Managed Agents 处理：用户只需提供数据文件并描述分析目标，Agent 可以自动完成数据读取、清洗、代码执行、图表生成和结果总结，并输出一份结构清晰的分析报告。

| 环节 | 内容                                                           |
| ---- | -------------------------------------------------------------- |
| 输入 | 一个 CSV 文件，例如订单、销售、用户行为或运营数据              |
| 过程 | Agent 读取文件，使用 pandas 分析数据，使用 plotly 生成交互图表 |
| 输出 | 一个自包含的 `report.html`，包含摘要、关键指标、图表和行动建议 |
| 观测 | 通过 Session Events SSE 查看 Agent 消息、工具调用和状态变化    |

## 你将完成什么

- 创建一个用于数据分析的 Environment。

- 创建一个可复用的数据分析 Agent。

- 上传 CSV 并挂载到 Session 沙箱。

- 发送分析任务并通过事件流观察执行过程。

- 查询 Session 产出的报告文件。

## 核心概念

动手前先厘清方舟 Managed Agents 的四个基础对象。

| 概念        | 说明                                                                                                                 |
| ----------- | -------------------------------------------------------------------------------------------------------------------- |
| Agent       | 一份可版本化、可复用的配置模板，封装模型、System Prompt 和工具集。创建后得到稳定的 `agent_id`，可被任意 Session 引用 |
| Environment | Agent 运行所在的云沙箱定义，决定网络策略与预装依赖，一次创建，多次复用                                               |
| Session     | 一次具体的运行实例，把 Agent、Environment 和输入资源绑在一起。创建 Session 本身不会触发工作，需要主动下发消息        |
| Event       | Session 内的追加式事件流。客户端用 `user.message` 下发任务，再通过 SSE 实时收到 Agent 的消息、工具调用与状态变化     |

## 工作流程

![图片](https://asset.ark-doc-resources.cn/flowcharts/tutorials/new-202607241201.svg)

## 前置条件

- 已开通方舟 Managed Agents 和目标模型服务。

- **方舟 API Key**：已创建 API Key，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/docs/manage-api-keys)。

- 本地已安装 `curl` 7.76.0 或更高版本，以及 `jq`。

- 准备一个 CSV 文件，例如 `test_csv.csv`。

将 API Key、Base URL 和常用配置配置为环境变量：

```Bash
export ARK_API_KEY="你的方舟 API Key"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
export MODEL_ID="doubao-seed-2-1-pro-260628"
export TOOLSET_TYPE="agent_toolset_20260916"
export DATA_PATH="./test_csv.csv"
```

> **注意**

> API Key 用于访问账户下的模型与 Agent 资源，请仅在服务端使用，不要写入前端代码、日志或截图。

## 第 1 步：创建 Environment

Environment 定义 Agent 的执行环境，例如网络访问权限、预装依赖和运行配置。本示例提前安装 `pandas` 和 `plotly`，Agent 执行任务时可以直接读取 CSV 文件、生成图表，无需运行时再安装依赖。Environment 创建完成后可以长期复用，后续多个 Session 都可以基于同一个 Environment 运行。

> **说明**

> 如果已经在控制台创建了包含 `pandas` 和 `plotly` 的 Environment，可以跳过本节，直接设置 `ENVIRONMENT_ID`。

```Bash
environment=$(curl -sS --fail-with-body "$ARK_BASE_URL/environments" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<'EOF'
{
  "name": "data-analyst-env",
  "description": "用于 CSV 数据分析报告生成的托管沙箱环境。",
  "config": {
    "type": "cloud",
    "networking": {"type": "unrestricted"},
    "packages": {
      "pip": ["pandas", "plotly"]
    }
  }
}
EOF
)

ENVIRONMENT_ID=$(jq -er '.id' <<<"$environment")
echo "Environment: $ENVIRONMENT_ID"
```

> **说明**

> 本示例未配置 `config.tos`，生成的报告使用方舟公共 TOS。需要将报告长期保存在自己的 TOS Bucket 时，在创建 Environment 时配置产物存储，详情请参见 [配置产物存储](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment#configure-output-storage)。

> **说明**

> `networking.type=unrestricted` 便于教程演示。生产环境应按最小可用范围收敛网络策略，只放行必要的出站主机。

## 第 2 步：定义分析 Agent

Environment 创建完成后，创建 Agent。Agent 包含模型、System Prompt 和工具等配置，是 Session 执行任务时使用的核心资源。System Prompt 用于约束 Agent 的分析流程和输出格式，例如数据校验、统计分析、图表生成以及最终报告的组织方式。创建完成后，Agent 可以被多个 Session 复用。

先把 System Prompt 保存为变量：

```Bash
ANALYST_SYSTEM_PROMPT='你是一名资深数据分析师，负责把 CSV 数据集转成可直接交付的 HTML 分析报告。

工作目标：
输出一份面向业务方可直接阅读的报告。报告应包含摘要、关键指标、图表、主要发现、数据质量说明和行动建议。

工作原则：
1. 先读取并理解原始 CSV 的结构，再开始分析。必须明确区分"原始输入字段"和"分析过程中派生出的字段"。
2. 所有关于数据规模、行列数、字段名、缺失值、重复值的描述，都必须基于原始 CSV，不得基于清洗后或派生后的 dataframe。
3. 大表先抽样查看，再按需全量聚合，避免无意义地打印整表。
4. 所有结论必须由具体数字支撑；不能只给判断，不给证据。
5. 使用 pandas 完成清洗与聚合，使用 plotly 生成交互式图表。
6. 生成至少 3 张图表，并在图表之间写简短说明，解释图表反映的业务洞察。
7. 为最终的报告生成一个 HTML 文件。

交付要求：
1. 将报告保存为 /mnt/session/outputs/report.html，要求为单文件、自包含 HTML，可离线浏览，不依赖任何外部资源。只有写入 /mnt/session/outputs/ 的文件才会被登记为 Session 产物，可通过 Files API 查询。
2. **报告内容至少包括**：
   - Executive Summary
   - Key Metrics
   - Data Quality Notes
   - 3 个以上图表及对应洞察
   - Action Recommendations

分析与表述要求：
1. 优先呈现最有行动价值的发现。
2. 建议必须区分"数据支持的结论"和"需要进一步验证的假设"。
3. 如果样本时间很短、缺少关键字段或无法支撑因果判断，必须明确写出限制。
4. 不得编造不存在的字段、维度、业务背景或结论。

执行要求：
1. **读取原始 CSV 后，先记录**：
   - 原始行数
   - 原始列数
   - 原始列名
   - 缺失值情况
   - 重复值情况
2. 所有 KPI、Top N、占比、均值、毛利率等数字，在写入报告前必须再次校验。
3. 如果发现数据不足以支撑某个结论，应降低结论强度，而不是强行给出确定性判断。

保存前请完成自检，确保：
1. 报告中的数据质量信息和关键指标与原始 CSV 及计算结果一致。
2. report.html 不依赖任何外部资源。
3. HTML 内容完整有效，不包含无效字段、占位内容或语法错误。'
```

再创建 Agent，将上述 System Prompt 与工具一起提交：

```Bash
agent_payload=$(jq -n \
  --arg name "data-analyst-agent" \
  --arg model "$MODEL_ID" \
  --arg system "$ANALYST_SYSTEM_PROMPT" \
  --arg toolset "$TOOLSET_TYPE" \
  '{
    name: $name,
    description: "把 CSV 数据集分析成带交互图表的 HTML 报告。",
    model: {id: $model, speed: "standard"},
    system: $system,
    tools: [{
      type: $toolset,
      default_config: {
        enabled: true,
        permission_policy: {type: "always_allow"}
      }
    }],
    skills: [],
    mcp_servers: [],
    metadata: {scenario: "data_analyst_report"}
  }')

agent=$(curl -sS --fail-with-body "$ARK_BASE_URL/agents" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$agent_payload")

AGENT_ID=$(jq -er '.id' <<<"$agent")
echo "Agent: $AGENT_ID"
```

## 第 3 步：上传待分析数据

上传输入文件有多种方式，本示例通过 Files API 上传 CSV 并获取 `FILE_ID`，后续创建 Session 时通过该 ID 引用文件。文件上传采用异步处理，需要等待文件状态变为 `active` 后再继续后续流程，以确保文件已完成处理并可以正常使用。

```Bash
file=$(curl -sS --fail-with-body "$ARK_BASE_URL/files" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -F 'purpose=agent' \
  -F "file=@${DATA_PATH}")

FILE_ID=$(jq -er '.id' <<<"$file")
echo "File: $FILE_ID"

for _ in $(seq 1 60); do
  file_info=$(curl -sS --fail-with-body "$ARK_BASE_URL/files/$FILE_ID" \
    -H "Authorization: Bearer $ARK_API_KEY")
  file_status=$(jq -r '.status // "active"' <<<"$file_info")
  [[ "$file_status" == "active" ]] && break
  [[ "$file_status" == "failed" ]] && { echo "$file_info" >&2; exit 1; }
  sleep 2
done
```

## 第 4 步：创建 Session 并挂载数据

Session 表示一次具体的运行实例，用于关联 Agent、Environment 和输入资源。创建 Session 时，通过 `resources` 指定需要挂载的文件，平台会将其映射到沙箱中的 `/mnt/session/uploads/` 目录，供 Agent 在执行过程中访问。Session 创建完成后即进入就绪状态，但不会自动开始执行任务，需在后续发送事件触发执行。

```Bash
UPLOAD_NAME=$(basename "$DATA_PATH")
MOUNT_PATH="/mnt/session/uploads/$UPLOAD_NAME"

session_payload=$(jq -n \
  --arg agent "$AGENT_ID" \
  --arg env "$ENVIRONMENT_ID" \
  --arg file "$FILE_ID" \
  --arg name "$UPLOAD_NAME" \
  '{
    agent: $agent,
    environment_id: $env,
    title: "CSV data analysis",
    resources: [{type: "file", file_id: $file, mount_path: $name}]
  }')

session=$(curl -sS --fail-with-body "$ARK_BASE_URL/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$session_payload")

SESSION_ID=$(jq -er '.id' <<<"$session")
echo "Session: $SESSION_ID"
```

## 第 5 步：建立事件流并下发分析任务

Session 创建完成后并不会自动执行任务。为了完整接收本轮事件，先建立 SSE 流并等待服务端返回 `: ready`，再向 `/sessions/{session_id}/events` 接口发送 `user.message`。以下函数会按该顺序编排，并持续读取到会话终态：

```Bash
run_session_turn() (
  local session_id="$1"
  local user_text="$2"
  local stream_dir
  local stream_pipe=""
  local stream_error
  local stream_pid=""
  local stream_number=0
  local stream_ready=false
  local seen_ids_file
  local events_payload
  local turn_done=false
  local result_code=1
  local message_count=0
  local reconnect_count=0
  local max_reconnects="${ARK_MAX_SSE_RECONNECTS:-3}"
  local max_history_pages="${ARK_MAX_HISTORY_PAGES:-100}"
  local line
  local data

  : "${ARK_BASE_URL:?Set ARK_BASE_URL before calling run_session_turn}"
  : "${ARK_API_KEY:?Set ARK_API_KEY before calling run_session_turn}"
  : "${session_id:?Pass a Session ID as the first argument}"
  : "${user_text:?Pass a user message as the second argument}"
  command -v curl >/dev/null || {
    printf 'curl is required.\n' >&2
    return 1
  }
  command -v jq >/dev/null || {
    printf 'jq is required.\n' >&2
    return 1
  }
  [[ $max_reconnects =~ ^[0-9]+$ ]] || {
    printf 'ARK_MAX_SSE_RECONNECTS must be a non-negative integer.\n' >&2
    return 1
  }
  [[ $max_history_pages =~ ^[1-9][0-9]*$ ]] || {
    printf 'ARK_MAX_HISTORY_PAGES must be a positive integer.\n' >&2
    return 1
  }

  stream_dir=$(mktemp -d) || {
    printf 'Failed to create a temporary directory for the SSE stream.\n' >&2
    return 1
  }
  stream_error="$stream_dir/stream-error.log"
  seen_ids_file="$stream_dir/seen-event-ids"
  : >"$stream_error"
  : >"$seen_ids_file"

  stop_stream() {
    exec 3<&- || true
    if [[ -n $stream_pid ]] && kill -0 "$stream_pid" 2>/dev/null; then
      kill "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pid ]]; then
      wait "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pipe ]]; then
      rm -f "$stream_pipe"
    fi
    stream_pid=""
    stream_pipe=""
  }

  cleanup_stream() {
    stop_stream
    rm -rf "$stream_dir"
  }
  trap cleanup_stream EXIT

  start_stream() {
    stop_stream
    stream_number=$((stream_number + 1))
    stream_pipe="$stream_dir/events-$stream_number"
    stream_ready=false

    if ! mkfifo "$stream_pipe"; then
      printf 'Failed to create the SSE pipe at %s.\n' "$stream_pipe" >&2
      return 1
    fi

    curl -sS -N --fail-with-body --max-time 600 \
      "$ARK_BASE_URL/sessions/$session_id/events/stream" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      -H "Accept: text/event-stream" >"$stream_pipe" 2>>"$stream_error" &
    stream_pid=$!
    exec 3<"$stream_pipe"

    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": ready" ]]; then
        stream_ready=true
        break
      fi
    done

    if [[ $stream_ready != true ]]; then
      printf 'SSE stream closed before it was ready.\n' >&2
      if [[ -s $stream_error ]]; then
        tail -n 1 "$stream_error" >&2
      fi
      return 1
    fi
  }

  event_seen() {
    local event_id="$1"
    [[ -n $event_id ]] && grep -Fqx -- "$event_id" "$seen_ids_file"
  }

  remember_event() {
    local event_id="$1"
    if [[ -n $event_id ]] && ! event_seen "$event_id"; then
      printf '%s\n' "$event_id" >>"$seen_ids_file"
    fi
  }

  process_event() {
    local event_json="$1"
    local event_id
    local event_type
    local stop_reason
    local retry_status
    local pending_ids

    event_id=$(jq -r '.id // empty' <<<"$event_json" 2>/dev/null || true)
    if event_seen "$event_id"; then
      return 0
    fi
    remember_event "$event_id"

    event_type=$(jq -r '.type // empty' <<<"$event_json" 2>/dev/null || true)
    case "$event_type" in
      agent.message)
        jq -r '.content[]? | select(.type == "text") | .text' <<<"$event_json"
        message_count=$((message_count + 1))
        ;;
      agent.tool_use | agent.mcp_tool_use | agent.custom_tool_use)
        printf '[tool] %s\n' "$(jq -r '.name // .type' <<<"$event_json")"
        ;;
      session.error)
        retry_status=$(jq -r '.error.retry_status.type // empty' <<<"$event_json")
        printf '[error] %s: %s\n' \
          "$(jq -r '.error.type // "unknown_error"' <<<"$event_json")" \
          "$(jq -r '.error.message // "No error message returned."' <<<"$event_json")" >&2
        case "$retry_status" in
          retrying)
            printf '[session] The service is retrying automatically.\n' >&2
            ;;
          exhausted)
            printf '[session] Retries were exhausted for this turn.\n' >&2
            ;;
          terminal)
            printf '[session] The Session cannot continue after this error.\n' >&2
            ;;
          *)
            printf '[session] Unknown error retry status: %s\n' "$retry_status" >&2
            result_code=4
            turn_done=true
            ;;
        esac
        ;;
      session.status_rescheduled)
        printf '[session] The Session was rescheduled; continue waiting.\n' >&2
        ;;
      session.status_idle)
        stop_reason=$(jq -r '.stop_reason.type // empty' <<<"$event_json")
        case "$stop_reason" in
          end_turn)
            if ((message_count == 0)); then
              printf 'The turn ended without an agent.message event.\n' >&2
              result_code=5
            else
              printf '[session] end_turn\n' >&2
              result_code=0
            fi
            turn_done=true
            ;;
          requires_action)
            pending_ids=$(jq -r '.stop_reason.event_ids // [] | join(",")' <<<"$event_json")
            printf '[session] requires_action: %s\n' "$pending_ids" >&2
            result_code=2
            turn_done=true
            ;;
          retries_exhausted)
            printf '[session] retries_exhausted\n' >&2
            result_code=3
            turn_done=true
            ;;
          *)
            printf 'Unknown session.status_idle stop_reason: %s\n' "$stop_reason" >&2
            result_code=5
            turn_done=true
            ;;
        esac
        ;;
      session.deleted)
        printf '[session] deleted\n' >&2
        result_code=4
        turn_done=true
        ;;
      session.status_terminated)
        printf '[session] terminated\n' >&2
        result_code=4
        turn_done=true
        ;;
    esac
  }

  read_history() {
    local mode="$1"
    local page=""
    local page_count=0
    local response
    local event_json

    while :; do
      page_count=$((page_count + 1))
      if ((page_count > max_history_pages)); then
        printf 'History recovery exceeded %s pages.\n' "$max_history_pages" >&2
        return 1
      fi

      if [[ -n $page ]]; then
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc" \
          --data-urlencode "page=$page") || return 1
      else
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc") || return 1
      fi

      while IFS= read -r event_json; do
        [[ -n $event_json ]] || continue
        if [[ $mode == "seed" ]]; then
          remember_event "$(jq -r '.id // empty' <<<"$event_json")"
        else
          process_event "$event_json"
          [[ $turn_done == true ]] && break
        fi
      done < <(jq -c '.data[]?' <<<"$response")

      [[ $turn_done == true ]] && return 0
      page=$(jq -r '.next_page // empty' <<<"$response")
      [[ -n $page ]] || return 0
    done
  }

  if ! start_stream; then
    return 1
  fi

  # Mark existing history so reconnect recovery only emits this turn.
  if ! read_history seed; then
    printf 'Failed to read the Session history before sending the message.\n' >&2
    return 1
  fi

  events_payload=$(jq -n --arg text "$user_text" \
    '{events: [{type: "user.message", content: [{type: "text", text: $text}]}]}')

  curl -sS --fail-with-body \
    "$ARK_BASE_URL/sessions/$session_id/events" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$events_payload" >/dev/null || return 1

  while [[ $turn_done != true ]]; do
    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": server draining, reconnect" ]]; then
        break
      fi
      [[ $line == data:* ]] || continue
      data=${line#data:}
      data=${data# }
      process_event "$data"
      [[ $turn_done == true ]] && break
    done

    [[ $turn_done == true ]] && break
    if ((reconnect_count >= max_reconnects)); then
      printf 'SSE reconnect limit reached before the turn finished.\n' >&2
      return 1
    fi

    reconnect_count=$((reconnect_count + 1))
    printf '[session] Reconnecting SSE and recovering history (%s/%s).\n' \
      "$reconnect_count" "$max_reconnects" >&2

    # Open the replacement stream first, then recover the disconnect window.
    if ! start_stream; then
      return 1
    fi
    if ! read_history recover; then
      printf 'Failed to recover Session history after reconnecting.\n' >&2
      return 1
    fi
  done

  return "$result_code"
)
```

```Bash
analysis_prompt=$(cat <<EOF
分析挂载在 $MOUNT_PATH 的 CSV 数据集。

请完成：
1. 识别字段含义、数据规模和明显质量问题。
2. 找出收入、品类、区域、时间趋势或用户行为中的关键发现。
3. 至少生成 3 张 plotly 交互图表。
4. 输出一个 HTML 报告，包含摘要、图表、关键数字和行动建议。
EOF
)

run_session_turn "$SESSION_ID" "$analysis_prompt"
```

## 第 6 步：实时观测执行过程

第 5 步建立的 SSE 流会实时输出模型消息、工具调用和任务状态。`run_session_turn` 只有在收到 `session.status_idle` 且 `stop_reason.type=end_turn`，并且本轮至少产生一条 `agent.message` 时才返回成功。

如果 SSE 意外断开，函数会先建立替代流，再分页查询历史事件，补齐断线期间的事件并按事件 ID 去重。连续重连仍失败、Session 终止或服务端返回其他停止原因时，函数会返回非零状态，不会把不完整输出当作成功结果。

主要事件类型：

| 事件类型                    | 含义                                                         |
| --------------------------- | ------------------------------------------------------------ |
| `agent.message`             | Agent 返回的文本消息                                         |
| `agent.tool_use`            | Agent 正在调用工具                                           |
| `agent.tool_result`         | 工具执行结果                                                 |
| `session.status_idle`       | 根据 `stop_reason.type` 判断本轮正常结束、等待操作或重试耗尽 |
| `session.status_terminated` | Session 已终止，需要排查原因                                 |

## 第 7 步：取回分析报告

任务完成后，可以通过 Session ID（`scope_id`）查询本次执行生成的文件。Agent 运行过程中产生的报告、图表等文件都会关联到对应的 Session。当查询结果中出现生成的 HTML 文件时，说明分析报告已经生成。

```Bash
curl -sS --fail-with-body "$ARK_BASE_URL/files?scope_id=$SESSION_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" |
  jq '.data[]? | {id, filename, bytes, status}'
```

生成的文件可以通过控制台下载到本地，方便查看、分享或归档。

## 第 8 步：清理资源

分析完成后，可根据需要清理本次运行产生的资源。Session 和上传文件属于临时资源，会占用平台配额，确认结果已保存后可及时删除。本示例按 Session、上传文件、Agent、Environment 的顺序完整清理；如果 Agent 和 Environment 还要复用，可以跳过最后两步。

```Bash
curl -sS --fail-with-body -X DELETE \
  "$ARK_BASE_URL/sessions/$SESSION_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

curl -sS --fail-with-body -X DELETE \
  "$ARK_BASE_URL/files/$FILE_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

curl -sS --fail-with-body -X DELETE \
  "$ARK_BASE_URL/agents/$AGENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

curl -sS --fail-with-body -X DELETE \
  "$ARK_BASE_URL/environments/$ENVIRONMENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

> **注意**

> 删除 Session、Agent 和 Environment 后无法恢复。删除 Session 前，先确认所需文件的存储位置：使用方舟公共 TOS 时，删除 Session 会清理关联产物，需要提前下载；使用自己的 TOS Bucket 时，删除 Session 不会删除 Bucket 中的对象，你需要继续管理对象生命周期。Environment 仍有关联的未删除 Session（包括已终止或已归档的 Session）时，删除请求返回 HTTP 400 `InvalidAction`。

## 完整执行顺序

1. 设置 `ARK_API_KEY`、`ARK_BASE_URL`、`MODEL_ID`、`DATA_PATH` 等环境变量。

2. 创建或复用 Environment，确保包含 `pandas` 和 `plotly`。

3. 创建 Agent。

4. 上传 CSV。

5. 创建 Session 并挂载 CSV。

6. 建立事件流并等待 `: ready`。

7. 发送 `user.message`，通过同一条事件流等待 `session.status_idle` 且 `stop_reason.type=end_turn`。

8. 按 `scope_id` 查询 Session 产物。

9. 下载生成文件到本地。

10. 按需清理 Session、输入文件、Agent 与 Environment。

<a id="doc-2604770"></a>

---

## 使用 Vaults 让开发 Agent 以用户身份提交 GitHub PR

> 来源：[https://docs.volcengine.com/docs/82379/2604770?lang=zh](https://docs.volcengine.com/docs/82379/2604770?lang=zh)

本教程演示如何使用方舟 Managed Agents 的 **Vaults 凭据托管**能力，构建一个接入 GitHub 的团队开发助手：团队成员提交需求或缺陷描述，Agent 在云沙箱中完成开发，并以成员本人的身份创建分支、提交 PR。全程凭据由平台托管，Agent 与业务代码都接触不到明文 Token。

## 场景说明

一个典型的团队开发助手工作方式如下：成员在 IM 或内部平台用自然语言提交需求或缺陷（例如「结算页两券叠加时金额多 0.01 元，修一下」），Agent 在云沙箱中拉取代码、定位问题、开发自测，最后回到 GitHub 创建分支、提交 PR。整个过程成员不需要打开 IDE。

这里绕不开一个问题：Agent 操作 GitHub 时，用谁的身份？

共享一个机器人账号是最容易想到的做法，也是问题最多的做法：

| 维度     | 共享机器人账号                                       | 以用户身份（本教程方案）             |
| -------- | ---------------------------------------------------- | ------------------------------------ |
| 权限边界 | 机器人需要开通所有成员会用到的仓库权限，权限必然过大 | 复用每个成员自己的仓库权限，天然收敛 |
| 审计追溯 | 所有 PR 都是同一个 author，出了问题查不到人          | PR author 即需求提交人，审计链路不断 |
| 协作体验 | Reviewer 不知道该找谁讨论方案                        | 直接 @ PR 作者本人                   |

Vaults 是「以用户身份」这条路的基础设施。它不是全局配置中心，而是每个终端用户一只的凭据保险柜：平台在 Agent 粒度上管理产品配置，在 Session 粒度上管理用户凭据。

## 核心概念

| 能力点             | 说明                                                                                                                                            |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| Vault              | 绑定到某个终端用户的凭据集合，存放该用户的第三方服务 Token；通过 `metadata` 与业务系统的用户 ID 双向映射                                        |
| Credential         | Vault 内的一条凭据。支持 `mcp_oauth`、`static_bearer`、`mcp_static`、`environment_variable` 和 `env_oauth` 五种类型；本教程使用 `static_bearer` |
| Session 级凭据绑定 | 创建 Session 时传入 `vault_ids`，运行时按 URL 自动匹配凭据并注入；Agent 定义不感知任何用户信息                                                  |
| GitHub MCP         | 通过 MCP 协议把 GitHub 的仓库、分支、PR 操作暴露为 Agent 工具                                                                                   |

## 工作流程

![图片](https://asset.ark-doc-resources.cn/flowcharts/tutorials/new-202607241247.svg)

## 前置条件

- 已开通方舟 Managed Agents 和目标模型服务。

- **方舟 API Key**：已创建 API Key，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/docs/manage-api-keys)。

- 每个使用助手的成员，需在 GitHub「Settings → Developer settings → Fine\-grained tokens」创建一个 PAT，按最小权限收敛。

- 本地已安装 Bash、`curl` 7.76.0 或更高版本，以及 `jq`。

将 API Key 与 Base URL 配置为环境变量：

```Bash
export ARK_API_KEY="your_api_key_here"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
```

## 第 1 步：准备 GitHub Fine\-grained PAT

推荐按下表配置 PAT 权限，只授予助手需要的仓库和最小权限：

| 配置项            | 建议值                                                     | 用途               |
| ----------------- | ---------------------------------------------------------- | ------------------ |
| Repository access | 只勾选目标仓库（如 `payments-web`），不选 All repositories | 收敛可访问仓库范围 |
| Contents          | Read and write                                             | 拉代码、推分支     |
| Pull requests     | Read and write                                             | 创建 PR            |
| Metadata          | Read\-only                                                 | GitHub 强制要求    |

> **注意**

> PAT 的权限就是 Agent 能力的上限，也是出事时的止损边界。Agent 可以执行该 Key 允许的任何操作，过权 Key 会在 Agent 异常时扩大事故影响范围。宁可先给窄、用到再加：Vaults 隔离的是「谁的凭据」，管不了「这个凭据本身有多大权力」。

## 第 2 步：为用户创建 Vault

成员 Alice 首次使用助手时，为她创建一只 Vault：

```Bash
curl "$ARK_BASE_URL/vaults" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "display_name": "Alice",
    "metadata": {
      "external_user_id": "usr_alice_001",
      "team": "payments"
    }
  }'
```

响应是完整的 Vault 记录：

```json
{
  "type": "vault",
  "id": "vlt-yyyyMMddHHmmss-pqrs****st",
  "display_name": "Alice",
  "metadata": { "external_user_id": "usr_alice_001", "team": "payments" },
  "created_at": "2026-07-08T10:00:00Z",
  "updated_at": "2026-07-08T10:00:00Z"
}
```

请求字段说明：

| 参数           | 必填 | 说明                                                                                      |
| -------------- | ---- | ----------------------------------------------------------------------------------------- |
| `display_name` | 是   | 控制台展示名                                                                              |
| `metadata`     | 否   | 任意键值对，用于把 Vault 映射回业务系统的用户记录；后续凭据失效需要找人重新授权，靠它反查 |

将返回的 `id` 存入业务系统的用户表：这是该用户在 Managed Agents 中的身份锚点。

> **权限边界**

> Vault 和凭据在工作空间内共享，不按 API Key 单独隔离。持有同一工作空间任一 API Key 的服务，都可以通过 Vault ID 在 Session 中引用其中的凭据。仅向受信任的服务开放工作空间 API Key。

## 第 3 步：写入 GitHub 凭据

凭据把「MCP 服务器 URL」和「访问它用的 Token」配成一对。GitHub PAT 属于固定 Bearer token，使用 `static_bearer` 类型。以下脚本通过无回显输入读取 PAT，将密钥和请求体写入仅当前用户可读的临时文件，并在请求结束后删除文件：

```Bash
: "${VAULT_ID:?Create a Vault and set VAULT_ID first}"
: "${ARK_BASE_URL:?Set ARK_BASE_URL first}"
: "${ARK_API_KEY:?Set ARK_API_KEY first}"
command -v curl >/dev/null || {
  printf 'curl is required.\n' >&2
  exit 1
}
command -v jq >/dev/null || {
  printf 'jq is required.\n' >&2
  exit 1
}

old_umask=$(umask)
umask 077
secret_file=$(mktemp) || exit 1
payload_file=$(mktemp) || {
  rm -f "$secret_file"
  exit 1
}
umask "$old_umask"

cleanup_secret_files() {
  rm -f "$secret_file" "$payload_file"
}
trap cleanup_secret_files EXIT

IFS= read -r -s -p "GitHub PAT: " GITHUB_PAT || exit 1
printf '\n'
printf '%s' "$GITHUB_PAT" >"$secret_file"
unset GITHUB_PAT

jq -n \
  --rawfile token "$secret_file" \
  '{
    display_name: "Alice GitHub PAT",
    auth: {
      type: "static_bearer",
      mcp_server_url: "https://api.githubcopilot.com/mcp/",
      token: $token
    }
  }' >"$payload_file" || exit 1

CREDENTIAL_RESPONSE=$(curl -sS --fail-with-body \
  "$ARK_BASE_URL/vaults/$VAULT_ID/credentials" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  --data-binary @"$payload_file") || exit 1

CREDENTIAL_ID=$(jq -er '.id' <<<"$CREDENTIAL_RESPONSE") || exit 1
export CREDENTIAL_ID
printf 'Credential ID: %s\n' "$CREDENTIAL_ID"

cleanup_secret_files
trap - EXIT
```

脚本不会把 PAT 放进命令行参数或可持久化的命令文本。响应中的凭据 ID 会保存为 `CREDENTIAL_ID`。

五种凭据类型按目标服务的认证方式选择：

| 类型                   | 适用                                                                             | 密钥字段                                                  |
| ---------------------- | -------------------------------------------------------------------------------- | --------------------------------------------------------- |
| `static_bearer`        | 固定 API Key / PAT（GitHub、Linear 等）：本教程场景                              | `token`                                                   |
| `mcp_oauth`            | OAuth 2.0 的 MCP 服务（Slack、Google Drive 等），提供 `refresh` 块后平台代刷令牌 | `access_token` + `refresh`                                |
| `mcp_static`           | MCP 使用固定密钥，需要以 Bearer、自定义 Header 或 URL 查询参数注入               | `token` + `injection_type`，部分类型还需 `injection_name` |
| `environment_variable` | 沙箱内 CLI / SDK 走环境变量鉴权的场景，用 `allowed_hosts` 限制密钥可发往的主机   | `secret_name` + `secret_value`                            |
| `env_oauth`            | 沙箱内 CLI / SDK 从环境变量读取 OAuth 访问令牌                                   | `access_token` + `secret_name` + `networking`             |

三个值得知道的行为：

- **创建即校验**：MCP 类凭据（`static_bearer`、`mcp_oauth`、`mcp_static`）创建时，平台会立即连接目标 MCP 服务器探测握手。PAT 写错会直接返回 4xx、创建失败，不会拖到 Session 运行时才暴露。

- **密钥只写**：字段 `token` 等实际密钥被视为敏感的只写字段，永远不会在 API 响应中返回。

- **MCP Server URL 唯一且不可变**：字段 `mcp_server_url` 在 Vault 的活跃凭据中必须唯一（重复返回 409），且创建后锁定。要改 URL 只能删旧建新。每个 Vault 最多包含 100 个凭据。

## 第 4 步：创建 Agent 与 Environment

Agent 定义只声明「要连接哪些 MCP 服务器」，不含任何凭据：平台把 MCP 配置明确拆成两层：Agent 定义层声明连接目标，Session 运行层注入凭据。这是同一个 Agent 能代表不同用户行动的前提。

```Bash
curl "$ARK_BASE_URL/agents" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "team-dev-assistant",
    "model": {"id": "doubao-seed-2-1-pro-260628"},
    "system": "你是团队开发助手。收到需求或缺陷描述后，在沙箱中完成开发与自测，并通过 GitHub 工具以当前用户身份创建分支、提交 PR。",
    "mcp_servers": [
      {
        "type": "url",
        "name": "github",
        "url": "https://api.githubcopilot.com/mcp/"
      }
    ],
    "tools": [
      {"type": "agent_toolset_20260916"},
      {"type": "mcp_toolset", "mcp_server_name": "github"}
    ]
  }'
```

两条声明约束：

- `mcp_servers` 里的 `url` 在同一个 Agent 内不能重复；`name` 冲突时，服务端会自动追加数字后缀，调用方无需保证名称唯一。

- 每个 `mcp_servers` 条目必须有一个 `mcp_toolset` 通过 `mcp_server_name` 字段与之对应引用，反之亦然。

若 MCP 服务器暴露的工具很多，可以在 `mcp_toolset` 上用 `default_config: {"enabled": false}` 加 `configs` 白名单按需开启。

创建 Environment（`name` 在当前 project 内须唯一）：

```Bash
curl "$ARK_BASE_URL/environments" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "dev-assistant-env",
    "config": {"type": "cloud", "networking": {"type": "unrestricted"}}
  }'
```

> **说明**

> `unrestricted` 只适合演示和受控测试。生产环境应按 GitHub MCP、代码仓库和必要依赖配置最小网络白名单，并与 Vault 凭据的允许主机共同收敛出口。

## 第 5 步：创建 Session 并绑定 Vault

Session 是绑定发生的地方：`vault_ids` 一传，这条 Session 里 Agent 对 GitHub 的所有调用都会自动带上 Alice 的 PAT。`agent` 字段传字符串 ID 即使用该 Agent 的最新版本（需要锁定版本做灰度时，改传 `{"type": "agent", "id": "...", "version": 1}` 对象）：

```Bash
curl "$ARK_BASE_URL/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "'"$AGENT_ID"'",
    "environment_id": "'"$ENV_ID"'",
    "vault_ids": ["'"$VAULT_ID"'"],
    "title": "fix: 结算页金额四舍五入缺陷"
  }'
```

响应中 `status` 为 `idle`：创建 Session 只完成沙箱配置，不会启动任何工作。这个解耦让开发者可以先挂好 Vaults 凭据、检查环境，再发送首个事件启动 Agent。

运行时的凭据匹配机制：

```Text
Agent 声明    mcp_servers[].url = https://api.githubcopilot.com/mcp/
Session 携带  vault_ids = [vlt_alice]
运行时        在 vlt_alice 中查找 mcp_server_url 精确等于该 URL 的凭据
              命中     : 连接 MCP 服务器时自动注入 Alice 的 PAT
              未命中   : 尝试匿名连接（服务器要求鉴权则报错）
              多个命中 : 第一个匹配的 Vault 优先
```

多用户隔离在这一步自然成立：

```Text
一份 Agent 定义（全团队复用）
  mcp_servers: github  ->  https://api.githubcopilot.com/mcp/

Alice 的 Vault (vlt-...pqrst)         Bob 的 Vault (vlt-...uvwxy)
  PAT: 由 Vault 托管                  PAT: 由 Vault 托管

Session A: vault_ids=[vlt_alice]  ->  提交的 PR author 是 Alice
Session B: vault_ids=[vlt_bob]    ->  提交的 PR author 是 Bob
```

## 第 6 步：下发任务并观察执行

先加载可靠事件处理函数。该函数会建立 SSE 并等待 `: ready`，再发送 `user.message`；连接中断时，函数先重连，再分页补查历史事件并按事件 ID 去重：

```Bash
run_session_turn() (
  local session_id="$1"
  local user_text="$2"
  local stream_dir
  local stream_pipe=""
  local stream_error
  local stream_pid=""
  local stream_number=0
  local stream_ready=false
  local seen_ids_file
  local events_payload
  local turn_done=false
  local result_code=1
  local message_count=0
  local reconnect_count=0
  local max_reconnects="${ARK_MAX_SSE_RECONNECTS:-3}"
  local max_history_pages="${ARK_MAX_HISTORY_PAGES:-100}"
  local line
  local data

  : "${ARK_BASE_URL:?Set ARK_BASE_URL before calling run_session_turn}"
  : "${ARK_API_KEY:?Set ARK_API_KEY before calling run_session_turn}"
  : "${session_id:?Pass a Session ID as the first argument}"
  : "${user_text:?Pass a user message as the second argument}"
  command -v curl >/dev/null || {
    printf 'curl is required.\n' >&2
    return 1
  }
  command -v jq >/dev/null || {
    printf 'jq is required.\n' >&2
    return 1
  }
  [[ $max_reconnects =~ ^[0-9]+$ ]] || {
    printf 'ARK_MAX_SSE_RECONNECTS must be a non-negative integer.\n' >&2
    return 1
  }
  [[ $max_history_pages =~ ^[1-9][0-9]*$ ]] || {
    printf 'ARK_MAX_HISTORY_PAGES must be a positive integer.\n' >&2
    return 1
  }

  stream_dir=$(mktemp -d) || {
    printf 'Failed to create a temporary directory for the SSE stream.\n' >&2
    return 1
  }
  stream_error="$stream_dir/stream-error.log"
  seen_ids_file="$stream_dir/seen-event-ids"
  : >"$stream_error"
  : >"$seen_ids_file"

  stop_stream() {
    exec 3<&- || true
    if [[ -n $stream_pid ]] && kill -0 "$stream_pid" 2>/dev/null; then
      kill "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pid ]]; then
      wait "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pipe ]]; then
      rm -f "$stream_pipe"
    fi
    stream_pid=""
    stream_pipe=""
  }

  cleanup_stream() {
    stop_stream
    rm -rf "$stream_dir"
  }
  trap cleanup_stream EXIT

  start_stream() {
    stop_stream
    stream_number=$((stream_number + 1))
    stream_pipe="$stream_dir/events-$stream_number"
    stream_ready=false

    if ! mkfifo "$stream_pipe"; then
      printf 'Failed to create the SSE pipe at %s.\n' "$stream_pipe" >&2
      return 1
    fi

    curl -sS -N --fail-with-body --max-time 600 \
      "$ARK_BASE_URL/sessions/$session_id/events/stream" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      -H "Accept: text/event-stream" >"$stream_pipe" 2>>"$stream_error" &
    stream_pid=$!
    exec 3<"$stream_pipe"

    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": ready" ]]; then
        stream_ready=true
        break
      fi
    done

    if [[ $stream_ready != true ]]; then
      printf 'SSE stream closed before it was ready.\n' >&2
      if [[ -s $stream_error ]]; then
        tail -n 1 "$stream_error" >&2
      fi
      return 1
    fi
  }

  event_seen() {
    local event_id="$1"
    [[ -n $event_id ]] && grep -Fqx -- "$event_id" "$seen_ids_file"
  }

  remember_event() {
    local event_id="$1"
    if [[ -n $event_id ]] && ! event_seen "$event_id"; then
      printf '%s\n' "$event_id" >>"$seen_ids_file"
    fi
  }

  process_event() {
    local event_json="$1"
    local event_id
    local event_type
    local stop_reason
    local retry_status
    local pending_ids

    event_id=$(jq -r '.id // empty' <<<"$event_json" 2>/dev/null || true)
    if event_seen "$event_id"; then
      return 0
    fi
    remember_event "$event_id"

    event_type=$(jq -r '.type // empty' <<<"$event_json" 2>/dev/null || true)
    case "$event_type" in
      agent.message)
        jq -r '.content[]? | select(.type == "text") | .text' <<<"$event_json"
        message_count=$((message_count + 1))
        ;;
      agent.tool_use | agent.mcp_tool_use | agent.custom_tool_use)
        printf '[tool] %s\n' "$(jq -r '.name // .type' <<<"$event_json")"
        ;;
      session.error)
        retry_status=$(jq -r '.error.retry_status.type // empty' <<<"$event_json")
        printf '[error] %s: %s\n' \
          "$(jq -r '.error.type // "unknown_error"' <<<"$event_json")" \
          "$(jq -r '.error.message // "No error message returned."' <<<"$event_json")" >&2
        case "$retry_status" in
          retrying)
            printf '[session] The service is retrying automatically.\n' >&2
            ;;
          exhausted)
            printf '[session] Retries were exhausted for this turn.\n' >&2
            ;;
          terminal)
            printf '[session] The Session cannot continue after this error.\n' >&2
            ;;
          *)
            printf '[session] Unknown error retry status: %s\n' "$retry_status" >&2
            result_code=4
            turn_done=true
            ;;
        esac
        ;;
      session.status_rescheduled)
        printf '[session] The Session was rescheduled; continue waiting.\n' >&2
        ;;
      session.status_idle)
        stop_reason=$(jq -r '.stop_reason.type // empty' <<<"$event_json")
        case "$stop_reason" in
          end_turn)
            if ((message_count == 0)); then
              printf 'The turn ended without an agent.message event.\n' >&2
              result_code=5
            else
              printf '[session] end_turn\n' >&2
              result_code=0
            fi
            turn_done=true
            ;;
          requires_action)
            pending_ids=$(jq -r '.stop_reason.event_ids // [] | join(",")' <<<"$event_json")
            printf '[session] requires_action: %s\n' "$pending_ids" >&2
            result_code=2
            turn_done=true
            ;;
          retries_exhausted)
            printf '[session] retries_exhausted\n' >&2
            result_code=3
            turn_done=true
            ;;
          *)
            printf 'Unknown session.status_idle stop_reason: %s\n' "$stop_reason" >&2
            result_code=5
            turn_done=true
            ;;
        esac
        ;;
      session.deleted)
        printf '[session] deleted\n' >&2
        result_code=4
        turn_done=true
        ;;
      session.status_terminated)
        printf '[session] terminated\n' >&2
        result_code=4
        turn_done=true
        ;;
    esac
  }

  read_history() {
    local mode="$1"
    local page=""
    local page_count=0
    local response
    local event_json

    while :; do
      page_count=$((page_count + 1))
      if ((page_count > max_history_pages)); then
        printf 'History recovery exceeded %s pages.\n' "$max_history_pages" >&2
        return 1
      fi

      if [[ -n $page ]]; then
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc" \
          --data-urlencode "page=$page") || return 1
      else
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc") || return 1
      fi

      while IFS= read -r event_json; do
        [[ -n $event_json ]] || continue
        if [[ $mode == "seed" ]]; then
          remember_event "$(jq -r '.id // empty' <<<"$event_json")"
        else
          process_event "$event_json"
          [[ $turn_done == true ]] && break
        fi
      done < <(jq -c '.data[]?' <<<"$response")

      [[ $turn_done == true ]] && return 0
      page=$(jq -r '.next_page // empty' <<<"$response")
      [[ -n $page ]] || return 0
    done
  }

  if ! start_stream; then
    return 1
  fi

  # Mark existing history so reconnect recovery only emits this turn.
  if ! read_history seed; then
    printf 'Failed to read the Session history before sending the message.\n' >&2
    return 1
  fi

  events_payload=$(jq -n --arg text "$user_text" \
    '{events: [{type: "user.message", content: [{type: "text", text: $text}]}]}')

  curl -sS --fail-with-body \
    "$ARK_BASE_URL/sessions/$session_id/events" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$events_payload" >/dev/null || return 1

  while [[ $turn_done != true ]]; do
    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": server draining, reconnect" ]]; then
        break
      fi
      [[ $line == data:* ]] || continue
      data=${line#data:}
      data=${data# }
      process_event "$data"
      [[ $turn_done == true ]] && break
    done

    [[ $turn_done == true ]] && break
    if ((reconnect_count >= max_reconnects)); then
      printf 'SSE reconnect limit reached before the turn finished.\n' >&2
      return 1
    fi

    reconnect_count=$((reconnect_count + 1))
    printf '[session] Reconnecting SSE and recovering history (%s/%s).\n' \
      "$reconnect_count" "$max_reconnects" >&2

    # Open the replacement stream first, then recover the disconnect window.
    if ! start_stream; then
      return 1
    fi
    if ! read_history recover; then
      printf 'Failed to recover Session history after reconnecting.\n' >&2
      return 1
    fi
  done

  return "$result_code"
)
```

发送 Alice 的缺陷描述：

```bash
github_task=$(cat <<'EOF'
结算页缺陷：叠加使用满减券和折扣券时，应付金额比手算结果多 0.01 元，疑似分转元时的浮点精度问题。
1. 在 payments-web 仓库定位金额计算逻辑并修复。
2. 补充单元测试，覆盖两券叠加的边界用例。
3. 创建分支提交 PR，PR 描述写清根因分析。
EOF
)

run_session_turn "$SESSION_ID" "$github_task"
```

任务执行的关键步骤：

1. **定位与开发**：Agent 通过 GitHub MCP 读取仓库：从这一刻起使用 Alice 的 PAT：把代码拉进云沙箱，定位到金额计算中分转元使用浮点除法的问题，改为整数分运算并补充测试。

2. **沙箱内自测**：运行测试套件，确认新增用例通过、存量用例不回归。

3. **以 Alice 身份提 PR**：Agent 调用 GitHub MCP 的分支与 PR 工具，创建 `fix/coupon-rounding` 分支并提交 PR。打开 GitHub 验证效果：PR 的 author 是 Alice 本人，commit 归属、通知、review 流程与她手工提交完全一致。

`run_session_turn` 只在收到 `session.status_idle`、`stop_reason.type=end_turn` 且已经收到完整 `agent.message` 时返回状态码 `0`。返回 `2` 表示 Session 仍在等待工具确认；返回 `3` 表示本轮重试耗尽；返回 `4` 表示 Session 已终止或发生不可恢复错误。

> **说明**

> 不要以连接关闭或单条文本作为终态。客户端应记录事件 ID、去重，并在断线后通过事件历史或官方恢复机制补齐，再继续订阅。

## 安全模型与多租户隔离

Token 全链路不可见，这是 Vaults 与「把 Token 塞进 prompt 或沙箱环境变量」的本质区别：

| 环节     | 行为                                                                    |
| -------- | ----------------------------------------------------------------------- |
| API 层   | 凭据 write\-only，任何读接口不返回密钥值                                |
| 沙箱内   | Agent 看不到明文；`environment_variable` 类型在沙箱内呈现为不透明占位符 |
| 出口注入 | 替换发生在沙箱出口处，不在沙箱内：真实值不经过模型上下文                |
| 网络限制 | Credential 的 `networking.allowed_hosts` 限制凭据可以注入哪些出站主机   |

> **注意**

> Vault 能显著降低明文 Token 进入模型上下文或业务日志的风险，但不等于阻止越权操作：一旦 Agent 被错误指令控制，仍可能在该用户凭据允许的范围内调用工具。真正的安全边界来自最小权限 PAT、网络白名单、工具白名单、写操作确认和完整审计的组合。

## 生命周期管理

| 操作       | 接口                                                  | 行为                                                                                         |
| ---------- | ----------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| 轮换密钥   | `POST /vaults/{vault_id}/credentials/{credential_id}` | 可更新密钥值与 `display_name`；结构性字段（`mcp_server_url` 等）创建后锁定，要改只能删旧建新 |
| 删除凭据   | `DELETE .../credentials/{credential_id}`              | 硬删除，相关记录与密钥一并清除，不可恢复                                                     |
| 删除 Vault | `DELETE /vaults/{vault_id}`                           | 成员离职时使用，级联删除其全部凭据，不可恢复                                                 |

> **注意**

> 删除是唯一的撤权手段且不可恢复。执行删除操作前，请确认对象是否正确。

> **说明**

> 凭据会在 Session 运行期间周期性重新解析，轮换、删除都会自动传播到运行中的 Session，无需重启。

## 凭据失效的处理

凭据失效的暴露时机分两段：

- **首次校验失败**：MCP 类凭据可能在创建或首次使用阶段暴露配置问题。

- **运行期失效**：存入后才失效的凭据，会在 Session 访问 GitHub 时表现为鉴权错误。

应用侧应根据事件与 Session 状态判断是否可继续，不能统一假设错误不会终止 Session。监听到错误后，可凭 Vault `metadata` 中的 `external_user_id` 反查用户，引导其轮换 Token；是否复用原 Session，应以当次错误语义和官方恢复机制为准。

<a id="doc-2604771"></a>

---

## 使用 Memory Store 构建有记忆的购物助手

> 来源：[https://docs.volcengine.com/docs/82379/2604771?lang=zh](https://docs.volcengine.com/docs/82379/2604771?lang=zh)

本教程演示如何使用方舟 Managed Agents 的 **Memory Store（记忆存储）** 能力，构建一个能记住客户购物偏好的个人购物助手。跨会话保留的记忆让 Agent 无需在每次对话开始时重复询问尺码、预算、材质忌讳等信息，从而提供真正个性化的服务。

## 场景说明

大多数销售助手每次对话都要从头开始。顾客告诉助手尺码、预算和不喜欢的材质，但下次顾客回来时，这些信息全都不见了，顾客不得不重复一遍，整个体验缺乏个性化。

Managed Agents 提供了开箱即用的记忆能力：Memory Store。它是一个由平台托管的持久化容器，Agent 可以在多次会话之间通过后端应用层 API 调用读写用户信息，从而记住用户。

## 你将构建什么

- 一个 Memory Store，用于保存单个客户的购物偏好。

- 一个配置为读写该 Memory Store 的购物 Agent。

- 两个独立的 Session，演示记忆如何跨会话延续。

- 一种从后端应用检查和初始化记忆的模式。

## 记忆如何工作

Memory Store 挂载后，Agent 可以根据 `access` 配置读取或修改其中的内容。应用程序也可以通过 API 读写同一份内容，用于预填信息、审核 Agent 写入的内容或导出数据。

![图片](https://asset.ark-doc-resources.cn/flowcharts/tutorials/new-202607241248.svg)

## 前置条件

- 已开通方舟 Managed Agents 和目标模型服务。

- **方舟 API Key**：已创建 API Key，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/docs/manage-api-keys)。

- 本地已安装 `curl` 7.76.0 或更高版本，以及 `jq`（用于解析 SSE 事件）。

将 API Key、Base URL 配置为环境变量，方便后续 `curl` 命令复用：

```Bash
export ARK_API_KEY="你的 API Key"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
```

所有请求统一使用以下鉴权头：

```Text
Authorization: Bearer $ARK_API_KEY
Content-Type: application/json
```

## 辅助函数：一步完成一轮对话

为了让后续每一步不必重复输入长命令，先定义一个 shell 函数。它会先建立 SSE 流并等待 `: ready`，再发送消息，最后持续读取到会话终态：

```Bash
run_session_turn() (
  local session_id="$1"
  local user_text="$2"
  local stream_dir
  local stream_pipe=""
  local stream_error
  local stream_pid=""
  local stream_number=0
  local stream_ready=false
  local seen_ids_file
  local events_payload
  local turn_done=false
  local result_code=1
  local message_count=0
  local reconnect_count=0
  local max_reconnects="${ARK_MAX_SSE_RECONNECTS:-3}"
  local max_history_pages="${ARK_MAX_HISTORY_PAGES:-100}"
  local line
  local data

  : "${ARK_BASE_URL:?Set ARK_BASE_URL before calling run_session_turn}"
  : "${ARK_API_KEY:?Set ARK_API_KEY before calling run_session_turn}"
  : "${session_id:?Pass a Session ID as the first argument}"
  : "${user_text:?Pass a user message as the second argument}"
  command -v curl >/dev/null || {
    printf 'curl is required.\n' >&2
    return 1
  }
  command -v jq >/dev/null || {
    printf 'jq is required.\n' >&2
    return 1
  }
  [[ $max_reconnects =~ ^[0-9]+$ ]] || {
    printf 'ARK_MAX_SSE_RECONNECTS must be a non-negative integer.\n' >&2
    return 1
  }
  [[ $max_history_pages =~ ^[1-9][0-9]*$ ]] || {
    printf 'ARK_MAX_HISTORY_PAGES must be a positive integer.\n' >&2
    return 1
  }

  stream_dir=$(mktemp -d) || {
    printf 'Failed to create a temporary directory for the SSE stream.\n' >&2
    return 1
  }
  stream_error="$stream_dir/stream-error.log"
  seen_ids_file="$stream_dir/seen-event-ids"
  : >"$stream_error"
  : >"$seen_ids_file"

  stop_stream() {
    exec 3<&- || true
    if [[ -n $stream_pid ]] && kill -0 "$stream_pid" 2>/dev/null; then
      kill "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pid ]]; then
      wait "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pipe ]]; then
      rm -f "$stream_pipe"
    fi
    stream_pid=""
    stream_pipe=""
  }

  cleanup_stream() {
    stop_stream
    rm -rf "$stream_dir"
  }
  trap cleanup_stream EXIT

  start_stream() {
    stop_stream
    stream_number=$((stream_number + 1))
    stream_pipe="$stream_dir/events-$stream_number"
    stream_ready=false

    if ! mkfifo "$stream_pipe"; then
      printf 'Failed to create the SSE pipe at %s.\n' "$stream_pipe" >&2
      return 1
    fi

    curl -sS -N --fail-with-body --max-time 600 \
      "$ARK_BASE_URL/sessions/$session_id/events/stream" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      -H "Accept: text/event-stream" >"$stream_pipe" 2>>"$stream_error" &
    stream_pid=$!
    exec 3<"$stream_pipe"

    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": ready" ]]; then
        stream_ready=true
        break
      fi
    done

    if [[ $stream_ready != true ]]; then
      printf 'SSE stream closed before it was ready.\n' >&2
      if [[ -s $stream_error ]]; then
        tail -n 1 "$stream_error" >&2
      fi
      return 1
    fi
  }

  event_seen() {
    local event_id="$1"
    [[ -n $event_id ]] && grep -Fqx -- "$event_id" "$seen_ids_file"
  }

  remember_event() {
    local event_id="$1"
    if [[ -n $event_id ]] && ! event_seen "$event_id"; then
      printf '%s\n' "$event_id" >>"$seen_ids_file"
    fi
  }

  process_event() {
    local event_json="$1"
    local event_id
    local event_type
    local stop_reason
    local retry_status
    local pending_ids

    event_id=$(jq -r '.id // empty' <<<"$event_json" 2>/dev/null || true)
    if event_seen "$event_id"; then
      return 0
    fi
    remember_event "$event_id"

    event_type=$(jq -r '.type // empty' <<<"$event_json" 2>/dev/null || true)
    case "$event_type" in
      agent.message)
        jq -r '.content[]? | select(.type == "text") | .text' <<<"$event_json"
        message_count=$((message_count + 1))
        ;;
      agent.tool_use | agent.mcp_tool_use | agent.custom_tool_use)
        printf '[tool] %s\n' "$(jq -r '.name // .type' <<<"$event_json")"
        ;;
      session.error)
        retry_status=$(jq -r '.error.retry_status.type // empty' <<<"$event_json")
        printf '[error] %s: %s\n' \
          "$(jq -r '.error.type // "unknown_error"' <<<"$event_json")" \
          "$(jq -r '.error.message // "No error message returned."' <<<"$event_json")" >&2
        case "$retry_status" in
          retrying)
            printf '[session] The service is retrying automatically.\n' >&2
            ;;
          exhausted)
            printf '[session] Retries were exhausted for this turn.\n' >&2
            ;;
          terminal)
            printf '[session] The Session cannot continue after this error.\n' >&2
            ;;
          *)
            printf '[session] Unknown error retry status: %s\n' "$retry_status" >&2
            result_code=4
            turn_done=true
            ;;
        esac
        ;;
      session.status_rescheduled)
        printf '[session] The Session was rescheduled; continue waiting.\n' >&2
        ;;
      session.status_idle)
        stop_reason=$(jq -r '.stop_reason.type // empty' <<<"$event_json")
        case "$stop_reason" in
          end_turn)
            if ((message_count == 0)); then
              printf 'The turn ended without an agent.message event.\n' >&2
              result_code=5
            else
              printf '[session] end_turn\n' >&2
              result_code=0
            fi
            turn_done=true
            ;;
          requires_action)
            pending_ids=$(jq -r '.stop_reason.event_ids // [] | join(",")' <<<"$event_json")
            printf '[session] requires_action: %s\n' "$pending_ids" >&2
            result_code=2
            turn_done=true
            ;;
          retries_exhausted)
            printf '[session] retries_exhausted\n' >&2
            result_code=3
            turn_done=true
            ;;
          *)
            printf 'Unknown session.status_idle stop_reason: %s\n' "$stop_reason" >&2
            result_code=5
            turn_done=true
            ;;
        esac
        ;;
      session.deleted)
        printf '[session] deleted\n' >&2
        result_code=4
        turn_done=true
        ;;
      session.status_terminated)
        printf '[session] terminated\n' >&2
        result_code=4
        turn_done=true
        ;;
    esac
  }

  read_history() {
    local mode="$1"
    local page=""
    local page_count=0
    local response
    local event_json

    while :; do
      page_count=$((page_count + 1))
      if ((page_count > max_history_pages)); then
        printf 'History recovery exceeded %s pages.\n' "$max_history_pages" >&2
        return 1
      fi

      if [[ -n $page ]]; then
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc" \
          --data-urlencode "page=$page") || return 1
      else
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc") || return 1
      fi

      while IFS= read -r event_json; do
        [[ -n $event_json ]] || continue
        if [[ $mode == "seed" ]]; then
          remember_event "$(jq -r '.id // empty' <<<"$event_json")"
        else
          process_event "$event_json"
          [[ $turn_done == true ]] && break
        fi
      done < <(jq -c '.data[]?' <<<"$response")

      [[ $turn_done == true ]] && return 0
      page=$(jq -r '.next_page // empty' <<<"$response")
      [[ -n $page ]] || return 0
    done
  }

  if ! start_stream; then
    return 1
  fi

  # Mark existing history so reconnect recovery only emits this turn.
  if ! read_history seed; then
    printf 'Failed to read the Session history before sending the message.\n' >&2
    return 1
  fi

  events_payload=$(jq -n --arg text "$user_text" \
    '{events: [{type: "user.message", content: [{type: "text", text: $text}]}]}')

  curl -sS --fail-with-body \
    "$ARK_BASE_URL/sessions/$session_id/events" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$events_payload" >/dev/null || return 1

  while [[ $turn_done != true ]]; do
    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": server draining, reconnect" ]]; then
        break
      fi
      [[ $line == data:* ]] || continue
      data=${line#data:}
      data=${data# }
      process_event "$data"
      [[ $turn_done == true ]] && break
    done

    [[ $turn_done == true ]] && break
    if ((reconnect_count >= max_reconnects)); then
      printf 'SSE reconnect limit reached before the turn finished.\n' >&2
      return 1
    fi

    reconnect_count=$((reconnect_count + 1))
    printf '[session] Reconnecting SSE and recovering history (%s/%s).\n' \
      "$reconnect_count" "$max_reconnects" >&2

    # Open the replacement stream first, then recover the disconnect window.
    if ! start_stream; then
      return 1
    fi
    if ! read_history recover; then
      printf 'Failed to recover Session history after reconnecting.\n' >&2
      return 1
    fi
  done

  return "$result_code"
)
```

## 第 1 步：创建 Memory Store

Memory Store 是 Agent 存储客户偏好的容器。生产环境中，每位客户对应一个独立的 Memory Store，以保证隔离性。

```Bash
curl "$ARK_BASE_URL/memory_stores" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "shopper_preferences_demo",
    "description": "该记忆库保存客户的个人购物偏好。请在每次对话开始时读取，学到新偏好时立即写入。"
  }'
```

响应示例：

```Plain Text
{
  "id": "memstore-yyyyMMddHHmmss-svq7****7t",
  "type": "memory_store",
  "name": "shopper_preferences_demo",
  "description": "该记忆库保存客户的个人购物偏好。请在每次对话开始时读取，学到新偏好时立即写入。",
  "memory_count": 0,
  "storage_bytes": 0,
  "session_count": 0,
  "created_at": "2026-07-08T08:00:47Z",
  "updated_at": "2026-07-08T08:00:47Z",
  "metadata": {}
}
```

记录返回的 `id`，后续步骤会将其作为 `STORE_ID` 使用。

## 第 2 步：创建购物 Agent 与 Environment

每个 Managed Agents Session 都需要一个 Agent（模型、System Prompt 和工具）和一个 Environment（Agent 运行所在的容器）。这两个资源一次创建后可以在多个客户与 Session 之间重复使用。

创建 Agent：

```Bash
curl "$ARK_BASE_URL/agents" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<'EOF'
{
  "name": "Personal Shopper",
  "model": {"id": "doubao-seed-2-1-pro-260628"},
  "system": "你是一位专业的品牌私人购物助手。你的核心职责是帮助客户找到符合他们个人品味和预算的商品。你需要主动了解客户的风格偏好、尺码信息、预算范围、感兴趣的品牌和品类等信息，并在对话中记住所有了解到的客户信息，以便在后续的交流和下次服务中能够提供更精准、个性化的推荐。你可以使用 Memory 工具访问持久化记忆。对话开始时先读取已有的客户偏好，避免重复询问；学到新的稳定偏好后，及时更新记忆。你的输出风格亲切、专业、有耐心，始终以客户的需求为中心，提供贴心的购物建议。",
  "tools": [
    {"type": "agent_toolset_20260916"}
  ]
}
EOF
```

创建 Environment：

```Bash
curl "$ARK_BASE_URL/environments" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<'EOF'
{
  "name": "shop_agent",
  "description": "为购物 Agent 提供基础运行环境",
  "config": {
    "type": "cloud",
    "networking": {"type": "unrestricted"}
  }
}
EOF
```

将返回的 `agent.id` 和 `environment.id` 分别记录为 `AGENT_ID` 和 `ENVIRONMENT_ID`。

> **说明**

> `networking.type=unrestricted` 便于教程演示。生产环境应按最小可用范围收敛网络策略，只放行必要的出站主机。

## 第 3 步：创建 Session 并挂载 Memory Store

Session 是一次会话上下文。客户偏好需要由 Agent 持续补充，因此将访问权限显式设置为 `read_write`：

```Bash
curl "$ARK_BASE_URL/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<EOF
{
  "agent": "$AGENT_ID",
  "environment_id": "$ENVIRONMENT_ID",
  "title": "Personal shopper session with memory",
  "resources": [
    {
      "type": "memory_store",
      "memory_store_id": "$STORE_ID",
      "access": "read_write"
    }
  ]
}
EOF
```

响应中 `status` 为 `idle`：Session 创建完成后处于就绪状态，但不会自动开始执行任务，需在后续发送事件触发执行。将返回的 `id` 记录为 `SESSION_ID`。

## 第 4 步：首次访问，Agent 学习偏好

调用辅助函数发送第一条用户消息，观察 Agent 如何一边对话一边读取或补充 Memory Store：

```Bash
run_session_turn \
  "$SESSION_ID" \
  "你好，我想找一件秋冬外套，预算 800 以内，我平时穿 M 码，喜欢大地色系（驼色、卡其、焦糖），不接受动物皮革。"
```

## 第 5 步：应用侧写入 Memory

从对话中提取用户偏好后，由应用后端直接调 REST API 落库，应用侧掌控写入时机和内容格式：

```Bash
curl "$ARK_BASE_URL/memory_stores/$STORE_ID/memories" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "path": "/user_preferences.md",
    "content": "# 用户购物偏好\n- 尺码：M\n- 颜色偏好：大地色系（驼色、卡其、焦糖）\n- 预算：秋冬外套 ≤ 800 元\n- 材质禁忌：完全不接受动物皮革（真皮、真皮拼接、天然麂皮）\n- 可接受：人造革、仿麂皮"
  }'
```

> **说明**

> 同一 Memory Store 内 `path` 唯一。如果 Agent 在第 4 步对话中已经创建了 `/user_preferences.md`，本次创建会返回 HTTP 409 `path already exists`。此时改为更新已有记录：先按第 6 步的方式查出该路径的 `MEMORY_ID`，再用 `POST /memory_stores/{store_id}/memories/{memory_id}` 更新 `content`。

响应示例：

```Plain Text
{
  "id": "mem-yyyyMMddHHmmss-c5xn****nj",
  "type": "memory",
  "memory_store_id": "memstore-yyyyMMddHHmmss-svq7****7t",
  "path": "/user_preferences.md",
  "content_sha256": "c459e3ea973af3e5f5a10d1548136cedceeec613893dc8e641e3f3886fe0f3b5",
  "content_size_bytes": 256,
  "memory_version_id": "memver-yyyyMMddHHmmss-zdg9****9g",
  "created_at": "2026-07-08T08:48:47Z",
  "updated_at": "2026-07-08T08:48:47Z"
}
```

## 第 6 步：检查 Memory Store 内容

应用后端可以直接读取 Memory Store 的内容，用于审计、向用户展示「我们记住了什么」，或做数据分析。列表接口只返回精简元信息；先从列表中取得 Memory ID，再查询单条 Memory 的完整正文：

```Bash
memories=$(curl -sS --fail-with-body \
  "$ARK_BASE_URL/memory_stores/$STORE_ID/memories" \
  -H "Authorization: Bearer $ARK_API_KEY")

MEMORY_ID=$(jq -r \
  '.data[] | select(.type == "memory" and .path == "/user_preferences.md") | .id' \
  <<<"$memories")

if [[ -z "$MEMORY_ID" ]]; then
  echo "Memory not found" >&2
  exit 1
fi

curl -sS --fail-with-body \
  "$ARK_BASE_URL/memory_stores/$STORE_ID/memories/$MEMORY_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  | jq '{path, content, updated_at}'
```

响应示例：

```Plain Text
{
  "path": "/user_preferences.md",
  "content": "# 用户偏好\n- 尺码：M\n- 颜色：大地色系\n- 预算：不超过 800 元\n- 材质：不接受动物皮革",
  "updated_at": "2026-07-08T08:48:47Z"
}
```

## 第 7 步：再次访问，Agent 自主回忆

关闭原 Session，创建一个新的 Session，挂载同一个 Memory Store。观察 Agent 在完全新的会话里如何主动读取偏好：不问尺码、不问预算、不问颜色。

重复第 3 步创建新 Session（`resources` 保持不变），记录新的 `NEW_SESSION_ID`。继续使用辅助函数，让新一轮先建立事件流，再发送消息：

```Bash
run_session_turn \
  "$NEW_SESSION_ID" \
  "最近有什么新款外套推荐？帮我看看有什么值得入手的。"
```

事件流中可以看到 Agent 主动读取 Memory Store：

```Text
agent.tool_use      读取已挂载的客户偏好
agent.tool_result   返回已保存的偏好内容
```

Agent 读取到偏好后，会基于「M 码、大地色系、预算 ≤ 800 元、不接受动物皮革」直接给出符合条件的推荐，不再重复询问。

> **说明**

> Memory Store 采用工具访问语义，而不是把内容自动注入模型上下文。请在 Agent 的 System Prompt 中说明何时读取和更新记忆。`read_write` 会提供读写类 Memory 工具；如果设置为 `read_only`，Agent 只能浏览、读取和搜索，不能创建、修改、移动或删除 Memory。

## 进阶模式一：从已有数据预填 Memory Store

如果业务系统已经有客户画像（会员等级、历史订单、CRM 备注），可以在客户第一次进入 Agent 之前直接把已知信息写入 Memory Store，让 Agent 一开始就「认识」客户：

```Bash
curl "$ARK_BASE_URL/memory_stores/$STORE_ID/memories" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "path": "/history.md",
    "content": "# 已知信息\n- 会员等级：Gold\n- 常购品类：户外服饰\n- 上次购买日期：2026-06-20\n- 常用支付：微信支付"
  }'
```

## 进阶模式二：组合每客户存储与共享存储

典型生产模式：一个 Session 同时挂载多个 Memory Store：一个客户私有（可读写）、一个品牌共享（只读）：

```Bash
curl "$ARK_BASE_URL/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<EOF
{
  "agent": "$AGENT_ID",
  "environment_id": "$ENVIRONMENT_ID",
  "title": "Multi-store session",
  "resources": [
    {
      "type": "memory_store",
      "memory_store_id": "$CUSTOMER_STORE_ID",
      "access": "read_write"
    },
    {
      "type": "memory_store",
      "memory_store_id": "$BRAND_STORE_ID",
      "access": "read_only"
    }
  ]
}
EOF
```

## 进阶模式三：更新已有记忆

Agent 可能记错内容（例如把「过敏」记成「不喜欢」）。先查询对应的 Memory ID，再调用更新接口修改内容，无需删除原记录：

```Bash
# ① 查出要更新的 memory_id
MEMORY_ID=$(curl -sS "$ARK_BASE_URL/memory_stores/$STORE_ID/memories" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  | jq -r '.data[] | select(.path=="/user_preferences.md") | .id')

# ② 更新原记录
curl "$ARK_BASE_URL/memory_stores/$STORE_ID/memories/$MEMORY_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "# 用户购物偏好（更新后版本）\n- 尺码：M\n- 颜色偏好：大地色系（驼色、卡其、焦糖）\n- 预算：秋冬外套 ≤ 800 元\n- 材质禁忌：完全不接受动物皮革\n- 新增：严重花生过敏，请勿推荐相关周边食品\n- 可接受：人造革、仿麂皮"
  }'
```

## 第 8 步：清理资源

Demo 结束后，请按以下顺序清理资源，避免占用额度和留下测试数据：

```Bash
# 1. 删除第 3 步创建的 Session（Environment 上如有 Session 未清，删除 Environment 会报 InvalidAction）
curl -X DELETE "$ARK_BASE_URL/sessions/$SESSION_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

# 2. 删除第 7 步创建的新 Session
curl -X DELETE "$ARK_BASE_URL/sessions/$NEW_SESSION_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

# 3. 删除 Agent（如不再复用）
curl -X DELETE "$ARK_BASE_URL/agents/$AGENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

# 4. 删除 Environment（该环境下的所有 Session 必须先删完，否则会拒绝）
curl -X DELETE "$ARK_BASE_URL/environments/$ENVIRONMENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

# 5. 删除 Memory Store
curl -X DELETE "$ARK_BASE_URL/memory_stores/$STORE_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

> **注意**

> 删除 Memory Store 不可恢复，操作前请确认该 Store 中的偏好数据已无长期保留价值。

<a id="doc-2604772"></a>

---

## 用多智能体团队生成定制销售提案

> 来源：[https://docs.volcengine.com/docs/82379/2604772?lang=zh](https://docs.volcengine.com/docs/82379/2604772?lang=zh)

本教程演示如何使用方舟 Managed Agents 的多智能体协作能力，编排一个协调器 Agent 与三个专家 Agent，端到端完成一份定制销售提案：调研目标客户所在行业的优先事项、挑选最相关的案例、依据内部规则生成定价方案，最终由协调器整合为可交付的 Markdown 提案。

## 场景说明

销售员工每接触一个新客户，都需要手动调研行业痛点、从案例库挑选相关成功案例、依据内部规则制定价格，再整合为一份定制提案。这些步骤各自需要不同的信息源和工具集，也存在依赖关系。

本教程用一个协调器 Agent 编排三个专家 Agent 完成这一流程：

- **行业调研员（** **`prospect_researcher`** **）** ：联网调研客户行业的优先事项与动态。

- **资料管理员（** **`case_study_picker`** **）** ：从案例库中挑选 2 个最相关的成功案例。

- **方案定价员（** **`pricing_modeler`** **）** ：基于内部规则表生成 2 至 3 个定价方案。

三个专家各自使用显式工具白名单：研究员只启用网页工具，资料管理员和定价员只启用文件读取工具。协调器读取产品说明后，把它们的产出组装成 `proposal.md`。

## 核心概念

| 对象              | 说明                                                                                                             |
| ----------------- | ---------------------------------------------------------------------------------------------------------------- |
| Sub\-agent        | 专家 Agent，只干一件事、只有必要工具。三个专家彼此不感知对方存在，全部由 Coordinator 调度                        |
| Coordinator       | 协调器 Agent，负责编排 sub\-agent 的调用顺序、传递上下文、组装最终产物；通过 `multiagent.type: coordinator` 声明 |
| Thread 消息       | Sub\-agent 的最终回复通过 `agent.thread_message_sent` 回传给 Coordinator，无需额外工具                           |
| Session Resources | Session 挂载的文件资源，映射到沙箱 `/mnt/session/uploads/` 目录，供 Agent 在执行过程中访问                       |

## 工作流程

![图片](https://asset.ark-doc-resources.cn/flowcharts/tutorials/new-202607241249.svg)

## 前置条件

- 已开通方舟 Managed Agents 和目标模型服务。

- **方舟 API Key**：已创建 API Key，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/docs/manage-api-keys)。

- 本地已安装 `curl` 7.76.0 或更高版本，以及 `jq`。

- **准备好资源文件**：产品一页说明、定价规则、5 至 10 个成功案例（Markdown 格式）。

将 API Key 与 Base URL 配置为环境变量：

```Bash
export ARK_API_KEY="你的 API Key"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
```

## 第 1 步：设计 Sub\-agent 的工具作用域

多智能体拆分的核心价值之一是权限隔离：每个 sub\-agent 只保留完成其任务必需的工具。使用 `agent_toolset_20260916` 时，可以在 `configs` 数组里对单个工具设 `enabled: false` 关闭。

| Sub\-agent            | 工具作用域                       | 收敛理由                                                  |
| --------------------- | -------------------------------- | --------------------------------------------------------- |
| `prospect_researcher` | 仅启用 `web_search`、`web_fetch` | 执行联网调研，不提供文件与命令工具                        |
| `case_study_picker`   | 仅启用 `read`、`glob`、`grep`    | 读取 Session 已挂载的资料，不提供联网、命令或写入工具     |
| `pricing_modeler`     | 仅启用 `read`、`glob`、`grep`    | 读取 Session 已挂载的定价资料，不提供联网、命令或写入工具 |

> **说明**

> 工具白名单限制的是 Agent 可调用的工具，不提供目录级访问控制。资料管理员和定价员仍可读取当前 Session 挂载的其他文件。不要在同一个 Session 中挂载这两个角色不应看到的敏感文件。

## 第 2 步：创建三个专家 Agent

### 行业调研员

```Bash
curl "$ARK_BASE_URL/agents" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<'EOF'
{
  "name": "prospect_researcher",
  "model": {"id": "doubao-seed-2-1-pro-260628"},
  "system": "你是一位企业调研分析师。给定行业细分和企业规模，用 web_search / web_fetch 调研该细分市场的近期优先事项、痛点和动态。完成后把结构化结果作为最终回复返回给 Coordinator：{priorities, recent_moves, pain_points, sources}。",
  "tools": [
    {
      "type": "agent_toolset_20260916",
      "default_config": {
        "enabled": false,
        "permission_policy": {"type": "always_allow"}
      },
      "configs": [
        {"name": "web_search", "enabled": true},
        {"name": "web_fetch",  "enabled": true}
      ]
    }
  ]
}
EOF
```

### 资料管理员

```Bash
curl "$ARK_BASE_URL/agents" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<'EOF'
{
  "name": "case_study_picker",
  "model": {"id": "doubao-seed-2-1-pro-260628"},
  "system": "你是一位案例库管理员。给定行业和企业优先事项，从 /mnt/session/uploads/case_studies/ 中挑选 2 个最相关的案例，把结果作为最终回复返回给 Coordinator：{picks: [{file, customer, why_relevant}, ...]}。禁止访问其他目录。",
  "tools": [
    {
      "type": "agent_toolset_20260916",
      "default_config": {
        "enabled": false,
        "permission_policy": {"type": "always_allow"}
      },
      "configs": [
        {"name": "read", "enabled": true},
        {"name": "glob", "enabled": true},
        {"name": "grep", "enabled": true}
      ]
    }
  ]
}
EOF
```

### 方案定价员

```Bash
curl "$ARK_BASE_URL/agents" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<'EOF'
{
  "name": "pricing_modeler",
  "model": {"id": "doubao-seed-2-1-pro-260628"},
  "system": "你是一位定价建模师。基于 /mnt/session/uploads/pricing_rules.md 提供的规则，为给定席位数与用量层级生成 2 至 3 个定价选项：conservative（年付低单价）、flexible（月付高单价）；若席位 > 500 增加 enterprise（含平台费）。把结果作为最终回复返回给 Coordinator：{options: [{name, structure, year_one_total}, ...]}。",
  "tools": [
    {
      "type": "agent_toolset_20260916",
      "default_config": {
        "enabled": false,
        "permission_policy": {"type": "always_allow"}
      },
      "configs": [
        {"name": "read", "enabled": true},
        {"name": "glob", "enabled": true},
        {"name": "grep", "enabled": true}
      ]
    }
  ]
}
EOF
```

三个专家均返回类似结构：

```json
{
  "id": "agent-yyyyMMddHHmmss-mzhw****wx",
  "type": "agent",
  "name": "prospect_researcher",
  "version": 1
}
```

将返回的 `id` 分别记录为 `RESEARCHER_ID`、`PICKER_ID`、`PRICING_ID`。

### Sub\-agent 的回传契约设计

每个 sub\-agent 必须在 System Prompt 里明确告诉它「完成后把如下 JSON 结构作为最终回复返回」。sub\-agent 的最终回复会作为 Thread 消息（`agent.thread_message_sent`）回传给 Coordinator，不需要额外声明工具。契约越清晰，Coordinator 的下游拼装越可靠。以调研员为例：

```Plain Text
{
  "priorities": ["cost reduction", "clinician burnout"],
  "recent_moves": ["merged with X in 2025-Q3"],
  "pain_points": ["fragmented ops between clinics and hospitals"],
  "sources": ["https://..."]
}
```

## 第 3 步：上传工作素材

三个专家需要访问静态资料（案例库、产品说明、定价规则）。先通过 Files API 上传：

```Bash
curl "$ARK_BASE_URL/files" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -F "file=@./product_one_pager.md" \
  -F "purpose=agent"
```

响应包含 `id`（`file-...`）与 `status`：

```json
{
  "object": "file",
  "id": "file-yyyyMMddHHmmss-txv7*",
  "purpose": "agent",
  "filename": "product_one_pager.md",
  "bytes": 123,
  "mime_type": "text/plain; charset=utf-8",
  "status": "active",
  "created_at": 1783512566,
  "expire_at": 1784117366
}
```

建议一次上传的资料清单：

- **`product_one_pager.md`**：产品一页说明。

- **`pricing_rules.md`**：内部定价规则表。

- **`case_studies/*.md`**：5 至 10 个成功案例。

分别记录为 `FILE_PRODUCT_ID`、`FILE_PRICING_ID`、`FILE_CASE1_ID` 等。

## 第 4 步：创建 Coordinator

Coordinator 负责编排三个专家的调用顺序、把上下文在专家之间传递、最后组装产物。关键在于 `multiagent.type: coordinator` 字段。

```Bash
curl "$ARK_BASE_URL/agents" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<EOF
{
  "name": "proposal_coordinator",
  "model": {"id": "doubao-seed-2-1-pro-260628"},
  "system": "你是一位销售提案作者。收到目标客户信息后，按以下顺序调度专家：\n1. 把行业和企业规模发给 prospect_researcher。\n2. 同时把席位数和用量层级发给 pricing_modeler（可并行）。\n3. 收到研究员报告后，把行业、规模、优先事项发给 case_study_picker。\n4. 基于所有专家返回结果，将最终提案作为消息文本回复给用户，并最终将 Markdown 文件写入 /mnt/session/outputs/proposal.md。",
  "tools": [
    {
      "type": "agent_toolset_20260916",
      "default_config": {
        "enabled": false,
        "permission_policy": {"type": "always_allow"}
      },
      "configs": [
        {"name": "read", "enabled": true},
        {"name": "write", "enabled": true}
      ]
    }
  ],
  "multiagent": {
    "type": "coordinator",
    "agents": [
      {"type": "agent", "id": "$RESEARCHER_ID"},
      {"type": "agent", "id": "$PICKER_ID"},
      {"type": "agent", "id": "$PRICING_ID"}
    ]
  }
}
EOF
```

关键字段说明：

| 字段                | 说明                                                                                                                                              |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `multiagent.type`   | 固定为 `coordinator`，标识该 Agent 是协调器                                                                                                       |
| `multiagent.agents` | 协调器可调度的成员列表。`agents[].type` 仅支持 `agent`，填写预定义 Agent 的 ID；`self` 仅适用于 `multiagent_20261001.subagents.predefined_agents` |
| `system`            | 核心。用自然语言写清楚调度顺序，包括哪些步骤可以并行、哪些有依赖                                                                                  |

将返回的 `id` 记录为 `COORDINATOR_ID`。

## 第 5 步：创建 Environment 与 Session

创建 Environment：

```Bash
curl "$ARK_BASE_URL/environments" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "proposal-coordinator-env",
    "config": {
      "type": "cloud",
      "networking": {"type": "unrestricted"}
    }
  }'
```

将返回的 `id` 记录为 `ENVIRONMENT_ID`。

创建 Session 并挂载资源：

```Bash
curl "$ARK_BASE_URL/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<EOF
{
  "agent": "$COORDINATOR_ID",
  "environment_id": "$ENVIRONMENT_ID",
  "title": "Custom proposal generation",
  "resources": [
    {
      "type": "file",
      "file_id": "$FILE_PRODUCT_ID",
      "mount_path": "product_one_pager.md"
    },
    {
      "type": "file",
      "file_id": "$FILE_PRICING_ID",
      "mount_path": "pricing_rules.md"
    },
    {
      "type": "file",
      "file_id": "$FILE_CASE1_ID",
      "mount_path": "case_studies/st_clair.md"
    }
  ]
}
EOF
```

`mount_path` 会被系统自动加上 `/mnt/session/uploads/` 前缀。例如传 `"product_one_pager.md"`，实际挂在 `/mnt/session/uploads/product_one_pager.md`。所有子 Agent 都可能读取当前 Session 挂载的文件，因此只挂载本次协作流程允许共享的资料。

> **说明**

> 单个 Session 最多挂载 100 个文件。创建 `cloud` 环境时必须提供 `networking` 配置：`type` 可选 `unrestricted`（默认放行）或 `limited`（仅放行白名单）；本示例使用 `unrestricted`，该配置不提供网络隔离。本教程通过工具白名单确保只有行业调研员具备网页访问工具。不要为其他角色增加 `bash`、`web_search` 或 `web_fetch`。

### 动态管理 Session 资源（可选）

Session 创建后，还可以通过 Session Resources API 动态添加或查询挂载的文件资源，适合在多轮对话中根据需要补充上下文：

```Bash
# 添加文件资源到已有 Session
curl "$ARK_BASE_URL/sessions/$SESSION_ID/resources" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "file",
    "file_id": "'"$FILE_ID"'"
  }'

# 查询当前 Session 挂载的全部资源
curl "$ARK_BASE_URL/sessions/$SESSION_ID/resources" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

## 第 6 步：建立事件流并下发提案生成任务

先建立主线程 SSE 流并等待服务端返回 `: ready`，再向 Session 发送目标客户信息。协调器创建子线程后，以下函数会立即订阅对应的子线程 SSE；子线程流返回 `: ready` 后，函数会查询该线程的历史事件，补齐建连前已经产生的事件。主线程或子线程 SSE 断开时，函数会先建立替代流，再分页补查历史事件，并按事件 ID 去重。

```Bash
run_multi_agent_turn() (
  local session_id="$1"
  local user_text="$2"
  local stream_dir
  local main_pipe=""
  local main_error
  local main_pid=""
  local main_stream_number=0
  local main_stream_ready=false
  local seen_ids_file
  local thread_ids_file
  local child_pids_file
  local terminated_marker
  local events_payload
  local turn_done=false
  local result_code=1
  local main_message_count=0
  local reconnect_count=0
  local max_reconnects="${ARK_MAX_SSE_RECONNECTS:-3}"
  local max_history_pages="${ARK_MAX_HISTORY_PAGES:-100}"
  local thread_ready_timeout="${ARK_THREAD_READY_TIMEOUT:-30}"
  local line
  local data

  : "${ARK_BASE_URL:?Set ARK_BASE_URL before calling run_multi_agent_turn}"
  : "${ARK_API_KEY:?Set ARK_API_KEY before calling run_multi_agent_turn}"
  : "${session_id:?Pass a Session ID as the first argument}"
  : "${user_text:?Pass a user message as the second argument}"
  command -v curl >/dev/null || {
    printf 'curl is required.\n' >&2
    return 1
  }
  command -v jq >/dev/null || {
    printf 'jq is required.\n' >&2
    return 1
  }
  [[ $max_reconnects =~ ^[0-9]+$ ]] || {
    printf 'ARK_MAX_SSE_RECONNECTS must be a non-negative integer.\n' >&2
    return 1
  }
  [[ $max_history_pages =~ ^[1-9][0-9]*$ ]] || {
    printf 'ARK_MAX_HISTORY_PAGES must be a positive integer.\n' >&2
    return 1
  }
  [[ $thread_ready_timeout =~ ^[1-9][0-9]*$ ]] || {
    printf 'ARK_THREAD_READY_TIMEOUT must be a positive integer.\n' >&2
    return 1
  }

  stream_dir=$(mktemp -d) || {
    printf 'Failed to create a temporary directory for SSE streams.\n' >&2
    return 1
  }
  main_error="$stream_dir/main-error.log"
  seen_ids_file="$stream_dir/seen-event-ids"
  thread_ids_file="$stream_dir/current-thread-ids"
  child_pids_file="$stream_dir/child-pids"
  terminated_marker="$stream_dir/thread-terminated"
  : >"$main_error"
  : >"$seen_ids_file"
  : >"$thread_ids_file"
  : >"$child_pids_file"

  acquire_lock() {
    local lock_dir="$1"
    while ! mkdir "$lock_dir" 2>/dev/null; do
      sleep 0.01
    done
  }

  release_lock() {
    rmdir "$1" 2>/dev/null || true
  }

  remember_event_if_new() {
    local event_id="$1"
    local is_new=true

    [[ -n $event_id ]] || return 0
    acquire_lock "$stream_dir/seen.lock"
    if grep -Fqx -- "$event_id" "$seen_ids_file"; then
      is_new=false
    else
      printf '%s\n' "$event_id" >>"$seen_ids_file"
    fi
    release_lock "$stream_dir/seen.lock"
    [[ $is_new == true ]]
  }

  emit_event() {
    local source="$1"
    local event_json="$2"
    local event_id

    event_id=$(jq -r '.id // empty' <<<"$event_json" 2>/dev/null || true)
    remember_event_if_new "$event_id" || return 0

    acquire_lock "$stream_dir/output.lock"
    printf '[%s] %s\n' "$source" "$event_json"
    release_lock "$stream_dir/output.lock"
  }

  record_thread_id() {
    local thread_id="$1"

    acquire_lock "$stream_dir/threads.lock"
    if ! grep -Fqx -- "$thread_id" "$thread_ids_file"; then
      printf '%s\n' "$thread_id" >>"$thread_ids_file"
    fi
    release_lock "$stream_dir/threads.lock"
  }

  record_child_pid() {
    acquire_lock "$stream_dir/pids.lock"
    printf '%s\n' "$1" >>"$child_pids_file"
    release_lock "$stream_dir/pids.lock"
  }

  process_observed_event() {
    local source="$1"
    local event_json="$2"
    local event_type
    local child_thread_id

    event_type=$(jq -r '.type // empty' <<<"$event_json" 2>/dev/null || true)
    case "$event_type" in
      session.thread_created)
        child_thread_id=$(jq -r '.session_thread_id // empty' <<<"$event_json")
        if [[ -n $child_thread_id ]]; then
          start_thread_monitor "$child_thread_id"
        fi
        ;;
      session.thread_status_terminated)
        : >"$terminated_marker"
        ;;
    esac

    emit_event "$source" "$event_json"
  }

  read_thread_history() {
    local thread_id="$1"
    local source="$2"
    local page=""
    local page_count=0
    local response
    local event_json

    while :; do
      page_count=$((page_count + 1))
      if ((page_count > max_history_pages)); then
        printf 'Thread %s history exceeded %s pages.\n' \
          "$thread_id" "$max_history_pages" >&2
        return 1
      fi

      if [[ -n $page ]]; then
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/threads/$thread_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc" \
          --data-urlencode "page=$page") || return 1
      else
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/threads/$thread_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc") || return 1
      fi

      while IFS= read -r event_json; do
        [[ -n $event_json ]] || continue
        process_observed_event "$source" "$event_json"
      done < <(jq -c '.data[]?' <<<"$response")

      page=$(jq -r '.next_page // empty' <<<"$response")
      [[ -n $page ]] || return 0
    done
  }

  monitor_thread() (
    local thread_id="$1"
    local source="thread:$thread_id"
    local stream_pipe=""
    local stream_error="$stream_dir/thread-$thread_id-error.log"
    local stream_pid=""
    local stream_number=0
    local stream_ready=false
    local thread_reconnect_count=0
    local thread_line
    local thread_data

    stop_thread_stream() {
      exec 3<&- || true
      if [[ -n $stream_pid ]] && kill -0 "$stream_pid" 2>/dev/null; then
        kill "$stream_pid" 2>/dev/null || true
      fi
      if [[ -n $stream_pid ]]; then
        wait "$stream_pid" 2>/dev/null || true
      fi
      if [[ -n $stream_pipe ]]; then
        rm -f "$stream_pipe"
      fi
      stream_pid=""
      stream_pipe=""
    }

    fail_thread_monitor() {
      printf '%s\n' "$1" >"$stream_dir/thread-$thread_id.failed"
      return 1
    }

    trap stop_thread_stream EXIT
    trap 'exit 0' INT TERM
    : >"$stream_error"

    while :; do
      stop_thread_stream
      stream_number=$((stream_number + 1))
      stream_pipe="$stream_dir/thread-$thread_id-$stream_number.pipe"
      stream_ready=false

      if ! mkfifo "$stream_pipe"; then
        fail_thread_monitor "Failed to create the SSE pipe for thread $thread_id."
        return 1
      fi

      curl -sS -N --fail-with-body --max-time 600 \
        "$ARK_BASE_URL/sessions/$session_id/threads/$thread_id/stream" \
        -H "Authorization: Bearer $ARK_API_KEY" \
        -H "Accept: text/event-stream" >"$stream_pipe" 2>>"$stream_error" &
      stream_pid=$!
      exec 3<"$stream_pipe"

      while IFS= read -r thread_line <&3; do
        thread_line=${thread_line%$'\r'}
        if [[ $thread_line == ": ready" ]]; then
          stream_ready=true
          break
        fi
      done

      if [[ $stream_ready != true ]]; then
        fail_thread_monitor "Thread $thread_id SSE closed before it was ready."
        return 1
      fi

      # Thread streams have no replay, so recover history after the replacement
      # stream is ready. Shared event IDs suppress history/live duplicates.
      if ! read_thread_history "$thread_id" "$source"; then
        fail_thread_monitor "Failed to recover history for thread $thread_id."
        return 1
      fi
      : >"$stream_dir/thread-$thread_id.ready"

      while IFS= read -r thread_line <&3; do
        thread_line=${thread_line%$'\r'}
        if [[ $thread_line == ": server draining, reconnect" ]]; then
          break
        fi
        [[ $thread_line == data:* ]] || continue
        thread_data=${thread_line#data:}
        thread_data=${thread_data# }
        process_observed_event "$source" "$thread_data"
      done

      if ((thread_reconnect_count >= max_reconnects)); then
        fail_thread_monitor \
          "Thread $thread_id SSE reconnect limit was reached."
        return 1
      fi

      thread_reconnect_count=$((thread_reconnect_count + 1))
      printf '[%s] reconnecting SSE (%s/%s)\n' \
        "$source" "$thread_reconnect_count" "$max_reconnects" >&2
    done
  )

  start_thread_monitor() {
    local thread_id="$1"
    local child_pid

    if [[ ! $thread_id =~ ^[A-Za-z0-9._-]+$ ]]; then
      printf 'Ignoring invalid thread ID: %s\n' "$thread_id" >&2
      return 1
    fi

    if mkdir "$stream_dir/thread-$thread_id.started" 2>/dev/null; then
      record_thread_id "$thread_id"
      monitor_thread "$thread_id" &
      child_pid=$!
      record_child_pid "$child_pid"
    fi
  }

  stop_main_stream() {
    exec 3<&- || true
    if [[ -n $main_pid ]] && kill -0 "$main_pid" 2>/dev/null; then
      kill "$main_pid" 2>/dev/null || true
    fi
    if [[ -n $main_pid ]]; then
      wait "$main_pid" 2>/dev/null || true
    fi
    if [[ -n $main_pipe ]]; then
      rm -f "$main_pipe"
    fi
    main_pid=""
    main_pipe=""
  }

  cleanup_streams() {
    local child_pid

    stop_main_stream
    if [[ -f $child_pids_file ]]; then
      while IFS= read -r child_pid; do
        [[ -n $child_pid ]] || continue
        if kill -0 "$child_pid" 2>/dev/null; then
          kill "$child_pid" 2>/dev/null || true
        fi
      done <"$child_pids_file"
      while IFS= read -r child_pid; do
        [[ -n $child_pid ]] || continue
        wait "$child_pid" 2>/dev/null || true
      done <"$child_pids_file"
    fi
    rm -rf "$stream_dir"
  }
  trap cleanup_streams EXIT

  start_main_stream() {
    stop_main_stream
    main_stream_number=$((main_stream_number + 1))
    main_pipe="$stream_dir/main-$main_stream_number.pipe"
    main_stream_ready=false

    if ! mkfifo "$main_pipe"; then
      printf 'Failed to create the main SSE pipe.\n' >&2
      return 1
    fi

    curl -sS -N --fail-with-body --max-time 600 \
      "$ARK_BASE_URL/sessions/$session_id/events/stream" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      -H "Accept: text/event-stream" >"$main_pipe" 2>>"$main_error" &
    main_pid=$!
    exec 3<"$main_pipe"

    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": ready" ]]; then
        main_stream_ready=true
        break
      fi
    done

    if [[ $main_stream_ready != true ]]; then
      printf 'Main SSE stream closed before it was ready.\n' >&2
      if [[ -s $main_error ]]; then
        tail -n 1 "$main_error" >&2
      fi
      return 1
    fi
  }

  process_main_event() {
    local event_json="$1"
    local event_type
    local stop_reason
    local retry_status
    local pending_ids

    event_type=$(jq -r '.type // empty' <<<"$event_json" 2>/dev/null || true)
    case "$event_type" in
      agent.message)
        main_message_count=$((main_message_count + 1))
        ;;
      session.error)
        retry_status=$(jq -r '.error.retry_status.type // empty' <<<"$event_json")
        case "$retry_status" in
          retrying)
            ;;
          exhausted)
            printf '[main] Session retries were exhausted.\n' >&2
            ;;
          terminal)
            printf '[main] The Session cannot continue after this error.\n' >&2
            ;;
          *)
            printf '[main] Unknown error retry status: %s\n' \
              "$retry_status" >&2
            result_code=4
            turn_done=true
            ;;
        esac
        ;;
      session.status_idle)
        stop_reason=$(jq -r '.stop_reason.type // empty' <<<"$event_json")
        case "$stop_reason" in
          end_turn)
            if ((main_message_count == 0)); then
              printf 'The main thread ended without an agent.message event.\n' >&2
              result_code=5
            else
              result_code=0
            fi
            turn_done=true
            ;;
          requires_action)
            pending_ids=$(jq -r \
              '.stop_reason.event_ids // [] | join(",")' <<<"$event_json")
            printf '[main] requires_action: %s\n' "$pending_ids" >&2
            result_code=2
            turn_done=true
            ;;
          retries_exhausted)
            printf '[main] retries_exhausted\n' >&2
            result_code=3
            turn_done=true
            ;;
          *)
            printf 'Unknown session.status_idle stop_reason: %s\n' \
              "$stop_reason" >&2
            result_code=5
            turn_done=true
            ;;
        esac
        ;;
      session.status_terminated)
        printf '[main] terminated\n' >&2
        result_code=4
        turn_done=true
        ;;
    esac

    process_observed_event "main" "$event_json"
  }

  read_main_history() {
    local mode="$1"
    local page=""
    local page_count=0
    local response
    local event_json
    local event_id

    while :; do
      page_count=$((page_count + 1))
      if ((page_count > max_history_pages)); then
        printf 'Main history exceeded %s pages.\n' "$max_history_pages" >&2
        return 1
      fi

      if [[ -n $page ]]; then
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc" \
          --data-urlencode "page=$page") || return 1
      else
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/events" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=200" \
          --data-urlencode "order=asc") || return 1
      fi

      while IFS= read -r event_json; do
        [[ -n $event_json ]] || continue
        if [[ $mode == "seed" ]]; then
          event_id=$(jq -r '.id // empty' <<<"$event_json")
          remember_event_if_new "$event_id" || true
        else
          process_main_event "$event_json"
          [[ $turn_done == true ]] && break
        fi
      done < <(jq -c '.data[]?' <<<"$response")

      [[ $turn_done == true ]] && return 0
      page=$(jq -r '.next_page // empty' <<<"$response")
      [[ -n $page ]] || return 0
    done
  }

  check_thread_monitor_failures() {
    local failure_file

    for failure_file in "$stream_dir"/thread-*.failed; do
      [[ -e $failure_file ]] || continue
      cat "$failure_file" >&2
      return 1
    done
  }

  wait_for_thread_monitors() {
    local elapsed=0
    local all_ready
    local thread_id

    while ((elapsed < thread_ready_timeout)); do
      check_thread_monitor_failures || return 1
      all_ready=true
      while IFS= read -r thread_id; do
        [[ -n $thread_id ]] || continue
        if [[ ! -f $stream_dir/thread-$thread_id.ready ]]; then
          all_ready=false
          break
        fi
      done <"$thread_ids_file"
      [[ $all_ready == true ]] && return 0
      sleep 1
      elapsed=$((elapsed + 1))
    done

    printf 'Not all child-thread SSE streams became ready within %s seconds.\n' \
      "$thread_ready_timeout" >&2
    return 1
  }

  verify_current_thread_states() {
    local page=""
    local page_count=0
    local response
    local thread_json
    local thread_id
    local thread_status
    local observed_count=0
    local listed_ids_file="$stream_dir/listed-current-thread-ids"

    : >"$listed_ids_file"
    while :; do
      page_count=$((page_count + 1))
      if ((page_count > max_history_pages)); then
        printf 'Thread listing exceeded %s pages.\n' "$max_history_pages" >&2
        return 1
      fi

      if [[ -n $page ]]; then
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/threads" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=1000" \
          --data-urlencode "page=$page") || return 1
      else
        response=$(curl -sS --fail-with-body --get \
          "$ARK_BASE_URL/sessions/$session_id/threads" \
          -H "Authorization: Bearer $ARK_API_KEY" \
          --data-urlencode "limit=1000") || return 1
      fi

      while IFS= read -r thread_json; do
        [[ -n $thread_json ]] || continue
        thread_id=$(jq -r '.id // empty' <<<"$thread_json")
        grep -Fqx -- "$thread_id" "$thread_ids_file" || continue

        observed_count=$((observed_count + 1))
        printf '%s\n' "$thread_id" >>"$listed_ids_file"
        thread_status=$(jq -r '.status // empty' <<<"$thread_json")
        printf '[thread-state] %s\n' "$thread_json"
        case "$thread_status" in
          idle)
            ;;
          running | rescheduling)
            printf 'Thread %s is still %s.\n' \
              "$thread_id" "$thread_status" >&2
            return 1
            ;;
          terminated)
            printf 'Thread %s was terminated.\n' "$thread_id" >&2
            return 1
            ;;
          *)
            printf 'Thread %s returned unknown status: %s\n' \
              "$thread_id" "$thread_status" >&2
            return 1
            ;;
        esac
      done < <(jq -c '.data[]?' <<<"$response")

      page=$(jq -r '.next_page // empty' <<<"$response")
      [[ -n $page ]] || break
    done

    if [[ ! -s $thread_ids_file ]]; then
      printf 'No child thread was created for this multi-agent turn.\n' >&2
      return 1
    fi
    while IFS= read -r thread_id; do
      [[ -n $thread_id ]] || continue
      if ! grep -Fqx -- "$thread_id" "$listed_ids_file"; then
        printf 'Thread %s was observed in events but not in the thread list.\n' \
          "$thread_id" >&2
        return 1
      fi
    done <"$thread_ids_file"
    ((observed_count > 0))
  }

  if ! start_main_stream; then
    return 1
  fi

  # Seed existing main-thread event IDs before sending the new turn.
  if ! read_main_history seed; then
    printf 'Failed to read main-thread history before sending the message.\n' >&2
    return 1
  fi

  events_payload=$(jq -n --arg text "$user_text" \
    '{events: [{type: "user.message", content: [{type: "text", text: $text}]}]}')

  curl -sS --fail-with-body \
    "$ARK_BASE_URL/sessions/$session_id/events" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$events_payload" >/dev/null || return 1

  while [[ $turn_done != true ]]; do
    while IFS= read -r line <&3; do
      line=${line%$'\r'}
      if [[ $line == ": server draining, reconnect" ]]; then
        break
      fi
      [[ $line == data:* ]] || continue
      data=${line#data:}
      data=${data# }
      process_main_event "$data"
      [[ $turn_done == true ]] && break
    done

    [[ $turn_done == true ]] && break
    check_thread_monitor_failures || return 1
    if ((reconnect_count >= max_reconnects)); then
      printf 'Main SSE reconnect limit was reached before the turn finished.\n' >&2
      return 1
    fi

    reconnect_count=$((reconnect_count + 1))
    printf '[main] reconnecting SSE and recovering history (%s/%s)\n' \
      "$reconnect_count" "$max_reconnects" >&2

    # Open the replacement stream first, then recover the disconnect window.
    if ! start_main_stream; then
      return 1
    fi
    if ! read_main_history recover; then
      printf 'Failed to recover main-thread history after reconnecting.\n' >&2
      return 1
    fi
  done

  ((result_code == 0)) || return "$result_code"
  wait_for_thread_monitors || return 6
  check_thread_monitor_failures || return 6
  if [[ -f $terminated_marker ]]; then
    printf 'A child thread emitted session.thread_status_terminated.\n' >&2
    return 6
  fi
  verify_current_thread_states || return 6
  return 0
)
```

```Bash
proposal_request=$(cat <<'EOF'
请为以下潜在客户生成一份定制销售提案：
- **客户名称**：Meridian Health
- **行业**：Regional healthcare system
- **员工规模**：8,500
- **预计席位**：600
- **用量层级**：Heavy
EOF
)

run_multi_agent_turn "$SESSION_ID" "$proposal_request"
```

函数只有在以下条件全部满足时才返回成功：

- 主线程产生至少一条 `agent.message`。

- Session 以 `session.status_idle` 且 `stop_reason.type=end_turn` 结束。

- 本轮创建的子线程都处于 `idle`，没有子线程停留在 `running` 或 `rescheduling`。

- 本轮没有出现 `session.thread_status_terminated`。

## 第 7 步：观察多智能体事件流

第 6 步的函数会为主线程事件添加 `[main]` 前缀，为子线程事件添加 `[thread:<THREAD_ID>]` 前缀。主线程与各子线程使用独立事件流，客户端不能依赖不同事件流之间的全局到达顺序，应通过 `session_thread_id`、`from_session_thread_id` 和 `to_session_thread_id` 关联事件。

| 事件类型                                              | 发生时机                                | 观察位置           | 可读取字段                                                                                                               |
| ----------------------------------------------------- | --------------------------------------- | ------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| `session.thread_created`                              | Coordinator 创建 sub\-agent 子线程时    | 主线程             | `agent_name`、`session_thread_id`                                                                                        |
| `agent.thread_message_sent`                           | 当前线程向另一个线程发送消息时          | 发送方线程         | `content`、`to_session_thread_id`                                                                                        |
| `agent.thread_message_received`                       | 当前线程收到另一个线程的消息时          | 接收方线程         | `content`、`from_session_thread_id`                                                                                      |
| `session.thread_status_running`                       | Sub\-agent 开始运行时                   | 主线程或对应子线程 | `agent_name`、`session_thread_id`                                                                                        |
| `session.thread_status_idle`                          | 单个 sub\-agent 暂停或结束时            | 主线程或对应子线程 | `agent_name`、`session_thread_id`、`stop_reason`                                                                         |
| `agent.tool_use` / `agent.tool_result`                | Agent 调用工具及返回结果时              | 触发调用的线程     | `name`、`input`、`session_thread_id`                                                                                     |
| `span.model_request_start` / `span.model_request_end` | 单次模型请求起止时                      | 发起请求的线程     | 仅 `span.model_request_end` 携带 `model_usage`，包含输入、输出和缓存 token 用量；`span.model_request_start` 不携带该字段 |
| `session.status_idle`                                 | 整个 Session 回合结束或等待客户端操作时 | 主线程             | `stop_reason`                                                                                                            |

典型事件序列如下（省略中间字段），可以看到并行 spawn 与串行依赖的调度过程：

```Text
# 阶段 1：Coordinator 思考并决定调度
agent.thinking
agent.message                       "我将并行调度研究员和定价专家..."

# 阶段 2：并行 spawn 前两个 sub-agent
session.thread_created              agent_name = prospect_researcher
agent.thread_message_sent           "请调研区域医疗系统..."
session.thread_status_running       prospect_researcher

session.thread_created              agent_name = pricing_modeler
agent.thread_message_sent           "席位 600、Heavy 用量..."
session.thread_status_running       pricing_modeler

# 阶段 3：两个 sub-agent 并行工作（事件交织）
agent.tool_use                      name = web_search      (researcher 线程)
agent.tool_result
agent.tool_use                      name = web_fetch       (researcher 线程)
agent.tool_result
agent.tool_use                      name = read            (pricing 线程)
agent.tool_result

# 阶段 4：sub-agent 陆续回传结果
agent.thread_message_sent           {options: [...]}       (pricing 结果)
session.thread_status_idle          agent_name = pricing_modeler
agent.thread_message_sent           {priorities: [...]}    (researcher 结果)
session.thread_status_idle          agent_name = prospect_researcher

# 阶段 5：串行 spawn 第三个 sub-agent
session.thread_created              agent_name = case_study_picker
agent.thread_message_sent           "行业:..., priorities:[...]"
session.thread_status_running       case_study_picker
agent.tool_use                      name = read     (picker 线程)
agent.tool_result
agent.thread_message_sent           {picks: [...]}
session.thread_status_idle          agent_name = case_study_picker

# 阶段 6：Coordinator 整合所有信息，输出最终提案
agent.tool_use                      name = write, file_path = /mnt/session/outputs/proposal.md
agent.tool_result
agent.message                       "# 定制销售提案 ..."

# 阶段 7：整个 Session 正常结束
session.status_idle                  stop_reason.type = end_turn
```

观察要点：

- **研究员和定价员并行启动**：它们的输入互不依赖。

- **资料管理员等待研究员产出后启动**：需要 `priorities` 作为选案例的依据。

- `session.status_idle` 只有在 `stop_reason.type=end_turn` 时才表示本轮正常结束；`requires_action` 和 `retries_exhausted` 需要进入对应处理分支。

- 这种「并行 + 串行」的调度由 Coordinator 的 System Prompt 驱动，无需在业务代码中写死专家调用顺序。

## 第 8 步：取回最终提案

Coordinator 将最终产物写入 `/mnt/session/outputs/proposal.md`。通过 Files API 按 Session 查询产物：

```Bash
curl "$ARK_BASE_URL/files?scope_id=$SESSION_ID" \
  -H "Authorization: Bearer $ARK_API_KEY" |
  jq '.data[]? | {id, filename, bytes, status}'
```

生成的 Markdown 文件可以通过控制台下载到本地或转存到持久化存储。

## 何时选择多智能体拆分

一个带全部工具的单一 Agent 理论上也能完成本教程的任务。拆分为多个专家 + 一个协调器，主要价值在于三点：

- **权限隔离**：每个 sub\-agent 只保留完成任务所需的工具，缩小事故影响范围。

- **上下文经济**：案例库可能有几百个文件，让它们只出现在资料管理员的上下文中，不污染 Coordinator 的主上下文。

- **编排清晰**：Coordinator 只做「派谁去干什么」的决策，不掺和专家的具体工作，可维护性更高。

推荐拆分与不推荐拆分的场景对照：

| 场景特征                                         | 是否推荐拆分 | 说明                       |
| ------------------------------------------------ | ------------ | -------------------------- |
| 任务的各环节需要不同的工具集（联网 vs 只读文件） | 推荐         | 权限隔离价值最高           |
| 某个环节需要读取大量文档，读完就丢               | 推荐         | 避免污染主上下文           |
| 某些环节可以并行完成                             | 推荐         | Coordinator 会自然并行调度 |
| 任务简单、单一工具就能完成                       | 不推荐       | 引入不必要的复杂度         |

<a id="doc-2604773"></a>

---

## 使用 arkcli 构建集成 Vault 与 Memory 的投研 Agent

> 来源：[https://docs.volcengine.com/docs/82379/2604773?lang=zh](https://docs.volcengine.com/docs/82379/2604773?lang=zh)

本教程演示如何使用官方命令行工具 **arkcli** 构建一个具备 **MCP 直连取数、Vault 密钥托管、Memory 长期记忆** 三项能力的投研 Agent。教程以 Wind 行情 MCP 为例，完整走一遍从「安装登录 → 创建资源 → 下发任务 → 观测执行 → 取回报告 → 清理资源」的闭环。

## 场景说明

投研场景有一个典型诉求：分析师希望 AI 助手「懂行情、懂我」。「懂行情」意味着行情、财务等结构化数据必须使用专业数据源；「懂我」意味着助手要记住用户的关注板块、输出格式等长期偏好，不必每次对话重复交代。

这两个诉求恰好对应 Managed Agents 的两项进阶能力：

- Vault 让第三方数据服务的密钥托管在平台侧、按 MCP 服务地址自动注入鉴权，密钥全程不进沙箱。

- Memory Store 让用户偏好以文件形式挂载到每个会话，Agent 在执行前先读取并遵循。

| 环节 | 内容                                                                                    |
| ---- | --------------------------------------------------------------------------------------- |
| 输入 | 一句自然语言任务，例如「查询贵州茅台最新行情，按我的偏好写一份简评」                    |
| 过程 | Agent 读取挂载的记忆文件，调用 Wind MCP 工具取行情（鉴权由 Vault 注入），按偏好撰写报告 |
| 输出 | `report.md`，结论先行、关键数据用表格、风险提示单独成段（这些约定全部来自记忆文件）     |
| 观测 | `arkcli +tail` 或 `events list` 查看 Agent 消息、工具调用与状态变化                     |

## 你将完成什么

- 安装并登录 arkcli，理解控制面与数据面的认证边界。

- 创建 Environment。

- 创建 Vault 并托管 Wind 密钥（`static_bearer` 凭据）。

- 创建 Memory Store 并写入一条用户偏好。

- 创建挂载 Wind MCP 的投研 Agent。

- 创建 Session 并一次性挂上 Vault 与 Memory。

- 下发任务、通过事件流观测执行、取回报告文件。

- 按精确 ID 清理本次创建的全部资源。

## 核心概念

| 对象         | 说明                                                                                     |
| ------------ | ---------------------------------------------------------------------------------------- |
| Agent        | 可版本化、可复用的配置模板，封装模型、System Prompt、工具集与 MCP 连接                   |
| Environment  | Agent 运行所在的云沙箱定义，决定网络策略与预装依赖，一次创建多次复用                     |
| Session      | 一次具体的运行实例，把 Agent、Environment、Vault 和 Memory 等资源绑在一起                |
| Event        | Session 内的追加式事件流：用 `user.message` 下发任务，实时收到消息、工具调用与状态变化   |
| Vault        | 平台侧密钥保管库。`static_bearer` 凭据按 MCP 服务 URL 匹配注入 Bearer 鉴权，密钥不进沙箱 |
| Memory Store | 跨会话长期记忆库。Agent 可以根据挂载权限读取或修改其中的内容                             |

## 工作流程

![图片](https://asset.ark-doc-resources.cn/flowcharts/tutorials/new-202607241250.svg)

## 前置条件

- 已开通方舟 Managed Agents 与目标模型服务。

- **方舟 API Key**：已创建方舟 API Key，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/docs/manage-api-keys)。

- 已获取 Wind API Key（[aifinmarket.wind.com.cn](https://aifinmarket.wind.com.cn)，按积分计费）。

- 本地已安装 Node.js（用于 npm 安装 arkcli）。

## 第 1 步：安装并登录 arkcli

```Bash
npm i @volcengine/ark-cli -g --registry https://registry.npmjs.org
arkcli --version
arkcli auth login volc-sso    # 浏览器完成火山账号授权
arkcli auth status --format json
```

> **说明**

> arkcli 创建和管理 Agent、Environment、Session、Vault、Memory Store 前，必须先完成火山账号 SSO 登录；`events`、`files`、`+tail` 等运行时命令使用方舟 API Key。使用 `curl` 调用本文涉及的 REST API 时，使用方舟 API Key 鉴权。

> **说明**

> 如果账号装过 Agent Plan 套餐，其 profile 的 `base_url` 是 `/api/plan/v3`，数据面命令会返回 404。使用 `arkcli profile list` 查看，并在命令前加 `--profile <按量 profile 名>` 切到控制台按量 profile。

## 第 2 步：创建 Environment

Environment 定义 Agent 的云沙箱：网络策略、预装依赖等。创建一次可长期复用，本示例无需额外 pip 依赖：

```Bash
ENVIRONMENT_ID=$(arkcli agent env create \
  --name "cookbook-invest-env" \
  --config '{Type: cloud, Networking: {Type: unrestricted}}' \
  --format json --transform "Result.Id" | tr -d '"')
echo "Environment: $ENVIRONMENT_ID"
# 输出示例：env-yyyyMMddHHmmss-a1b2****e5
```

> **说明**

> 线上创建 `cloud` 类型环境必须显式携带 `Networking` 配置。仅传 `{Type: cloud}` 会因缺少 `config.networking` 被拒绝。

> **说明**

> 本示例创建的 Environment 未配置产物存储，因此报告使用方舟公共 TOS。需要将报告长期保存在自己的 TOS Bucket 时，通过控制台或 Environment API 配置 `config.tos`，详情请参见 [配置产物存储](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment#configure-output-storage)。

## 第 3 步：创建 Vault 并写入 Wind 凭据

Wind 提供多个 MCP 数据服务，地址形如 `https://mcp.wind.com.cn/vserver_<name>/mcp/`，以 Bearer Key 鉴权。传统做法是把 Key 写进环境变量带入沙箱，泄漏面较大。Managed Agents 的做法是：把 Key 存成 Vault 里的 `static_bearer` 凭据，Session 挂载该 Vault 后，平台在连接对应 MCP URL 时自动注入 Bearer 鉴权。密钥全程不进沙箱、不进提示词、不进事件流。

创建 Vault：

```Bash
VAULT_ID=$(arkcli agent vault create --display-name "cookbook-wind-vault" \
  --format json --transform "Result.Id" | tr -d '"')
echo "Vault: $VAULT_ID"
# 输出示例：vlt-yyyyMMddHHmmss-a1b2****e5
```

写入 `static_bearer` 凭据（以股票行情服务为例）。以下命令通过无回显输入读取 Wind API Key，再使用 `@file` 将密钥交给 ArkCLI：

```bash
old_umask=$(umask)
umask 077
WIND_KEY_FILE=$(mktemp)
umask "$old_umask"
trap 'rm -f "$WIND_KEY_FILE"' EXIT

IFS= read -r -s -p "Wind API Key: " WIND_API_KEY
printf '\n'
printf '%s' "$WIND_API_KEY" >"$WIND_KEY_FILE"
unset WIND_API_KEY

CREDENTIAL_ID=$(arkcli agent vault credentials create "$VAULT_ID" \
  --display-name "wind_stock_data" \
  --auth-type static_bearer \
  --mcp-server-url "https://mcp.wind.com.cn/vserver_stock_data/mcp/" \
  --token "@$WIND_KEY_FILE" \
  --format json \
  --transform "Result.Id" | tr -d '"')
export CREDENTIAL_ID

rm -f "$WIND_KEY_FILE"
trap - EXIT
printf 'Credential ID: %s\n' "$CREDENTIAL_ID"
```

API Key 不会出现在命令行参数、Shell 历史或 ArkCLI 结构化输出中。脚本只在请求期间保留权限为 `600` 的临时文件，并在结束时删除。

> **说明**

> 创建凭据时平台会立即对目标 MCP 服务做握手探测。创建成功（返回 `vcrd-` 开头的凭据 ID）即代表 Key 有效，等于免费得到一次同步校验。

> **说明**

> 生产使用建议给每个需要的 Wind MCP 服务各建一条凭据（每条对应一个 `mcp_server_url`），Agent 即可全域取数。本教程为保持最小可跑通，只挂股票行情服务 `vserver_stock_data`。

## 第 4 步：创建 Memory Store 并写入用户偏好

```Bash
STORE_ID=$(arkcli agent memory-store create \
  --name "cookbook-user-memory" \
  --description "投研偏好与输出约定" \
  --format json --transform "Result.Id" | tr -d '"')
echo "Memory Store: $STORE_ID"
# 输出示例：memstore-yyyyMMddHHmmss-a1b2****e5

arkcli agent memory-store memories create $STORE_ID \
  --path "/投研偏好.md" \
  --content "# 用户投研偏好
- **长期关注**：白酒、半导体行业
- **输出格式**：结论先行，正文不超过 300 字，关键数据用表格
- 风险提示必须单独成段" \
  --format json
```

> **说明**

> Memory Store 的内容不会自动注入模型上下文。请在 System Prompt 中明确要求 Agent 在开始任务前读取已挂载的投研偏好。

## 第 5 步：创建投研 Agent 并挂载 Wind MCP

挂 MCP 需要两处配置成对出现：`McpServers` 声明连接（名称 + URL），`Tools` 里的 `mcp_toolset` 按名称放行该服务的工具。System Prompt 写清三条规则：优先用 MCP 取数、先读记忆、标注数据来源。

将请求体写入 `cookbook-agent.json`：

```json
{
  "Name": "cookbook投研分析师",
  "Description": "Wind MCP + Memory 演示用投研 Agent",
  "Model": { "Id": "doubao-seed-2-1-pro-260628", "Speed": "standard" },
  "System": "你是一名 A 股投研分析师。规则：1) 行情、财务等结构化数据必须优先调用 wind_stock_data MCP 工具获取，单次调用单标的，日期格式 yyyyMMdd；2) 开始任务前使用 Memory 工具浏览已挂载的记忆库，读取其中的投研偏好文件，并严格遵循偏好与输出约定；3) 引用 Wind 数据时标注来源。",
  "McpServers": [
    {
      "Type": "url",
      "Name": "wind_stock_data",
      "Url": "https://mcp.wind.com.cn/vserver_stock_data/mcp/"
    }
  ],
  "Tools": [
    {
      "Type": "agent_toolset_20260916",
      "Name": "agent_toolset_20260916",
      "DefaultConfig": {
        "Enabled": true,
        "PermissionPolicy": { "Type": "always_allow" }
      }
    },
    {
      "Type": "mcp_toolset",
      "McpServerName": "wind_stock_data",
      "DefaultConfig": { "PermissionPolicy": { "Type": "always_allow" } }
    }
  ]
}
```

提交请求：

```Bash
AGENT_ID=$(arkcli agent agent create --file cookbook-agent.json \
  --format json --transform "Result.Id" | tr -d '"')
echo "Agent: $AGENT_ID"
# 输出示例：agent-yyyyMMddHHmmss-a1b2****e5
```

> **说明**

> 复杂配置建议整体走 `--file` 传 JSON 请求体，字段使用 arkcli 接受的 PascalCase。`--tool @文件名` 这种单参数文件引用语法不可用，会报 YAML 解析错误。

> **说明**

> `McpServers[].Name` 必须与 `mcp_toolset.McpServerName` 逐字一致；Vault 凭据则按 `mcp_server_url` 与这里的 `Url` 匹配注入。三处对齐，鉴权才能生效。

> **说明**

> `agent_toolset_20260916` 是内置工具集（`bash` / `read` / `write` / `edit` / `glob` / `grep` / `web_fetch` / `web_search`）。`Tools` 字段是全量替换语义：只要显式传了 `Tools`，就必须把内置工具集和 `mcp_toolset` 放在同一个数组里，否则 Agent 会失去内置工具。

将返回的 ID 记录为 `AGENT_ID`。

## 第 6 步：创建 Session 并一次挂上 Vault 与 Memory

```Bash
SESSION_ID=$(arkcli agent session create \
  --agent-id $AGENT_ID \
  --environment-id $ENVIRONMENT_ID \
  --vault-ids $VAULT_ID \
  --resource '[{"Type": "memory_store", "MemoryStoreId": "'"$STORE_ID"'", "Access": "read_only"}]' \
  --title "cookbook-invest-session" \
  --format json --transform "Result.Id" | tr -d '"')
echo "Session: $SESSION_ID"
# 输出示例：sesn-yyyyMMddHHmmss-a1b2****e5
```

> **说明**

> `--resource` 里的字段名必须使用 PascalCase（`MemoryStoreId`）。写成 snake_case（`memory_store_id`）字段会被静默丢弃，报错 `resources[0].memory_store_id is required`：报错信息用的是 snake_case，容易造成混淆。

## 第 7 步：下发投研任务并持续接收事件

Session 创建后处于就绪状态，不会自动执行任务。使用 `--stream` 发送 `user.message`，让 ArkCLI 在同一条命令中持续接收事件，并通过事件位置补偿发送与建连之间的事件：

```Bash
arkcli agent session events send $SESSION_ID \
  --type user.message \
  --text "查询贵州茅台（600519.SH）最新行情数据，并按我的偏好写一份简评，保存为 /mnt/session/outputs/report.md" \
  --stream \
  --no-event-deltas \
  --format json
```

不要先执行不带等待参数的 `events send`，再单独启动 `+tail`。两个命令之间存在监听空窗，容易让终端漏掉任务开始阶段的事件。

## 第 8 步：回查执行过程

### 方式一：继续观察已有 Session

```Bash
arkcli +tail $SESSION_ID
```

第 7 步的 `--stream` 已覆盖本轮实时观测。只有需要在另一个终端继续观察已有 Session 时，才使用 `+tail`。

### 方式二：结构化拉取历史事件

```Bash
arkcli agent session events list $SESSION_ID --limit 100 --format json
```

主要事件类型：

| 事件类型                                              | 含义                                             |
| ----------------------------------------------------- | ------------------------------------------------ |
| `agent.thinking`                                      | Agent 思考中（信号级事件）                       |
| `agent.tool_use` / `agent.tool_result`                | 内置工具调用与结果（`bash`、`read`、`write` 等） |
| `agent.mcp_tool_use` / `agent.mcp_tool_result`        | MCP 工具调用与结果，观察 Wind 取数就看它         |
| `agent.message`                                       | Agent 返回的文本消息                             |
| `span.model_request_start` / `span.model_request_end` | 一次模型请求的起止，`end` 携带 token 用量        |
| `session.status_idle`                                 | 本轮任务结束                                     |

一次成功任务的典型事件轨迹：

```Text
user.message        查询贵州茅台最新行情，按我的偏好写一份简评
agent.tool_use      读取已挂载的投研偏好
agent.tool_result   返回已保存的偏好内容
agent.mcp_tool_use  wind_stock_data/get_stock_price_indicators               -- Wind 取数（Vault 注入鉴权）
agent.mcp_tool_use  wind_stock_data/get_stock_price_indicators
agent.tool_use      write: /mnt/session/outputs/report.md                    -- 按偏好写入报告
agent.message       已按你的投研偏好完成，保存至 /mnt/session/outputs/report.md
session.status_idle
```

> **说明**

> 若 `--stream`、`+tail` 或 `events stream` 出现 awaiting headers 超时，不影响任务在云端执行，改用 `events list` 轮询同一个 Session，避免重复发送原任务。

## 第 9 步：取回分析报告

Agent 写入沙箱的产物会自动登记到 Files API，按 Session 维度可查：

```Bash
arkcli agent file list \
  --session-id $SESSION_ID \
  --purpose agent \
  --format json
# 返回示例：{"filename": "report.md", "id": "file-yyyyMMddHHmmss-a1b2*", "bytes": 1341, "status": "active"}
```

> **说明**

> `file list` 默认按 `--purpose user_data` 过滤，而 Agent 生成的产物 `purpose` 是 `agent`。不带 `--purpose agent` 参数会得到空列表，误以为没有产物。

拿到 `file list` 输出中的文件 ID 后，可以直接下载到本地：

```Bash
arkcli agent file download <FILE_ID> --output ./report.md
```

本示例使用方舟公共 TOS，需要在平台 TTL 到期前下载报告。需要长期保留报告时，为 Environment 配置自己的 TOS Bucket，并在 TOS 中管理对象生命周期。

## 第 10 步：清理资源

确认报告已转存后，按依赖顺序清理本次创建的资源。Agent 与 Environment 通常留作复用，本教程为演示做完整清理：

```Bash
arkcli agent session delete $SESSION_ID --yes
arkcli agent vault credentials delete $VAULT_ID $CREDENTIAL_ID --yes
arkcli agent vault delete $VAULT_ID --yes
arkcli agent memory-store delete $STORE_ID --yes
arkcli agent agent delete $AGENT_ID --yes
arkcli agent env delete $ENVIRONMENT_ID --yes
```

> **注意**

> 只删除本次创建、且记录了精确 ID 的资源。切勿按名称模糊匹配批量删除：企业账号下的资源可能被多人或多系统共享，误删不可恢复。删除类命令在非交互环境（脚本或 CI）中不带 `--yes` 时会返回 `requires_confirmation` 而不执行，这是有意的安全设计。

## 完整执行顺序

1. 安装 arkcli 并完成 `arkcli auth login volc-sso`（控制面需 SSO，数据面用 API Key）。

2. 创建 Environment（显式带 `Networking`）。

3. 创建 Vault，写入 Wind 的 `static_bearer` 凭据（创建即校验 Key）。

4. 创建 Memory Store，写入用户偏好文件。

5. 用 `--file` 传 PascalCase 请求体创建 Agent（内置工具集 + `mcp_toolset` 同数组）。

6. **创建 Session**：使用 `--vault-ids` 挂 Vault，使用 `--resource`（PascalCase）以 `read_only` 权限挂载 Memory。

7. 使用 `events send --stream` 下发 `user.message`，持续观测到 `session.status_idle`。

8. 需要恢复观测时，使用 `+tail` 或 `events list` 回查同一个 Session。

9. `file list --session-id ... --purpose agent` 取回产物并转存。

10. 按精确 ID 清理临时资源。

## 进阶方向

- **全域数据**：给需要的 MCP 服务各建一条 Vault 凭据并全部挂到 Agent，覆盖更多数据面。

- **领域技能**：把 MCP 路由规则、参数契约、指标词典打包成自定义 Skill（`arkcli agent skill create --zip`）挂给 Agent，取数精准度更高。

- **多智能体**：通过 `Multiagent` 配置把个股研究员、行业分析师、宏观经济学家组成 coordinator 协作团队，详情请参见 [用多智能体团队生成定制销售提案](https://ark.volcengine.com/region:cn-beijing/docs/build-multi-agent-proposal-team) 。

- **工程化**：应用后端可以按需改用对应 REST API，配合调度器与推送渠道构建完整投研平台。

> **说明**

> 方舟按 token、沙箱时长与工具调用计费，第三方 MCP 服务按其自身计费策略结算。单次复杂投研任务可消耗数百 K input tokens，请留意用量。所有产出仅供参考，不构成投资建议。

<a id="doc-2608630"></a>

---

## Custom Tool 使用教程

> 来源：[https://docs.volcengine.com/docs/82379/2608630?lang=zh](https://docs.volcengine.com/docs/82379/2608630?lang=zh)

Managed Agent（MA）支持内置工具、Custom Tool 和 MCP 工具。工具类型和基础配置请参见 [Tools](https://ark.volcengine.com/region:cn-beijing/docs/tools)。

内置工具适合在托管 sandbox 中执行文件读写、命令执行、网页检索等操作；Custom Tool 适合将少量业务函数交给 Agent 调用；MCP 工具适合接入已经按 MCP 协议封装的外部能力。

在企业应用中，开发者通常还需要让 Agent 调用业务系统中的专用操作，例如查询订单、创建工单、调用库存系统、访问内网风控接口，或触发企业已有的图像、视频、数据处理服务。如果这些能力都通过 MCP server 接入，需要额外部署服务、维护 HTTP endpoint 和鉴权链路；如果让 Agent 直接通过命令行调用内部接口，则缺少稳定的参数 schema、权限边界和结果格式约束。

Custom Tool 用于解决这类“将少量业务函数交给 Agent 调用”的场景。开发者只需要在 Agent 中声明工具名称、用途和输入 schema，运行时由业务侧接收工具调用事件、执行真实业务逻辑，并将工具结果回传给 Session。Agent 可以基于工具结果继续推理和回复用户。

本文先通过订单查询演示可直接执行的最小事件闭环，再通过 4 个多媒体示例说明如何声明工具、触发调用和回传结果：

- 查询订单并回传确定性结果

- Custom Tool 生图

- 多图 Base64 回传

- 使用 File ID 作为参考素材生视频

- 查询视频任务并理解视频内容

## 前提条件

你需要准备：

- 已开通 Managed Agent，并已获取可用的 API Key。

- 已准备 Agent 使用的模型。

- 已创建云环境，并将其 ID 配置到 `ENVIRONMENT_ID`。

- 本地已安装 `curl` 7.76.0 或更高版本，以及 `jq`。

- 已明确需要暴露给 Agent 的业务操作，包括操作名称、用途、输入参数、返回结果和错误处理方式。

- 已准备业务侧执行逻辑。该逻辑可以运行在你的服务端、内部系统或任务队列中，用于接收工具调用事件、执行实际操作，并向 Session 回传工具结果。

- 如果工具需要访问内部系统，请提前配置鉴权、权限控制、审计日志和超时策略。

将 API Key、Base URL 和环境 ID 配置为环境变量，后续命令直接复用：

```Bash
export ARK_API_KEY="你的 API Key"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
export ENVIRONMENT_ID="你的云环境 ID"
```

## 使用流程

使用 Custom Tool 的一般流程如下：

1. **声明工具**：创建 Agent 时，在 `tools` 中添加 `type: custom` 的工具，填写 `name`、`description` 和 `input_schema`。

2. **创建 Session**：基于该 Agent 创建 Session。

3. **建立事件流**：订阅 Session SSE，并等待服务端返回 `: ready`。

4. **发送用户消息**：向 Session 发送 `user.message`。

5. **接收工具调用事件**：当 Agent 判断需要调用自定义工具时，Session 事件流中会出现 `agent.custom_tool_use` 事件。该事件包含工具名称、工具输入参数和事件 ID。

6. **等待 Session 暂停**：Session 随后进入 `idle`，并发出 `session.status_idle` 事件。该事件的 `stop_reason.type` 为 `requires_action`，`stop_reason.event_ids` 中包含需要业务侧处理的事件 ID。

7. **执行业务逻辑**：业务侧根据 `agent.custom_tool_use` 的 `name` 和 `input` 执行对应操作。

8. **回传工具结果**：业务侧发送 `user.custom_tool_result` 事件，使用 `custom_tool_use_id` 关联第 5 步中的工具调用事件 ID。

9. **继续运行**：所有阻塞事件处理完成后，Session 从 `idle` 切回 `running`。业务侧继续监听，直到收到 `session.status_idle` 且 `stop_reason.type=end_turn`。

10. **清理测试资源**：完成验证后，按 Session、Agent 的顺序删除本教程创建的资源。

如果 `stop_reason.event_ids` 中包含多个事件 ID，需要为每个阻塞事件回传结果。建议将同一轮阻塞事件对应的多个 `user.custom_tool_result` 放在同一个 `events` 数组中发送。

## 声明自定义工具

自定义工具通过 Agent 的 `tools` 字段声明。每个工具至少包含以下字段：

| 字段           | 类型   | 说明                                                                 |
| -------------- | ------ | -------------------------------------------------------------------- |
| `type`         | String | 固定为 `custom`。                                                    |
| `name`         | String | 工具名称。建议使用英文字母、数字、下划线或连字符，便于模型稳定引用。 |
| `description`  | String | 工具用途、适用条件和限制。模型会根据该描述判断何时调用工具。         |
| `input_schema` | Object | 定义模型生成工具入参时参考的 JSON Schema。                           |

声明工具时，建议遵循以下原则：

- `description` 明确说明工具应该在什么场景下使用，以及不应该在什么场景下使用。

- `input_schema` 只暴露业务必要参数，不暴露 API Key、内部服务地址等敏感配置。

- 对枚举值、数字范围、必填字段和 `additionalProperties` 做明确约束。

- 工具返回值保持结构化，便于 Agent 判断是否成功、是否需要重试，以及如何向用户解释结果。

以下示例显式关闭内置工具集，避免主 Agent 在只配置自定义工具时回退启用全部内置工具。响应示例仅展示与流程相关的关键字段，实际响应字段以 API 返回为准。

```Bash
AGENT_RESPONSE=$(curl -sS --fail-with-body "https://ark.cn-beijing.volces.com/api/v3/agents" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "CustomToolDemo",
    "model": {
      "id": "doubao-seed-2-2-turbo-261215"
    },
    "system": "你是一个可以调用业务工具的助手。需要外部业务能力时，调用已声明的自定义工具。不要编造工具结果。",
    "tools": [
      {
        "type": "agent_toolset_20260916",
        "default_config": {
          "enabled": false,
          "permission_policy": {
            "type": "always_allow"
          }
        }
      },
      {
        "type": "custom",
        "name": "query_order",
        "description": "根据订单 ID 查询订单状态。仅当用户要求查询订单信息时使用。",
        "input_schema": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string",
              "description": "订单 ID。"
            }
          },
          "required": ["order_id"],
          "additionalProperties": false
        }
      }
    ]
  }') || exit 1

jq . <<<"$AGENT_RESPONSE" || exit 1
AGENT_ID=$(jq -er '.id' <<<"$AGENT_RESPONSE") || exit 1
export AGENT_ID
printf 'Agent ID: %s\n' "$AGENT_ID"
```

响应示例：

```Plain Text
{
  "id": "agent-yyyyMMddHHmmss-a1b2****e5",
  "type": "agent",
  "created_at": "2026-07-29T15:30:10Z",
  "name": "CustomToolDemo",
  "model": {
    "id": "doubao-seed-2-2-turbo-261215"
  }
}
```

## 创建 Session

```Bash
SESSION_RESPONSE=$(curl -sS --fail-with-body \
  "https://ark.cn-beijing.volces.com/api/v3/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "'"$AGENT_ID"'",
    "environment_id": "'"$ENVIRONMENT_ID"'",
    "title": "Custom Tool 演示"
  }')

SESSION_ID=$(jq -er '.id' <<<"$SESSION_RESPONSE")
export SESSION_ID
printf 'Session ID: %s\n' "$SESSION_ID"
```

响应示例：

```Plain Text
{
  "id": "sesn-yyyyMMddHHmmss-a1b2****e5",
  "type": "session",
  "agent": "agent-yyyyMMddHHmmss-a1b2****e5",
  "environment_id": "env-yyyyMMddHHmmss-a1b2****e5",
  "status": "idle"
}
```

## 运行最小可执行闭环

以下函数从空 Session 开始完成一次 `query_order` 调用。函数先建立 SSE 并等待 `: ready`，再发送消息；收到 `requires_action` 后，它使用真实 `stop_reason.event_ids` 找到对应的 `agent.custom_tool_use`，生成确定性的订单查询结果，批量回传 `user.custom_tool_result`，最后等待 `end_turn`：

```Bash
run_query_order_turn() (
  local session_id="$1"
  local user_text="${2:-查询订单 ORDER-1001 的状态。}"
  local stream_dir
  local stream_pipe
  local stream_pid=""
  local stream_ready=false
  local pending_file
  local line
  local data
  local event_type
  local stop_reason
  local pending_id
  local tool_event
  local tool_name
  local order_id
  local result_text
  local result_event
  local result_events
  local result_payload
  local message_count=0
  local turn_done=false
  local result_code=1

  : "${ARK_BASE_URL:?Set ARK_BASE_URL before calling run_query_order_turn}"
  : "${ARK_API_KEY:?Set ARK_API_KEY before calling run_query_order_turn}"
  : "${session_id:?Pass a Session ID as the first argument}"
  command -v curl >/dev/null || {
    printf 'curl is required.\n' >&2
    return 1
  }
  command -v jq >/dev/null || {
    printf 'jq is required.\n' >&2
    return 1
  }

  stream_dir=$(mktemp -d) || return 1
  stream_pipe="$stream_dir/events"
  pending_file="$stream_dir/pending.ndjson"
  : >"$pending_file"
  mkfifo "$stream_pipe" || {
    rm -rf "$stream_dir"
    return 1
  }

  cleanup_stream() {
    exec 3<&- || true
    if [[ -n $stream_pid ]] && kill -0 "$stream_pid" 2>/dev/null; then
      kill "$stream_pid" 2>/dev/null || true
    fi
    if [[ -n $stream_pid ]]; then
      wait "$stream_pid" 2>/dev/null || true
    fi
    rm -rf "$stream_dir"
  }
  trap cleanup_stream EXIT

  curl -sS -N --fail-with-body --max-time 600 \
    "$ARK_BASE_URL/sessions/$session_id/events/stream" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Accept: text/event-stream" >"$stream_pipe" &
  stream_pid=$!
  exec 3<"$stream_pipe"

  while IFS= read -r line <&3; do
    line=${line%$'\r'}
    if [[ $line == ": ready" ]]; then
      stream_ready=true
      break
    fi
  done
  if [[ $stream_ready != true ]]; then
    printf 'SSE stream closed before it was ready.\n' >&2
    return 1
  fi

  curl -sS --fail-with-body --connect-timeout 5 --max-time 30 \
    "$ARK_BASE_URL/sessions/$session_id/events" \
    -H "Authorization: Bearer $ARK_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$(jq -nc --arg text "$user_text" \
      '{events: [{type: "user.message", content: [{type: "text", text: $text}]}]}')" \
    >/dev/null || return 1

  while IFS= read -r line <&3; do
    line=${line%$'\r'}
    [[ $line == data:* ]] || continue
    data=${line#data:}
    data=${data# }
    event_type=$(jq -r '.type // empty' <<<"$data" 2>/dev/null || true)

    case "$event_type" in
      agent.custom_tool_use)
        jq -c . <<<"$data" >>"$pending_file"
        printf '[tool] %s\n' "$(jq -r '.name // "unknown"' <<<"$data")"
        ;;
      agent.message)
        jq -r '.content[]? | select(.type == "text") | .text' <<<"$data"
        message_count=$((message_count + 1))
        ;;
      session.status_idle)
        stop_reason=$(jq -r '.stop_reason.type // empty' <<<"$data")
        case "$stop_reason" in
          requires_action)
            result_events='[]'
            while IFS= read -r pending_id; do
              [[ -n $pending_id ]] || continue
              tool_event=$(jq -sc --arg id "$pending_id" \
                'map(select(.id == $id)) | last // empty' "$pending_file")
              if [[ -z $tool_event ]]; then
                printf 'Missing custom tool event: %s\n' "$pending_id" >&2
                return 1
              fi

              tool_name=$(jq -r '.name // empty' <<<"$tool_event")
              if [[ $tool_name != "query_order" ]]; then
                printf 'Unsupported custom tool: %s\n' "$tool_name" >&2
                return 1
              fi

              order_id=$(jq -er '.input.order_id' <<<"$tool_event") || return 1
              result_text=$(jq -nc --arg order_id "$order_id" \
                '{order_id: $order_id, status: "shipped", carrier: "Example Express"}')
              result_event=$(jq -nc \
                --arg id "$pending_id" \
                --arg text "$result_text" \
                '{
                  type: "user.custom_tool_result",
                  custom_tool_use_id: $id,
                  is_error: false,
                  content: [{type: "text", text: $text}]
                }')
              result_events=$(jq -nc \
                --argjson current "$result_events" \
                --argjson event "$result_event" \
                '$current + [$event]')
            done < <(jq -r '.stop_reason.event_ids[]?' <<<"$data")

            if [[ $(jq 'length' <<<"$result_events") -eq 0 ]]; then
              printf 'requires_action did not include event IDs.\n' >&2
              return 1
            fi

            result_payload=$(jq -nc --argjson events "$result_events" \
              '{events: $events}')
            curl -sS --fail-with-body --connect-timeout 5 --max-time 30 \
              "$ARK_BASE_URL/sessions/$session_id/events" \
              -H "Authorization: Bearer $ARK_API_KEY" \
              -H "Content-Type: application/json" \
              -d "$result_payload" >/dev/null || return 1
            ;;
          end_turn)
            if ((message_count == 0)); then
              printf 'The turn ended without an agent.message event.\n' >&2
              result_code=5
            else
              result_code=0
            fi
            turn_done=true
            break
            ;;
          retries_exhausted)
            result_code=3
            turn_done=true
            break
            ;;
          *)
            printf 'Unknown session.status_idle stop_reason: %s\n' "$stop_reason" >&2
            result_code=5
            turn_done=true
            break
            ;;
        esac
        ;;
      session.status_terminated)
        result_code=4
        turn_done=true
        break
        ;;
      session.error)
        jq -r '"[error] \(.error.type // "unknown_error"): \(.error.message // "")"' \
          <<<"$data" >&2
        ;;
    esac
  done

  if [[ $turn_done != true ]]; then
    printf 'SSE stream closed before the turn finished.\n' >&2
    return 1
  fi
  return "$result_code"
)
```

运行函数：

```bash
run_query_order_turn "$SESSION_ID" "查询订单 ORDER-1001 的状态。"
```

正常完成时，函数输出 Agent 的最终回复并返回状态码 `0`。返回 `3` 表示本轮重试耗尽，返回 `4` 表示 Session 已终止。SSE 在终态前断开时，函数返回非零状态，不会把断流当作成功。

> **说明**

> 本节用固定订单结果演示业务侧执行器。接入真实系统时，只替换函数中 `query_order` 的业务查询逻辑，保留 `: ready`、`requires_action.event_ids`、`custom_tool_use_id` 和 `end_turn` 的处理顺序。

## 场景一：Custom Tool 生图

本场景演示如何通过 Custom Tool 接入企业已有的生图服务。完整链路包括：声明 `generate_image` 工具、创建 Agent 和 Session、发送用户消息、接收工具调用事件、执行生图逻辑并回传图片结果。

以下多媒体场景聚焦工具 Schema 和结果格式，只展示事件 payload。实际执行时，沿用 [运行最小可执行闭环](https://www.volcengine.com/docs/82379/2608630#run-minimal-loop) 中的 SSE 循环，并替换业务处理逻辑。不要在尚未收到 `: ready` 时单独执行发送消息的 cURL。

创建 Agent 时，在 `tools` 中声明生图工具：

```json
{
  "type": "custom",
  "name": "generate_image",
  "description": "调用业务侧生图服务生成图片。当用户明确要求创建、绘制或生成图片时使用；不要用于回答纯文本问题。prompt 需要描述主体、场景、风格和关键约束；size 决定输出尺寸；n 决定返回图片数量。",
  "input_schema": {
    "type": "object",
    "properties": {
      "prompt": {
        "type": "string",
        "description": "完整的生图提示词。"
      },
      "size": {
        "type": "string",
        "description": "输出尺寸，例如 2048x2048。"
      },
      "watermark": {
        "type": "boolean",
        "description": "是否添加水印。"
      },
      "n": {
        "type": "integer",
        "minimum": 1,
        "maximum": 4,
        "description": "返回图片数量。"
      }
    },
    "required": ["prompt"],
    "additionalProperties": false
  }
}
```

创建包含该工具的 Agent 并创建 Session 后，发送生图请求：

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.message",
        "content": [
          {
            "type": "text",
            "text": "生成一张 2048x2048 的产品海报：一只透明玻璃咖啡杯放在木质桌面上，清晨自然光，背景有浅景深绿植，干净商业摄影风格。"
          }
        ]
      }
    ]
  }'
```

模型产生 `agent.custom_tool_use`：

```json
{
  "id": "sevt-yyyyMMddHHmmss-a1b2****e5",
  "type": "agent.custom_tool_use",
  "name": "generate_image",
  "input": {
    "prompt": "透明玻璃咖啡杯放在木质桌面上，清晨自然光，背景有浅景深绿植，干净商业摄影风格，产品海报构图",
    "size": "2048x2048",
    "watermark": true,
    "n": 1
  }
}
```

随后 Session 进入 `idle`，`stop_reason.type` 为 `requires_action`：

```json
{
  "id": "sevt-yyyyMMddHHmmss-a1b2****e5",
  "type": "session.status_idle",
  "stop_reason": {
    "type": "requires_action",
    "event_ids": ["sevt-yyyyMMddHHmmss-a1b2****e5"]
  }
}
```

业务侧执行器调用生图服务，并回传工具结果：

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.custom_tool_result",
        "custom_tool_use_id": "sevt-yyyyMMddHHmmss-a1b2****e5",
        "is_error": false,
        "content": [
          {
            "type": "text",
            "text": "{\"ok\":true,\"image_count\":1,\"delivery\":\"base64\",\"request_id\":\"req-20260729153215-****\",\"usage\":{\"generated_images\":1}}"
          },
          {
            "type": "image",
            "source": {
              "type": "base64",
              "media_type": "image/png",
              "data": "iVBORw0KGgoAAAANSUhEUgAA...****"
            }
          }
        ]
      }
    ]
  }'
```

模型拿到结果后即可回复用户，例如：

```json
{
  "type": "agent.message",
  "content": [
    {
      "type": "text",
      "text": "图片已生成，画面为清晨自然光下的玻璃咖啡杯产品海报。"
    }
  ]
}
```

## 场景二：多图 Base64 回传

本场景演示一个工具调用返回多个多模态内容块。可以复用场景一中的 `generate_image` 工具声明，但需要在 `input_schema` 中为 `n` 设置合理范围，例如 `minimum: 1`、`maximum: 4`。

创建包含该工具的 Agent 和 Session 后，用户可以要求一次生成多张图片：

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.message",
        "content": [
          {
            "type": "text",
            "text": "为同一个智能音箱生成 3 张电商主图，分别展示正面、45 度角和使用场景。"
          }
        ]
      }
    ]
  }'
```

Agent 生成的工具调用事件示例如下：

```json
{
  "id": "sevt-yyyyMMddHHmmss-a1b2****e5",
  "type": "agent.custom_tool_use",
  "name": "generate_image",
  "input": {
    "prompt": "同一个智能音箱的 3 张电商主图，白色背景，柔和阴影，分别展示正面、45 度角和使用场景",
    "size": "2048x2048",
    "watermark": true,
    "n": 3
  }
}
```

回传结果时，文本块只放机器可读摘要，不重复塞入 Base64；每张图独立使用一个 `image/base64` 内容块：

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.custom_tool_result",
        "custom_tool_use_id": "sevt-yyyyMMddHHmmss-a1b2****e5",
        "is_error": false,
        "content": [
          {
            "type": "text",
            "text": "{\"ok\":true,\"image_count\":3,\"delivery\":\"base64\",\"request_ids\":[\"req-20260729154011-****\",\"req-20260729154018-****\",\"req-20260729154025-****\"],\"usage\":{\"generated_images\":3}}"
          },
          {
            "type": "image",
            "source": {
              "type": "base64",
              "media_type": "image/png",
              "data": "iVBORw0KGgoAAAANSUhEUgAA...image_1...****"
            }
          },
          {
            "type": "image",
            "source": {
              "type": "base64",
              "media_type": "image/png",
              "data": "iVBORw0KGgoAAAANSUhEUgAA...image_2...****"
            }
          },
          {
            "type": "image",
            "source": {
              "type": "base64",
              "media_type": "image/png",
              "data": "iVBORw0KGgoAAAANSUhEUgAA...image_3...****"
            }
          }
        ]
      }
    ]
  }'
```

这种结构有两个好处：

- 文本 JSON 便于 Agent 判断工具是否成功、生成了几张图、是否需要重试。

- 原生 `image` 内容块便于模型直接消费图像模态，不需要从文本中解析大段 Base64。

## 场景三：File ID 参考生视频

本场景演示如何让 Custom Tool 接收 File ID，并由业务侧把文件解析为视频生成服务可读取的参考素材。适用于参考图、参考视频、参考音频等素材已经通过 Files API 上传的场景。

创建 Agent 时，声明 `generate_video` 工具；本场景后续还要查询异步任务，因此同一个 Agent 中还需同时声明 `get_video_task` 工具（声明方式见 [场景四](https://www.volcengine.com/docs/82379/2608630#scenario-four-get-video-task)）：

```json
{
  "type": "custom",
  "name": "generate_video",
  "description": "提交异步生视频任务。当用户要求生成视频、基于参考素材生成视频或图生视频时使用。调用成功只表示任务已提交；需要通过 get_video_task 查询完成状态。",
  "input_schema": {
    "type": "object",
    "properties": {
      "prompt": {
        "type": "string",
        "description": "视频提示词，描述主体、动作、场景、镜头和风格。"
      },
      "model": {
        "type": "string",
        "description": "生视频模型 ID 或 Endpoint ID。"
      },
      "reference_image_sources": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "type": {
              "type": "string",
              "enum": ["url", "file", "tos"]
            },
            "url": {
              "type": "string"
            },
            "file_id": {
              "type": "string"
            },
            "tos_uri": {
              "type": "string"
            }
          },
          "required": ["type"],
          "additionalProperties": false
        },
        "description": "参考图片来源列表。"
      },
      "duration": {
        "type": "integer",
        "description": "视频时长，单位秒。"
      },
      "ratio": {
        "type": "string",
        "description": "画面比例，例如 16:9、9:16、1:1。"
      },
      "wait_for_completion": {
        "type": "boolean",
        "description": "是否等待任务完成后再回传工具结果。"
      }
    },
    "additionalProperties": false
  }
}
```

创建包含该工具的 Agent 和 Session 后，用户可以在消息中引用 File ID：

用户请求：

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.message",
        "content": [
          {
            "type": "text",
            "text": "用 file-yyyyMMddHHmmss-a1b2* 这张参考图生成一个 5 秒 16:9 视频：杯子旁边的蒸汽缓慢升起，镜头轻微推进，清晨暖光。"
          }
        ]
      }
    ]
  }'
```

模型调用 `generate_video`：

```json
{
  "id": "sevt-yyyyMMddHHmmss-a1b2****e5",
  "type": "agent.custom_tool_use",
  "name": "generate_video",
  "input": {
    "model": "doubao-seedance-2-0-260128",
    "prompt": "参考图中的杯子保持主体一致，蒸汽缓慢升起，镜头轻微推进，清晨暖光，商业摄影质感",
    "reference_image_sources": [
      {
        "type": "file",
        "file_id": "file-yyyyMMddHHmmss-a1b2*"
      }
    ],
    "duration": 5,
    "ratio": "16:9",
    "wait_for_completion": false
  }
}
```

业务侧执行器可以把 File ID 解析为视频生成服务可访问的素材，再提交异步任务。首次回传通常只表示任务已受理：

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.custom_tool_result",
        "custom_tool_use_id": "sevt-yyyyMMddHHmmss-a1b2****e5",
        "is_error": false,
        "content": [
          {
            "type": "text",
            "text": "{\"ok\":true,\"task_id\":\"cgt-20260729160142-****\",\"model\":\"doubao-seedance-2-0-260128\",\"status\":\"queued\",\"video_url\":null}"
          }
        ]
      }
    ]
  }'
```

用户稍后查询任务：

```json
{
  "id": "sevt-yyyyMMddHHmmss-a1b2****e5",
  "type": "agent.custom_tool_use",
  "name": "get_video_task",
  "input": {
    "task_id": "cgt-20260729160142-****",
    "model": "doubao-seedance-2-0-260128"
  }
}
```

任务完成时的回传示例：

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.custom_tool_result",
        "custom_tool_use_id": "sevt-yyyyMMddHHmmss-a1b2****e5",
        "is_error": false,
        "content": [
          {
            "type": "text",
            "text": "{\"ok\":true,\"task_id\":\"cgt-20260729160142-****\",\"model\":\"doubao-seedance-2-0-260128\",\"status\":\"succeeded\",\"video_url\":\"https://example-cdn.volces.com/video/cgt-20260729160142-****.mp4\",\"usage\":{\"duration\":5}}"
          }
        ]
      }
    ]
  }'
```

视频结果建议以文本 JSON 返回 `video_url`。当前不要把 MP4 二进制作为 `document/base64` 塞回 Tool Result；这会显著放大事件体积，也可能无法被模型消费层按视频模态解析。

## 场景四：查询并理解视频

本场景演示如何把异步任务查询和后续视频理解串联起来。查询任务和理解视频内容是两个动作：

1. `get_video_task` 负责确认任务状态，并拿到 `video_url`。

2. 内置多模态或视频理解工具负责读取 `video_url` 并总结画面内容。

创建 Agent 时，声明任务查询工具：

```json
{
  "type": "custom",
  "name": "get_video_task",
  "description": "查询异步视频任务。当用户要求查看视频生成进度、确认任务是否完成或获取视频结果时使用。任务未完成时只能说明仍在生成；任务成功且包含 video_url 时，才能说明视频已完成。",
  "input_schema": {
    "type": "object",
    "properties": {
      "task_id": {
        "type": "string",
        "description": "视频任务 ID。"
      },
      "model": {
        "type": "string",
        "description": "创建任务时使用的模型 ID，可省略。"
      }
    },
    "required": ["task_id"],
    "additionalProperties": false
  }
}
```

创建包含该工具的 Agent 和 Session 后，用户请求查询并理解视频：

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/sessions/<SESSION_ID>/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "type": "user.message",
        "content": [
          {
            "type": "text",
            "text": "查询任务 cgt-20260729160142-****。如果视频已经完成，请理解视频内容并总结镜头、主体动作和视觉风格。"
          }
        ]
      }
    ]
  }'
```

模型先调用 `get_video_task`：

```json
{
  "id": "sevt-yyyyMMddHHmmss-a1b2****e5",
  "type": "agent.custom_tool_use",
  "name": "get_video_task",
  "input": {
    "task_id": "cgt-20260729160142-****",
    "model": "doubao-seedance-2-0-260128"
  }
}
```

业务侧执行器回传视频 URL：

```json
{
  "events": [
    {
      "type": "user.custom_tool_result",
      "custom_tool_use_id": "sevt-yyyyMMddHHmmss-a1b2****e5",
      "is_error": false,
      "content": [
        {
          "type": "text",
          "text": "{\"ok\":true,\"task_id\":\"cgt-20260729160142-****\",\"model\":\"doubao-seedance-2-0-260128\",\"status\":\"succeeded\",\"video_url\":\"https://example-cdn.volces.com/video/cgt-20260729160142-****.mp4\"}"
        }
      ]
    }
  ]
}
```

接下来，Agent 应使用环境中可用的内置视频理解能力读取该 `video_url`。如果您的环境把该能力暴露为内置工具，可以在 Agent 的 system prompt 中明确要求：

```text
当 get_video_task 返回 status=succeeded 且包含 video_url，并且用户要求理解视频内容时，继续调用环境中可用的内置多模态或视频理解工具读取 video_url；不要仅凭 prompt 或 task_id 猜测视频内容。
```

最终回复示例：

```json
{
  "type": "agent.message",
  "content": [
    {
      "type": "text",
      "text": "任务已完成。视频主体是一只透明玻璃咖啡杯，蒸汽从杯口缓慢升起；镜头从中景轻微推进到近景，背景绿植保持浅景深虚化，整体是清晨暖光下的干净商业摄影风格。"
    }
  ]
}
```

如果当前环境没有视频理解内置工具，Agent 应说明只能确认 `video_url` 已生成，不能声称已经理解视频画面。

## 业务侧执行器参考逻辑

业务侧执行器需要维护一个待处理工具调用表。收到 `agent.custom_tool_use` 时先记录事件；收到 `session.status_idle` 且 `stop_reason.type` 为 `requires_action` 时，按 `event_ids` 找到对应工具调用，执行并批量回传。

```python
pending = {}

def process_event(event):
    event_type = event.get("type")

    if event_type == "agent.custom_tool_use":
        pending[event["id"]] = event
        return

    if event_type != "session.status_idle":
        return

    stop_reason = event.get("stop_reason") or {}
    if stop_reason.get("type") != "requires_action":
        return

    results = []
    for event_id in stop_reason.get("event_ids", []):
        tool_event = pending.pop(event_id)
        result = execute_custom_tool(tool_event)
        results.append({
            "type": "user.custom_tool_result",
            "custom_tool_use_id": event_id,
            "is_error": not result["ok"],
            "content": to_tool_result_content(result),
        })

    post_session_events({"events": results})
```

## 清理测试资源

完成教程并确认不再使用本次创建的 Agent 后，使用创建响应中保存的 `SESSION_ID` 和 `AGENT_ID` 清理测试资源。脚本先删除 Session，再删除 Agent：

```Bash
#!/usr/bin/env bash
set -euo pipefail

: "${ARK_API_KEY:?Set ARK_API_KEY before cleaning up tutorial resources}"
: "${SESSION_ID:?Set SESSION_ID to the Session created by this tutorial}"
: "${AGENT_ID:?Set AGENT_ID to the Agent created by this tutorial}"

ARK_BASE_URL="${ARK_BASE_URL:-https://ark.cn-beijing.volces.com/api/v3}"

curl -sS --fail-with-body -X DELETE \
  "$ARK_BASE_URL/sessions/$SESSION_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

curl -sS --fail-with-body -X DELETE \
  "$ARK_BASE_URL/agents/$AGENT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

echo "Deleted Session and Agent."
```

本节不删除前提条件中已有的云环境。该环境不是本教程创建的资源，可能仍被其他 Session 使用。

> **注意**

> 删除操作不可恢复。只使用本教程创建响应中保存的精确 `SESSION_ID` 和 `AGENT_ID`，不要按名称查找并批量删除资源。

## 常见问题

### `input_schema` 是否可以传字符串？

不可以。`input_schema` 必须以 JSON 对象传入，且顶层 `type` 仅支持 `object`。

### Custom Tool 名称有什么限制？

API 允许名称包含 1～128 个字符，只能使用英文字母、数字、下划线或连字符。为保证模型稳定引用，建议将名称控制在 1～64 个字符，例如 `generate_image`、`get_video_task`。

### 为什么视频结果只返回 `video_url`？

视频生成通常是异步任务，MP4 体积较大，直接作为 Tool Result 回传不适合。推荐返回文本 JSON，让 Agent、前端或后续内置视频理解工具通过 `video_url` 继续处理。

### 多个 Custom Tool 同时触发时怎么回传？

以 `stop_reason.event_ids` 为准。该数组里的所有工具调用都完成后，放在同一个 `events` 数组中批量发送：

```json
{
  "events": [
    {
      "type": "user.custom_tool_result",
      "custom_tool_use_id": "sevt-yyyyMMddHHmmss-a1b2****e5",
      "is_error": false,
      "content": [
        {
          "type": "text",
          "text": "{\"ok\":true,\"value\":\"alpha\"}"
        }
      ]
    },
    {
      "type": "user.custom_tool_result",
      "custom_tool_use_id": "sevt-yyyyMMddHHmmss-a1b2****e5",
      "is_error": false,
      "content": [
        {
          "type": "text",
          "text": "{\"ok\":true,\"value\":\"beta\"}"
        }
      ]
    }
  ]
}
```

### 调试建议

- 业务侧执行器先建立 SSE 并等待 `: ready`，再发送用户消息，避免错过 `requires_action`。

- 工具执行失败时也要回传 `user.custom_tool_result`，并设置 `is_error: true`。

- 不要在日志或文档中打印真实 API Key、完整签名 URL、完整 Base64 或未脱敏资源 ID。

- 生图和生视频后端建议使用独立的最小权限 API Key，便于审计和轮换。

<a id="doc-2702315"></a>

---

## 使用 Viking 知识库检索构建知识问答 Agent

> 来源：[https://docs.volcengine.com/docs/82379/2702315?lang=zh](https://docs.volcengine.com/docs/82379/2702315?lang=zh)

企业知识问答往往需要同时检索制度文档、产品资料、售后政策和视频教程等多种业务资料。你可以为 Agent 接入 Viking 知识库检索 Skill，让 Agent 基于这些资料回答问题，而不是只依赖模型自身知识。

本教程带你创建 Agent、绑定 Viking 知识库并配置提示词，再完成知识库鉴权、创建 Session，最后验证检索结果。

## 核心概念

- **`viking-knowledge-search`** ** Skill**：让 Agent 检索 Viking 知识库中的内容。需要基于企业资料、产品文档或视频内容回答问题时使用。

- **Viking API Key**：在 [Viking 知识库控制台](https://console.volcengine.com/vikingdb/knowledge/region:vdb-knowledge+cn-beijing/center/collection/list?projectName=default) 创建，可勾选多个知识库或知识服务，并限定 Agent 能访问的范围。

- **知识库 ID（** **`resource_id`** **）与文档 ID（** **`doc_id`** **）** ：需要精确指定知识库或文档时，在提示词中使用。在 [Viking 知识库控制台](https://console.volcengine.com/vikingdb/knowledge/region:vdb-knowledge+cn-beijing/center/collection/list?projectName=default) 打开目标知识库详情页，顶部 **ID** 即 `resource_id`；在详情页 **原始文档** 列表的 **文档名称 / ID** 列查看 `doc_id`（操作说明参见 [查看知识库详情](https://www.volcengine.com/docs/vector-database-vikingdb/viewing-know-ledge-base-details)）。

- **火山 API Key**：用于以 IAM 子账号身份访问 Viking 知识库。选择这种鉴权方式时，需要在该子账号下创建 API Key，并在 Credential 中将其配置为 `VOLC_API_KEY`。

- **Credential**：在 Credentials Vault 中保存 API Key，并限制密钥可以发送到哪些域名。

- **Environment**：承载 Agent 运行所需的环境配置。创建 Session 时需要选择对应的 Environment。

- **Session**：绑定 Agent、Credential 和 Environment，承载一次实际对话。

## 前提条件

开始前，完成以下准备：

- 已开通火山方舟 Managed Agents。

- 已开通 [Viking 知识库](https://console.volcengine.com/vikingdb/knowledge/region:vdb-knowledge+cn-beijing/center/collection/list?projectName=default) 。

- 已在 Viking 知识库中准备可检索的业务资料。

- 已准备具备 Viking 知识库访问权限的账号。

- 已确认 Viking 知识库与 Managed Agents 使用同一项目空间。

> **说明**

- > Viking 知识库与 Managed Agents 必须使用同一项目空间。开始配置前，分别检查两个产品页面当前选择的项目；如果项目不一致，Managed Agents 中无法找到目标知识库。

- > Viking API Key 和火山 API Key 选择一种配置。创建 Credential 时，变量名必须与所选鉴权方式匹配。

## 步骤 1 · 创建 Agent

先创建负责执行知识库检索的 Agent，并为它启用 `viking-knowledge-search` Skill。你可以从智能体页面自行配置 Agent，也可以从快速开始页面选择模板快速创建。

**从智能体创建**

1. 打开 [智能体创建页](https://ark.volcengine.com/region:cn-beijing/managed-agents/agents/create)。

2. 在 **技能** 中选择 **Ark 预置**。

3. 搜索并选择 `viking-knowledge-search`。

4. 完成其他 Agent 配置后，创建 Agent。

   ![图片](https://asset.ark-doc-resources.cn/images/tutorials/managed_agents_viking_skill_v2.png)

**验证**：Agent 的技能列表中显示 `viking-knowledge-search`。

**从快速开始创建**

1. 打开 [Managed Agents 快速开始](https://ark.volcengine.com/region:cn-beijing/managed-agents/quickstart)。

2. **选择以下任一模板**：

   - **视频理解问答**：检索视频资料并定位关键片段。

   - **Deep Search**：跨文档检索行业报告、产品报告和技术报告。

   - **售后客服**：依据产品资料与售后政策回答问题。

   - **企业知识问答**：依据企业制度与内部资料回答问题。

3. 需要调整 Agent 配置时，直接在对话中描述修改要求。

   ![图片](https://asset.ark-doc-resources.cn/images/tutorials/managed_agents_viking_quickstart_templates_v3.png)

**验证**：模板的 Agent 配置中包含 `viking-knowledge-search` Skill。

> **说明**

> 只需要体验预置知识库效果时，可以打开 [方舟体验中心](https://ark.volcengine.com/region:cn-beijing/experience)，在 Managed Agents 下选择视频理解问答、Deep Search、售后客服或企业知识问答。

## 步骤 2 · 创建 API Key

为 Viking 知识库准备调用凭据，供 Agent 发起经过鉴权的检索请求。根据已有权限管理方式，选择一种知识库鉴权方式。

**Viking API Key**

1. 打开 [Viking 知识库 API Key 页面](https://console.volcengine.com/vikingdb/knowledge/region:vdb-knowledge+cn-beijing/apiKey)。

2. 点击 **创建 API Key**。

3. 确认 **所属项目**：默认是 `default（默认项目）`。如果目标知识库在其他项目，先切换到对应项目；API Key 创建后所属项目不支持修改。

4. 在 **可访问知识库/知识服务** 中选择 **知识库** 或 **知识服务** 页签，搜索并勾选 Agent 需要访问的一个或多个知识库或知识服务。右侧会显示已选数量。

5. 完成创建并记录 API Key。

   ![图片](https://asset.ark-doc-resources.cn/images/tutorials/managed_agents_viking_api_key_entry_v2.png)

**验证**：API Key 列表的 **知识库** 和 **知识服务** 列显示已绑定的数量。

**火山 API Key**

选择以 IAM 子账号身份访问 Viking 知识库时，需要在该子账号下创建火山 API Key，并在后续 Credential 中使用。

1. 打开 [火山引擎访问控制用户管理](https://console.volcengine.com/iam/identitymanage/user) 。

2. 选择用于访问 Viking 知识库的子账号。

3. 在用户详情的 **密钥** 页签中创建 API Key。

4. 记录创建后的 API Key。

   ![图片](https://asset.ark-doc-resources.cn/images/tutorials/managed_agents_volc_api_key_entry_v3.png)

**验证**：子账号的 **API Key** 列表中显示新建的 API Key。

> **注意**

- > API Key 的 **所属项目** 创建后不可修改，创建前确认与目标知识库所在项目一致。

- > 只勾选 Agent 需要访问的知识库或知识服务；如果绑定了多个知识库，需要在 Agent 提示词中写明目标知识库，避免检索范围超出预期。

## 步骤 3 · 配置提示词，指定知识库与文档

API Key 决定 Agent 能访问哪些知识库；要让 Agent 在可访问范围内优先检索指定知识库或文档，还需要在 Agent 的 **系统提示词** 或对话中说明检索范围。

### 指定知识库

创建或编辑 Agent 时，在 **系统提示词** 中加入检索要求。例如：

```text
回答用户问题时，必须先使用 viking-knowledge-search 技能检索“售后政策库”，只依据检索结果回答。
检索不到时直接说明未找到，不要编造。
```

Agent 会根据知识库名称查找对应的知识库并检索。需要更稳定地指定时，可以直接使用知识库 ID（`resource_id`）；在知识库详情页顶部的 **ID** 处可以查看 `resource_id`。

### 指定知识库中的文档

需要只检索某一份或某几份文档时，在提示词中给出文档 ID（`doc_id`），并要求 Agent 限定检索范围。例如：

```text
只根据 doc_id 为 doc-xxxx 的文档回答，不要检索其他文档。
```

文档 ID（`doc_id`）可在知识库详情页 **原始文档** 列表的 **文档名称 / ID** 列查看。不要用文档名称代替 `doc_id`，也不要猜测不存在的文档 ID。

预置 `viking-knowledge-search` Skill 支持按 `doc_id` 精确过滤检索结果；实际效果建议在 Session 中验证，更复杂的过滤条件以 [Viking 知识库检索接口文档](https://www.volcengine.com/docs/vector-database-vikingdb/search-knowledge-new) 为准。

> **注意**

> 如果 API Key 绑定了多个知识库，建议在系统提示词中写明目标知识库名称或 `resource_id`，避免 Agent 在不同知识库之间混用内容。

## 步骤 4 · 创建 Credential

把步骤 2 创建的 API Key 保存到 Credentials Vault，并限制密钥可以发送到的域名。

1. 打开 [凭证](https://ark.volcengine.com/region:cn-beijing/managed-agents/credentials-vault?projectName=default) 。

2. 创建 Vault，并在 Vault 中添加 Credential。

3. 将 **Credential 类型** 设为 **ENV**。

4. 根据步骤 2 选择的鉴权方式，只填写一组变量名和值：

   - 选择 Viking API Key 时，变量名填写 `VIKING_API_KEY`，**Value** 填写对应的 Viking API Key。

   - 选择火山 API Key 时，变量名填写 `VOLC_API_KEY`，**Value** 填写对应的火山 API Key。

5. 将 **出网范围** 设为 **受限**。

6. 在 **允许的域名** 中填写 `api-knowledgebase.mlp.cn-beijing.volces.com`，然后创建 Credential。

   **Viking API Key**

![图片](https://asset.ark-doc-resources.cn/images/tutorials/managed_agents_viking_credential_v3.png)

**火山 API Key**

![图片](https://asset.ark-doc-resources.cn/images/tutorials/managed_agents_volc_credential_v2.png)

**验证**：Vault 的 Credential 列表中显示新建的 ENV Credential。

> **注意**

> 保存 Credential 后，页面不再显示完整密钥。提交前确认变量名、Value 和允许域名填写正确。

## 步骤 5 · 创建 Environment

创建 Agent 运行所需的 Environment，供后续 Session 选择。

打开 Managed Agents 的 **环境** 页面，输入名称，选择运行方式，并按业务需要完成配置后创建 Environment。

![图片](https://asset.ark-doc-resources.cn/images/tutorials/managed_agents_viking_create_environment_v3.png)

**验证**：Environment 列表中显示新建的 Environment。

## 步骤 6 · 创建 Session

将 Agent、Credential 和 Environment 绑定到同一个 Session，开始验证知识库检索。

1. 打开 [会话](https://ark.volcengine.com/region:cn-beijing/managed-agents/sessions?projectName=default)，创建 Session。

2. 依次选择步骤 1 创建的 Agent、步骤 4 创建的 Credential 和步骤 5 创建的 Environment，然后创建 Session 并进入调试页面。

**验证**：Session 创建成功，并显示已绑定的 Agent、Credential 和 Environment。

## 验证结果

向 Session 发送一个只能从目标知识库中回答的问题。例如，知识库中保存了售后政策时，询问某个产品的退换条件。

检查以下结果：

- Agent 返回的内容与目标知识库中的资料一致。

- Agent 没有混入其他知识库的内容。

- Session 没有显示知识库鉴权失败。

还可以继续验证检索范围：

1. 在系统提示词或调试对话中指定目标知识库，再问一个只存在于其他知识库的问题，确认 Agent 不会返回其他知识库的内容。

2. 要求只根据某个 `doc_id` 的文档回答，确认回答引用该文档，没有引用同一知识库中的其他文档。

检索结果不符合预期时，依次检查 API Key 的 **可访问知识库/知识服务** 勾选范围、提示词中的知识库名称或 `resource_id`/`doc_id`、Credential 变量名、Value 和允许域名。

## 常见问题

| 现象                       | 处理方法                                                                                                                                                                                                                                            |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 智能体页面找不到 Skill     | 在 **技能** 中选择 **Ark 预置**，并搜索完整名称 `viking-knowledge-search`。                                                                                                                                                                         |
| 配置时找不到目标知识库     | 确认 Viking API Key 的 **所属项目** 与目标知识库所在项目一致；所属项目创建后不可修改，不一致时重新创建 API Key。                                                                                                                                    |
| 知识库鉴权失败             | 确认 Viking API Key 使用 `VIKING_API_KEY`，火山 API Key 使用 `VOLC_API_KEY`。                                                                                                                                                                       |
| Agent 不调用知识库直接回答 | 在系统提示词中明确要求先使用 `viking-knowledge-search` 检索，并写明目标知识库名称或 `resource_id`。                                                                                                                                                 |
| 检索到其他知识库的内容     | 确认 API Key 只勾选了目标知识库，并在 Agent 的系统提示词中固定写明只检索该知识库；不要依赖最终用户在提问中指定知识库。                                                                                                                              |
| 能否只检索某一份文档       | 预置 `viking-knowledge-search` Skill 支持按 `doc_id` 精确过滤。在系统提示词中提供该文档的 `doc_id`，并要求只检索该文档；`doc_id` 可在知识库详情页的 **原始文档** 列表的 **文档名称 / ID** 列查看，不要用文档名称代替。建议先在 Session 中验证效果。 |
| 检索不到目标资料           | 确认 API Key 的 **可访问知识库/知识服务** 已勾选目标知识库，提示词中的知识库名称或 `resource_id` 正确，并确认知识库中已有可检索内容。                                                                                                               |
| Session 创建后无法检索     | 确认 Session 选择了包含 `viking-knowledge-search` 的 Agent 和正确的 Credential。                                                                                                                                                                    |

## 进阶方向

- 需要调整 Agent 的能力组合时，详情请参见 [技能](https://ark.volcengine.com/region:cn-beijing/docs/skills)。

- 需要管理更多凭证或认证方式时，详情请参见 [使用 Vaults 认证](https://ark.volcengine.com/region:cn-beijing/docs/use-vaults-authentication)。

- 需要配置 Agent 的运行环境时，详情请参见 [配置云环境](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment)。

- 需要通过 Session 持续处理任务时，详情请参见 [启动 Session](https://ark.volcengine.com/region:cn-beijing/docs/start-session)。

<a id="doc-2702316"></a>

---

## 在豆包工作中使用 Managed Agents

> 来源：[https://docs.volcengine.com/docs/82379/2702316?lang=zh](https://docs.volcengine.com/docs/82379/2702316?lang=zh)

在火山方舟中创建并调试好 Agent 后，可以把它发布到豆包工作，供企业员工在 **新工作任务** 或 **AI 同事** 中使用；企业系统也可以通过 API 直接调用 Agent。本文介绍发布和使用步骤、API 调用方式、常见案例、豆包 AI 点数计费。

## 功能简介

火山 Managed Agents 是火山方舟提供的云端托管 Agent 服务。企业可以用它开发和管理自己的 Agent，再通过 API 接到自己的业务系统里。Managed Agents 已经和豆包工作打通，既可以在豆包工作里直接使用，也可以使用豆包 AI 点数计费。主要有两种用法：

- **在豆包工作或 AI 同事中使用**：企业员工在 **新工作任务** 中输入 `@`，或在 **AI 同事** 的 **企业提供** 区域选择 Agent 对话。

- **通过 API 调用**：企业系统通过 Open API 调用 Managed Agents，使用豆包 AI 点数计费，不产生火山方舟账单。

一份豆包 AI 额度包（企业用量或飞书 AI 扩容包）可以同时用于以下三个入口：

| 服务入口           | 使用方式                                                                                 | 计费说明                                     |
| ------------------ | ---------------------------------------------------------------------------------------- | -------------------------------------------- |
| **豆包工作**       | 员工日常办公的入口，在 **新工作任务** 中 `@` Agent 处理任务                              | 默认消耗豆包 AI 点数，无需额外开通           |
| **豆包 AI 同事**   | 以 AI 同事的形式出现在 **AI 同事** 的 **企业提供** 区域，可以被 `@` 派活，也能在群里协作 | 可以配置可用范围和使用入口，消耗豆包 AI 点数 |
| **Managed Agents** | Agent 和运行环境由平台托管，企业自有系统通过 Open API 调用                               | 开通邀测并传入飞书 UAT 后，消耗豆包 AI 点数  |

同一次会话里，模型调用、工具调用和沙箱运行时都会折算成点数。方舟会统计用量，但不计费，也不产出客户账单。

### 核心概念

| 概念               | 说明                                                                                                                            |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------- |
| **Managed Agents** | 火山方舟提供的托管 Agent 服务。Agent 的配置、会话、工具调用和运行环境都由平台负责。                                             |
| **Agent**          | 一份可复用的智能体配置，包含模型、系统提示词、技能和工具。                                                                      |
| **渠道**           | 方舟 Managed Agents 中用来把 Agent 发布到豆包工作、飞书等外部入口的配置。                                                       |
| **AI 同事**        | 豆包工作中使用 Agent 的入口。企业发布的 Agent 会出现在 **AI 同事** 的 **企业提供** 区域，来源显示为火山方舟。                   |
| **可用范围**       | 管理员发布时设置的可见范围，决定哪些企业员工可以看到并使用这个 AI 同事。                                                        |
| **豆包 AI 点数**   | 豆包工作、飞书等入口共用的计费额度。通过豆包工作、飞书或 API 使用 Managed Agents 时，按实际用量扣减点数；API 方式需先申请邀测。 |

## 用户及使用路径

| 角色         | 需要做什么                                                                                       | 操作位置                                                                                         |
| ------------ | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ |
| Agent 开发者 | 开发并调试 Agent，准备技能、运行环境和业务需要的凭证，再把访问 Agent 的 API Key 提供给企业管理员 | 方舟 MaaS 控制台                                                                                 |
| 企业管理员   | 在方舟控制台通过渠道把 Agent 发布到豆包工作，并配置可用范围和发布入口                            | 方舟 MaaS 控制台                                                                                 |
| 企业员工     | 在豆包工作中找到 Agent，并给它派发任务                                                           | 豆包工作客户端：在 **新工作任务** 中输入 `@`，或在 **AI 同事** 的 **企业提供** 区域单击 **对话** |

接入方式有两种：在豆包工作或 AI 同事中使用，或通过 API 调用。两种方式可以同时使用。

## 在豆包工作中使用

### 前置条件

- 已完成火山引擎账号注册、实名认证和企业认证。

- 已开通火山方舟 Managed Agents。详情请参见 [Managed Agents 概述](https://ark.volcengine.com/region:cn-beijing/docs/overview)。

- 已在方舟中创建并调试好 Agent。首次使用时，详情请参见 [快速入门（控制台）](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-console)。

- 已准备好 Agent 所在项目的 API Key。API Key 必须和 Agent 在同一个项目。如果 Agent 开发者和企业管理员不是同一个人，使用企业认可的密钥管理工具交接 API Key，不要通过群聊、工单或截图传递。

- 企业已购买豆包团队订阅或企业订阅，并且还有可用的豆包 AI 点数。支持的订阅类型详情请参见 [支持的订阅与可用额度](https://ark.volcengine.com/region:cn-beijing/docs/managed-agents-billing-and-usage#billing-plans)。

- 待发布的 Agent 不需要登录或授权第三方服务，就能完成基础任务。如果 Agent 用到了需要授权的第三方服务，先完成对应服务的登录或授权。

> **说明**

> 当前只支持接入基于 Managed Agents 开发和配置的 Agent，不能直接导入任意已有的 Agent 服务。

> **注意**

> API Key 可以访问所在项目中有权限访问的资源。一旦泄漏，别人可能越权访问资源，或者产生额外费用。建议为 Agent 单独建一个项目，并使用专用 API Key，不要和其他应用共用凭证。API Key 只在方舟控制台或官方授权页面填写，不要写进 Agent 的系统提示词、环境变量说明或对话消息。

### 第 1 步：开通服务

1. 打开 [火山方舟服务开通页面](https://ark.volcengine.com/region:cn-beijing/openManagement?advancedActiveKey=manageAgent)，切换到 **Managed Agents** 标签页，单击 **开通服务**。也可以从火山方舟控制台左侧导航进入 **开通管理** \> **Managed Agents**。

2. 按页面提示完成开通。开通前需要先完成实名认证和企业认证，入口在控制台右上角头像 \> **账号管理** \> **实名认证**。

### 第 2 步：开发 Agent

1. 在方舟控制台进入 **Managed Agents** \> **Agents**，单击 **创建 Agent**。按页面引导选择智能体类型、模型，填写系统提示词，并按需配置 Skills、Tools、MCPs，然后创建运行环境。操作步骤详情请参见 [快速入门（控制台）](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-console)。

2. 在 **Sessions** 页面创建 Session 调试 Agent，确认它能完成目标任务。需要的话，再为 Agent 配置 [技能](https://ark.volcengine.com/region:cn-beijing/docs/skills)、[MCP](https://ark.volcengine.com/region:cn-beijing/docs/mcp) 或 [Vaults 凭据](https://ark.volcengine.com/region:cn-beijing/docs/use-vaults-authentication)。

3. 在 Agent 所在项目的 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 中创建一个专用 API Key，记下 Agent 名称或 ID，并把 API Key 交给企业管理员。API Key 必须和 Agent 在同一个项目。

### 第 3 步：发布到豆包工作

1. 打开方舟控制台的 [渠道](https://ark.volcengine.com/region:cn-beijing/managed-agents/channels) 页面，单击 **新增渠道**，**渠道类型** 选择 **豆包工作**。

2. 按向导完成配置：

   - 选择已有的 API Key，或者新建一个 API Key。

   - 完成豆包工作授权，并创建豆包工作 AI 同事。

   - 配置渠道策略、可用范围、发布入口和默认资源。

3. 核对发布摘要后提交。第一次发布只选择测试成员；验证通过后，再按企业的发布流程扩大可用范围。

4. 发布成功后，在渠道详情中确认入口状态。授权、可用范围、入口和资源绑定等规则详情请参见 [平台托管发布到豆包工作](https://ark.volcengine.com/region:cn-beijing/docs/publish-agent-to-doubao-workmates)。

> **说明**

> 可用范围设置得太大，仍在调试的 Agent 会直接出现在企业员工的 AI 同事列表里。第一次发布只选测试成员，验证通过后再扩大范围。

### 验证发布结果

1. 用测试成员账号打开豆包工作客户端，在 **新工作任务** 的输入框中输入 `@`，搜索并选择目标 AI 同事，然后发送一条测试任务，检查回复、任务状态和产物。

2. 打开左侧的 **AI 同事** 页面，在 **企业提供** 区域确认能看到目标 AI 同事，来源显示为 **火山方舟**。单击 **对话** 也可以发起任务。

3. 换一个不在可用范围内的账号，打开 **新工作任务** 和 **AI 同事**，确认找不到目标 AI 同事。

4. 如果还要在飞书中使用，在渠道配置中开启 **同时发布到飞书**，并完成飞书配置。飞书入口的配置详情请参见 [平台托管发布到豆包工作](https://ark.volcengine.com/region:cn-beijing/docs/publish-agent-to-doubao-workmates)。

### 高级配置：运行环境和凭据

通过渠道发布时，可以在资源绑定中选择默认环境、默认记忆和默认凭证库。如果要把 Agent 固定绑定到某个自托管环境或 Vault，可以在 Agent 的 metadata 中设置以下字段：

| 字段        | 类型   | 说明                                                                                                                                                  |
| ----------- | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `env_id`    | String | Agent 使用的自托管环境（Self\-hosted Environment）ID。创建 Session 时，这个值会写入 `environment_id`。                                                |
| `vault_ids` | String | Agent 使用的 Vault ID 列表。字段值必须是 JSON 序列化后的数组字符串（例如 `"[\"v_1\",\"v_2\"]"`），不能直接传入数组类型；创建 Session 前会解析成数组。 |

示例：

```json
{
  "metadata": {
    "env_id": "env-yyyyMMddHHmmss-j2l6****6m",
    "vault_ids": "[\"v_1\",\"v_2\"]"
  }
}
```

> **说明**

> 把示例中的值换成实际的环境 ID 和 Vault ID。metadata 中设置了 `env_id` 时，创建 Session 会优先使用这个环境；`vault_ids` 会追加到渠道为该用户绑定的 Vault 后面。

## 通过 API 调用

要通过 API 使用豆包 AI 点数计费，先联系产品解决方案团队申请开通邀测。开通后，将环境变量 `FEISHU_UAT` 设为员工的飞书 User Access Token（UAT），再按下面的示例创建会话。携带该凭证后，会话消耗豆包 AI 额度、不产生方舟侧账单。接口说明详情请参见 [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api)。

```Bash
curl "https://ark.cn-beijing.volces.com/api/v3/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Ark-Agent-Billing-User-Token: $FEISHU_UAT" \
  -d '{
    "agent": "<AGENT_ID>",
    "environment_id": "<ENVIRONMENT_ID>"
  }'
```

创建会话后，可通过 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream) 查看进展；请求头携带规则和计费方式详情请参见 [API 点数计费规则](https://ark.volcengine.com/region:cn-beijing/docs/managed-agents-billing-and-usage#billing-api)。

## 使用案例

### 知识视频 MA

知识视频 MA 可以把一份文档、报告、手册、课件或一段对话描述，自动做成有讲解、有图示、有旁白字幕的视频。适合课程教学、新人培训、商品讲解、营销物料等知识型视频生产。

1. 打开方舟控制台，进入 **Managed Agents** \> **快速开始**，找到知识视频，单击 **立即体验**。

2. 在知识视频页面右上角单击 **发布至豆包工作**。

3. 按向导选择 API Key，完成企业授权后发布。

4. 发布完成后，在豆包工作中 `@` 对应的 AI 同事，说明视频主题和材料，就可以开始制作。

知识视频 API 的调用方式详情请参见 [使用知识视频 API 生成讲解视频](https://ark.volcengine.com/region:cn-beijing/docs/knowledge-video-api-guide)。

### Seedance MA

在豆包工作中使用 Seedance MA 时，只要用一句话或一段话描述创作目标，它就会自己规划并执行素材搜索与生成、脚本编写、分镜设计、剪辑拼接等任务，最终产出图片或视频成品。

1. 在方舟控制台创建 Agent 时，智能体类型选择 **Seedance Managed Agent**。

2. 按前面的操作指南创建环境，并发布到豆包工作。

3. 在豆包工作中调用 Seedance MA，提交创作目标即可。

> **说明**

> 使用 Seedance MA 前，需要先开通 Doubao\-Seedance\-2.5、Doubao\-Seedream\-5.5、Doubao\-Seed\-2.1\-pro 等模型服务。具体需要哪些模型，以控制台创建页面显示的为准。

API 调用方式详情请参见 [使用 Seedance Managed Agent 生成图片和视频](https://ark.volcengine.com/region:cn-beijing/docs/visual-creation-agent)。

### 连接企业内网 Sandbox

Managed Agents 可以把企业内网的开发机作为 Self\-hosted Sandbox，和云上的 Agent 配合使用。这样在豆包工作中就能访问企业内网的数据和工具，不需要把企业内网暴露到公网。

配置方式详情请参见 [自托管环境概述](https://ark.volcengine.com/region:cn-beijing/docs/self-hosted-environment-overview)。

## 计费说明

2026 年 12 月 18 日起，Managed Agents 支持使用豆包 AI 点数计费。通过豆包工作或飞书使用，默认扣减可用的豆包 AI 点数，不需要额外开通；通过 API 使用点数计费，需要先联系产品解决方案团队申请开通邀测。按点数计费的会话不产生火山方舟账单。

支持哪些额度、点数怎么换算、API 点数计费规则，详情请参见 [计费与用量](https://ark.volcengine.com/region:cn-beijing/docs/managed-agents-billing-and-usage#billing-doubao-quota)。

## 常见问题

### 接入与使用问题

| 现象                                    | 优先检查                                                 | 处理方法                                                                                                               |
| --------------------------------------- | -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| 配置 API Key 失败，或 API Key 不可用    | API Key 是否完整、是否被禁用、是否和 Agent 在同一个项目  | 在方舟控制台检查 Key 的状态和所属项目。Key 已泄漏或失效时，新建 Key 后重新配置                                         |
| Agent 列表为空，或找不到目标 Agent      | API Key 所属项目是否正确，Agent 能否在方舟中正常运行     | 切到 Agent 所在项目，创建专用 API Key，并在方舟中做一次控制台测试                                                      |
| 看不到「渠道」或「新增渠道」            | 当前账号是否有方舟控制台的发布权限                       | 联系企业管理员确认发布权限                                                                                             |
| 发布后，豆包工作里看不到 AI 同事        | 发布是否成功、豆包授权是否完成、可用范围是否包含当前账号 | 回到渠道详情检查发布状态和可用范围。第一次发布先选测试成员，验证后再扩大范围                                           |
| AI 同事的「企业提供」里找不到目标 Agent | 当前账号是否在可用范围内、是否登录了正确的企业租户       | 让管理员核对可用范围，并确认登录的是目标企业                                                                           |
| 员工无法 `@` 目标 AI 同事               | 当前账号是否在可用范围内、AI 同事名称是否正确            | 让管理员修正可用范围，员工再在 **新工作任务** 里输入 `@` 搜索                                                          |
| 飞书里找不到同款 AI 同事                | 发布时是否开启「同时发布到飞书」，并完成飞书配置         | 回到渠道配置，开启飞书入口并补齐配置                                                                                   |
| 能发起任务，但执行失败                  | Agent 的配置、工具或外部依赖是否可用                     | 用相同的输入在方舟中复现。先修好 Agent，再重新验证豆包工作链路                                                         |
| 第三方工具要求登录                      | Agent 使用的第三方服务，是否需要当前使用者登录或授权     | 按页面指引完成第三方服务的登录或授权。验证基础接入链路时，先用不需要额外授权的任务                                     |
| API 调用返回 403 `AccessDenied`         | 账号或企业是否已开通豆包 AI 额度的 API 邀测              | 联系产品解决方案团队申请开通，并确认 API Key 和请求头是否正确                                                          |
| API 调用返回 400 `InvalidParameter`     | 请求头是否重复、为空，或者是否带到了不支持的接口         | 检查 `Ark-Agent-Billing-User-Token` 是否只出现一次、值是否非空，并且只在创建会话、分叉会话、发送会话事件这三个接口携带 |

<a id="doc-2709539"></a>

---

## 使用 Seedance Managed Agent 生成图片和视频

> 来源：[https://docs.volcengine.com/docs/82379/2709539?lang=zh](https://docs.volcengine.com/docs/82379/2709539?lang=zh)

本教程演示如何使用火山方舟 Managed Agents 的 **Seedance Managed Agent**，完成从创意描述到图片、视频产物的完整流程。Seedance Managed Agent 支持图片与视频的生成、检索和合成。

您将创建 Agent、Environment 和 Session，通过 Session 事件流观察生成过程，再通过 Files API 下载最终产物。

## 场景说明

制作营销素材时，常见流程包含素材检索、主视觉生成、视频生成和产物存储。直接串联图片与视频生成 API 时，业务系统还需要自行处理提示词拆解、任务轮询、文件转存和失败重试。

本教程以城市精品咖啡新品宣传为例。您只需描述素材用途、主体、风格、画幅和时长，Seedance Managed Agent 会先生成一张 16:9 主视觉，再以该图片为首帧生成 4 秒视频。执行期间，您可以通过 Session SSE 观察工具调用和任务状态；任务完成后，通过 Files API 下载 JPEG 图片和 MP4 视频。

## 您将完成什么

- 创建一个用于生成图片和视频的 Seedance Managed Agent。

- 显式配置基础工具集、多模态工具集及图片和视频生成模型，并使用一段自然语言任务生成一张 16:9 主视觉和一段 4 秒宣传视频。

- 通过 Session SSE 观察执行过程，并通过 Files API 下载最终产物。

- 按依赖顺序清理本教程创建的资源。

## 核心概念

- **Agent**：可版本化的智能体配置，定义模型、系统提示词和工具集。

- **Seedance Managed Agent**：面向图片和视频创作的 Agent，使用 `ultra_vision_agent_preview` 标识。

- **基础工具集**：使用 `agent_toolset_20260916`，提供文件读写和代码执行等通用能力。

- **多模态工具集**：使用 `agent_toolset_multimodal_20260825`，提供图片生成、视频生成、视觉搜索、通用搜索、视频合成和任务进度管理能力。

- **Environment**：Agent 执行任务时使用的云端沙箱配置。

- **Session**：绑定 Agent 与 Environment 的一次运行实例，负责保存事件和产物。

- **Files API**：按 Session ID 查询已注册产物，并获取文件名和下载地址。

## 前置条件

- 已开通火山方舟 Managed Agents。

- 已开通 Seedance Managed Agent 使用权限。

- 已从控制台的 Seedance Managed Agent 创建页面展示的可选模型中选择 Agent 主模型，并开通该模型服务。

- 已开通图片生成和视频生成所需的模型服务。

- 已开通视觉搜索等任务需要的工具服务。

- **方舟 API Key**：已创建 API Key，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/docs/manage-api-keys)。

- 本地已安装 `curl` 7.76.0 或更高版本，以及 `jq`。

配置以下环境变量：

```Bash
export ARK_API_KEY="<YOUR_API_KEY>"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
export AGENT_MODEL_ID="doubao-seed-2-1-lite-260915"
export IMAGE_MODEL_ID="doubao-seedream-5-0-pro-260628"
export VIDEO_MODEL_ID="doubao-seedance-2-5-260628"
```

> **说明**

> 上方三个模型 ID 用作本教程示例。也可以填写对应的推理接入点 ID。可用模型以控制台的 Seedance Managed Agent 创建页面为准；如果页面未展示其中某个模型，请将对应环境变量替换为页面提供的可选模型 ID。

> 不同图片生成模型支持的输出格式可能不同。本教程统一输出 JPEG 图片；替换为支持 PNG 格式的模型后，可以将任务中的图片文件扩展名改为 `.png`。

> **注意**

> API Key 会授权模型调用和 Agent 资源操作。仅在服务端环境中使用，不要写入前端代码、日志或截图。

## 使用 API 生成图片和视频

### 配置约束

创建 Seedance Managed Agent 前，按下表检查配置：

| 配置项       | 字段或工具                                                           | 要求                                                                                                                                                   |
| ------------ | -------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Agent 类型   | `base_agent`                                                         | 设置为 `ultra_vision_agent_preview`，用于创建 Seedance Managed Agent。创建后不能修改该字段；已创建的通用 Agent 不能直接变更为 Seedance Managed Agent。 |
| 主模型       | `model.id`                                                           | 必须填写。请从控制台的 Seedance Managed Agent 创建页面展示的模型中选择。                                                                               |
| 推理强度     | `model.reasoning_effort`                                             | 固定为 `high`。省略时服务端自动补齐为 `high`；填写其他值时返回 400 `InvalidParameter`。                                                                |
| 图片生成模型 | `image_generate.models[].id`                                         | 必须填写模型 ID 或推理接入点 ID。每个工具最多配置 10 项；配置多项时，必须且只能将一项设置为默认模型。                                                  |
| 视频生成模型 | `video_generate.models[].id`                                         | 启用 `video_generate` 时必须填写模型 ID 或推理接入点 ID。每个工具最多配置 10 项；配置多项时，必须且只能将一项设置为默认模型。                          |
| 基础工具集   | `agent_toolset_20260916`                                             | 必须配置该工具集。                                                                                                                                     |
| 多模态工具集 | `agent_toolset_multimodal_20260825`                                  | 必须配置该工具集。                                                                                                                                     |
| 必选工具     | `image_generate`、`visual_search`、`general_search`、`compose_video` | 必须启用全部工具。                                                                                                                                     |
| 可选工具     | `video_generate`、`todo_write`                                       | 按需启用。本教程显式启用视频生成和任务进度管理，并为 `video_generate` 绑定视频生成模型。                                                               |
| 搜索工具     | `general_search`、`web_search`                                       | 启用 `general_search` 时，必须关闭基础工具集中的 `web_search`。                                                                                        |
| 系统提示词   | `system`                                                             | 用于定义 Seedance Managed Agent 在视觉创作任务中的角色、工作方式和输出要求。                                                                           |

### 第 1 步：创建 Seedance Managed Agent

创建 Agent 时，将 `base_agent` 设置为 `ultra_vision_agent_preview`。同时配置基础工具集、多模态工具集，以及图片和视频生成模型。

```Bash
#!/usr/bin/env bash
set -euo pipefail

: "${ARK_API_KEY:?Set ARK_API_KEY before running this script}"
: "${AGENT_MODEL_ID:?Set AGENT_MODEL_ID to a model shown for Seedance Managed Agent in the console}"
: "${IMAGE_MODEL_ID:?Set IMAGE_MODEL_ID to an image model shown for Seedance Managed Agent in the console}"
: "${VIDEO_MODEL_ID:?Set VIDEO_MODEL_ID to a video model shown for Seedance Managed Agent in the console}"

ARK_BASE_URL="${ARK_BASE_URL:-https://ark.cn-beijing.volces.com/api/v3}"
RUN_SUFFIX="${RUN_SUFFIX:-$(date +%Y%m%d%H%M%S)}"
SYSTEM_PROMPT='You are Seed Creation Agent, an interactive creation agent with a sandbox environment. You help users turn ideas, requirements, and source materials into finished creative deliverables.

Supported work includes, but is not limited to, images, videos, audio, scripts, copywriting, storyboards, prompts, presentations, documents, structured content, creative plans, and multi-file projects. Use the instructions below and the available tools to assist the user.'

request_json() {
  local method="$1"
  local url="$2"
  shift 2
  local response_file
  local status

  response_file=$(mktemp)
  if status=$(
    curl -sS -o "$response_file" -w "%{http_code}" \
      -X "$method" "$url" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      "$@"
  ); then
    if [[ "$status" == 2[0-9][0-9] ]]; then
      cat "$response_file"
      rm -f "$response_file"
      return 0
    fi
    printf 'HTTP %s from %s\n' "$status" "$url" >&2
  else
    printf 'Request failed before receiving an HTTP response from %s.\n' \
      "$url" >&2
  fi

  if [[ -s "$response_file" ]]; then
    cat "$response_file" >&2
    printf '\n' >&2
  fi
  rm -f "$response_file"
  return 1
}

agent_payload=$(jq -n \
  --arg name "visual-creation-agent-$RUN_SUFFIX" \
  --arg agent_model "$AGENT_MODEL_ID" \
  --arg image_model "$IMAGE_MODEL_ID" \
  --arg video_model "$VIDEO_MODEL_ID" \
  --arg system_prompt "$SYSTEM_PROMPT" \
  '{
    name: $name,
    description: "Generate campaign images and videos in one Session.",
    # The visual enhancement Agent requires high reasoning effort.
    model: {
      id: $agent_model,
      reasoning_effort: "high"
    },
    # Select the visual enhancement Agent type.
    base_agent: "ultra_vision_agent_preview",
    system: $system_prompt,
    tools: [
      # Mount the base tools, but disable web_search because general_search is enabled below.
      {
        type: "agent_toolset_20260916",
        default_config: {
          enabled: true
        },
        configs: [
          {name: "web_search", enabled: false}
        ]
      },
      # Disable multimodal defaults and explicitly enable the tools used by this tutorial.
      {
        type: "agent_toolset_multimodal_20260825",
        default_config: {
          enabled: false
        },
        configs: [
          {
            name: "image_generate",
            enabled: true,
            # A single configured model is also the default image model.
            models: [
              {id: $image_model, default: true}
            ]
          },
          {
            name: "video_generate",
            enabled: true,
            # A single configured model is also the default video model.
            models: [
              {id: $video_model, default: true}
            ]
          },
          {name: "visual_search", enabled: true},
          {name: "general_search", enabled: true},
          {name: "compose_video", enabled: true},
          {name: "todo_write", enabled: true}
        ]
      }
    ]
  }')

agent=$(
  request_json POST "$ARK_BASE_URL/agents" \
    -H "Content-Type: application/json" \
    -d "$agent_payload"
)

AGENT_ID=$(jq -er '.id' <<<"$agent")

echo "Agent ID: $AGENT_ID"
```

期望输出：

```Plain Text
Agent ID: agent-yyyyMMddHHmmss-a1b2****e5
```

记录 `AGENT_ID`，创建 Session 时需要使用该值。

> **说明**

> 配置不支持 Seedance Managed Agent 所需工具的图片或视频模型、缺少任一必选工具、同时启用 `web_search` 与 `general_search`，或为 `reasoning_effort` 填写 `high` 之外的值时，服务端返回 400 `InvalidParameter`。未开通 Seedance Managed Agent 使用权限时，服务端返回 403 `OperationDenied`。

> 示例会将 HTTP 状态码和服务端返回的完整 JSON 写入标准错误。根据 `error.message` 修正模型或工具配置后再重试。

### 第 2 步：创建 Environment

创建一个云端 Environment，作为视觉创作任务的运行环境。

```Bash
#!/usr/bin/env bash
set -euo pipefail

: "${ARK_API_KEY:?Set ARK_API_KEY before running this script}"

ARK_BASE_URL="${ARK_BASE_URL:-https://ark.cn-beijing.volces.com/api/v3}"
RUN_SUFFIX="${RUN_SUFFIX:-$(date +%Y%m%d%H%M%S)}"

request_json() {
  local method="$1"
  local url="$2"
  shift 2
  local response_file
  local status

  response_file=$(mktemp)
  if status=$(
    curl -sS -o "$response_file" -w "%{http_code}" \
      -X "$method" "$url" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      "$@"
  ); then
    if [[ "$status" == 2[0-9][0-9] ]]; then
      cat "$response_file"
      rm -f "$response_file"
      return 0
    fi
    printf 'HTTP %s from %s\n' "$status" "$url" >&2
  else
    printf 'Request failed before receiving an HTTP response from %s.\n' \
      "$url" >&2
  fi

  if [[ -s "$response_file" ]]; then
    cat "$response_file" >&2
    printf '\n' >&2
  fi
  rm -f "$response_file"
  return 1
}

environment_payload=$(jq -n \
  --arg name "visual-creation-env-$RUN_SUFFIX" \
  '{
    name: $name,
    description: "Cloud environment for visual creation tasks.",
    config: {
      type: "cloud",
      networking: {type: "unrestricted"}
    }
  }')

environment=$(
  request_json POST "$ARK_BASE_URL/environments" \
    -H "Content-Type: application/json" \
    -d "$environment_payload"
)

ENVIRONMENT_ID=$(jq -er '.id' <<<"$environment")

echo "Environment ID: $ENVIRONMENT_ID"
```

期望输出：

```Plain Text
Environment ID: env-yyyyMMddHHmmss-a1b2****e5
```

记录 `ENVIRONMENT_ID`，下一步创建 Session 时需要使用该值。

> **说明**

> 本示例未配置 `config.tos`，产物使用方舟公共 TOS。需要长期保存产物时，为 Environment 配置自己的 TOS Bucket，详情请参见 [配置产物存储](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment#configure-output-storage)。

> **说明**

> 示例使用 `networking.type=unrestricted`，便于完成教程。生产环境应按任务所需的外部地址收敛网络策略。

### 第 3 步：创建 Session

创建 Session，将 Seedance Managed Agent 与 Environment 绑定。创建成功后，Session 处于 `idle`，不会自动开始任务。

```Bash
#!/usr/bin/env bash
set -euo pipefail

: "${ARK_API_KEY:?Set ARK_API_KEY before running this script}"
: "${AGENT_ID:?Set AGENT_ID to the Seedance Managed Agent ID}"
: "${ENVIRONMENT_ID:?Set ENVIRONMENT_ID to the cloud environment ID}"

ARK_BASE_URL="${ARK_BASE_URL:-https://ark.cn-beijing.volces.com/api/v3}"

request_json() {
  local method="$1"
  local url="$2"
  shift 2
  local response_file
  local status

  response_file=$(mktemp)
  if status=$(
    curl -sS -o "$response_file" -w "%{http_code}" \
      -X "$method" "$url" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      "$@"
  ); then
    if [[ "$status" == 2[0-9][0-9] ]]; then
      cat "$response_file"
      rm -f "$response_file"
      return 0
    fi
    printf 'HTTP %s from %s\n' "$status" "$url" >&2
  else
    printf 'Request failed before receiving an HTTP response from %s.\n' \
      "$url" >&2
  fi

  if [[ -s "$response_file" ]]; then
    cat "$response_file" >&2
    printf '\n' >&2
  fi
  rm -f "$response_file"
  return 1
}

session_payload=$(jq -n \
  --arg agent "$AGENT_ID" \
  --arg environment "$ENVIRONMENT_ID" \
  '{
    agent: $agent,
    environment_id: $environment,
    title: "Coffee campaign visual creation"
  }')

session=$(
  request_json POST "$ARK_BASE_URL/sessions" \
    -H "Content-Type: application/json" \
    -d "$session_payload"
)

SESSION_ID=$(jq -er '.id' <<<"$session")

echo "Session ID: $SESSION_ID"
```

期望输出：

```Plain Text
Session ID: sesn-yyyyMMddHHmmss-a1b2****e5
```

记录 `SESSION_ID`，发送任务、监听事件和查询产物时都需要使用该值。

### 第 4 步：发送创作任务并监听事件

先打开 SSE 事件流，再发送 `user.message`。这样可以从任务开始时连续观察 Agent 消息、工具调用和状态变化。

本示例让 Agent 先生成一张 16:9 的咖啡品牌主视觉，再以该图片为首帧生成 4 秒宣传视频。

```Bash
#!/usr/bin/env bash
set -euo pipefail

: "${ARK_API_KEY:?Set ARK_API_KEY before running this script}"
: "${SESSION_ID:?Set SESSION_ID to the visual creation Session ID}"

ARK_BASE_URL="${ARK_BASE_URL:-https://ark.cn-beijing.volces.com/api/v3}"

request_json() {
  local method="$1"
  local url="$2"
  shift 2
  local response_file
  local status

  response_file=$(mktemp)
  if status=$(
    curl -sS -o "$response_file" -w "%{http_code}" \
      -X "$method" "$url" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      "$@"
  ); then
    if [[ "$status" == 2[0-9][0-9] ]]; then
      cat "$response_file"
      rm -f "$response_file"
      return 0
    fi
    printf 'HTTP %s from %s\n' "$status" "$url" >&2
  else
    printf 'Request failed before receiving an HTTP response from %s.\n' \
      "$url" >&2
  fi

  if [[ -s "$response_file" ]]; then
    cat "$response_file" >&2
    printf '\n' >&2
  fi
  rm -f "$response_file"
  return 1
}

STREAM_DIR=$(mktemp -d)
STREAM_PIPE="$STREAM_DIR/events"
stream_error_file=$(mktemp)
mkfifo "$STREAM_PIPE"

cleanup_stream() {
  exec 3<&- 2>/dev/null || true
  if [[ -n "${STREAM_PID:-}" ]] && kill -0 "$STREAM_PID" 2>/dev/null; then
    kill "$STREAM_PID" 2>/dev/null || true
  fi
  if [[ -n "${STREAM_PID:-}" ]]; then
    wait "$STREAM_PID" 2>/dev/null || true
  fi
  rm -f "$STREAM_PIPE" "$stream_error_file"
  rmdir "$STREAM_DIR" 2>/dev/null || true
}
trap cleanup_stream EXIT

curl -sS -N --fail-with-body --max-time 1800 \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events/stream" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Accept: text/event-stream" >"$STREAM_PIPE" 2>"$stream_error_file" &
STREAM_PID=$!
exec 3<"$STREAM_PIPE"

# SSE only delivers events produced after the connection is established: wait for : ready before sending the task
stream_ready=false
while IFS= read -r line <&3; do
  if [[ "$line" == ": ready" ]]; then
    stream_ready=true
    break
  fi
done
if [[ "$stream_ready" != true ]]; then
  printf 'SSE stream closed before it was ready.\n' >&2
  exit 1
fi

task_payload=$(cat <<'EOF'
{
  "events": [
    {
      "type": "user.message",
      "content": [
        {
          "type": "text",
          "text": "为一家城市精品咖啡品牌制作一组新品宣传素材。先生成一张 16:9 的电影感主视觉：清晨城市街角，手冲咖啡放在窗边木桌上，暖色自然光，画面中不要出现文字，并保存为 /mnt/session/outputs/campaign-key-visual.jpg。再以这张图为首帧，生成一段 4 秒、16:9 的宣传视频，镜头缓慢推进，咖啡蒸汽自然上升，并保存为 /mnt/session/outputs/campaign-teaser.mp4。完成后总结两个文件的名称和生成结果。"
        }
      ]
    }
  ]
}
EOF
)

request_json POST \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events" \
  -H "Content-Type: application/json" \
  -d "$task_payload" >/dev/null

# Keep reading the same stream until the Session becomes idle; only stop_reason.type=end_turn counts as a normal end
seen_running=0
stream_result="ended"
while IFS= read -r line <&3; do
  [[ "$line" == data:* ]] || continue

  json="${line#data: }"
  event_type=$(jq -r '.type // empty' <<<"$json" 2>/dev/null || true)

  case "$event_type" in
    session.status_running)
      seen_running=1
      echo "[Session] running"
      ;;
    agent.tool_use)
      printf '[Tool] %s\n' "$(jq -r '.name // "unknown"' <<<"$json")"
      ;;
    agent.tool_result)
      jq -c '{type, tool_use_id, is_error}' <<<"$json"
      ;;
    agent.message)
      jq -r '.content[]? | select(.type == "text") | .text' <<<"$json"
      ;;
    session.error)
      jq . <<<"$json" >&2
      stream_result="error"
      break
      ;;
    session.status_idle)
      stop_reason=$(jq -r '.stop_reason.type // "unknown"' <<<"$json")
      if [[ "$stop_reason" == "end_turn" ]]; then
        echo "[Session] idle"
        stream_result="idle"
        break
      fi
      printf 'Session 未正常结束：stop_reason.type=%s\n' "$stop_reason" >&2
      jq . <<<"$json" >&2
      stream_result="stop_reason"
      break
      ;;
  esac
done

if [[ "$stream_result" != "idle" ]]; then
  if [[ -s "$stream_error_file" ]]; then
    cat "$stream_error_file" >&2
  fi
  printf 'SSE stream ended before the Session returned to idle.\n' >&2
  exit 1
fi
```

任务执行期间，终端会持续输出事件。期望看到的关键轨迹如下：

```Text
[Session] running
[Tool] GenImage
{"type":"agent.tool_result","tool_use_id":"...","is_error":false}
[Tool] GenVideo
{"type":"agent.tool_result","tool_use_id":"...","is_error":false}
<Agent 最终回复>
[Session] idle
```

根据任务内容，事件流中还可能穿插 `GeneralSearch`、`VisualSearch`、`ViewMedia`、`TodoWrite` 或 `record_search_quality` 等工具调用。工具调用的顺序和次数不固定。

`session.status_idle` 表示当前轮次结束。不要以单条 `agent.message` 或连接短暂中断判断任务完成。

> **注意**

> 视频生成通常需要数分钟。示例为 SSE 连接设置了 30 分钟超时，并在收到 `session.status_idle` 后主动结束监听。收到 `session.error` 时，应读取事件中的错误信息，不要直接重复提交任务，以免产生重复生成费用。如果事件流在 `idle` 前异常结束，示例会输出 curl 错误并返回非零状态。

### 第 5 步：查询并下载产物

Agent 将交付物写入 `/mnt/session/outputs/`。文件注册存在短暂延迟，因此示例会轮询 Files API，直到同时查询到图片和视频。

```Bash
#!/usr/bin/env bash
set -euo pipefail

: "${ARK_API_KEY:?Set ARK_API_KEY before running this script}"
: "${SESSION_ID:?Set SESSION_ID to the visual creation Session ID}"

ARK_BASE_URL="${ARK_BASE_URL:-https://ark.cn-beijing.volces.com/api/v3}"
OUTPUT_DIR="${OUTPUT_DIR:-./visual-creation-agent-output}"
files='{"data":[]}'
image_count=0
video_count=0

request_json() {
  local method="$1"
  local url="$2"
  shift 2
  local response_file
  local status

  response_file=$(mktemp)
  if status=$(
    curl -sS -o "$response_file" -w "%{http_code}" \
      -X "$method" "$url" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      "$@"
  ); then
    if [[ "$status" == 2[0-9][0-9] ]]; then
      cat "$response_file"
      rm -f "$response_file"
      return 0
    fi
    printf 'HTTP %s from %s\n' "$status" "$url" >&2
  else
    printf 'Request failed before receiving an HTTP response from %s.\n' \
      "$url" >&2
  fi

  if [[ -s "$response_file" ]]; then
    cat "$response_file" >&2
    printf '\n' >&2
  fi
  rm -f "$response_file"
  return 1
}

# Output registration is asynchronous, so wait for one image and one video.
for _ in $(seq 1 60); do
  files=$(
    request_json GET "$ARK_BASE_URL/files?scope_id=$SESSION_ID"
  )

  image_count=$(jq '[.data[]? | select((.mime_type // "") | startswith("image/"))] | length' <<<"$files")
  video_count=$(jq '[.data[]? | select((.mime_type // "") | startswith("video/"))] | length' <<<"$files")

  if [[ "$image_count" -ge 1 && "$video_count" -ge 1 ]]; then
    break
  fi

  sleep 2
done

if [[ "$image_count" -lt 1 || "$video_count" -lt 1 ]]; then
  echo "Expected image and video outputs were not registered in time." >&2
  jq . <<<"$files" >&2
  exit 1
fi

echo "Output files:"
jq -r '
  .data[]
  | select((.mime_type // "") | test("^(image|video)/"))
  | [.id, .filename, .mime_type]
  | @tsv
' <<<"$files"

mkdir -p "$OUTPUT_DIR"

jq -r '
  .data[]
  | select((.mime_type // "") | test("^(image|video)/"))
  | select(.download_url != null and .download_url != "")
  | [.filename, .download_url]
  | @tsv
' <<<"$files" |
  while IFS=$'\t' read -r filename download_url; do
    safe_name=$(basename "$filename")
    curl -sS --fail-with-body "$download_url" -o "$OUTPUT_DIR/$safe_name"
    echo "Downloaded: $OUTPUT_DIR/$safe_name"
  done
```

期望输出：

```Plain Text
Output files:
file-yyyyMMddHHmmss-a1b2*    campaign-key-visual.jpg    image/jpeg
file-yyyyMMddHHmmss-yyyy*    campaign-teaser.mp4        video/mp4
Downloaded: ./visual-creation-agent-output/campaign-key-visual.jpg
Downloaded: ./visual-creation-agent-output/campaign-teaser.mp4
```

脚本会读取 Files API 返回的 `download_url` 并直接下载文件，因此终端输出不会打印该字段。`download_url` 是服务端签发的临时下载地址，应在获得后及时使用，不要将其作为长期静态链接保存。

### 第 6 步：验证生成结果

按下表检查本次运行是否成功：

| 检查项           | 通过标准                                                              |
| ---------------- | --------------------------------------------------------------------- |
| Agent 创建       | 返回 `agent-` 开头的 `AGENT_ID`                                       |
| Environment 创建 | 返回 `env-` 开头的 `ENVIRONMENT_ID`                                   |
| Session 创建     | 返回 `sesn-` 开头的 `SESSION_ID`，初始状态为 `idle`                   |
| 任务执行         | 事件流先出现 `session.status_running`，最终出现 `session.status_idle` |
| 工具结果         | 图片和视频相关的 `agent.tool_result.is_error` 均为 `false`            |
| 产物注册         | Files API 至少返回一个 `image/*` 文件和一个 `video/*` 文件            |
| 本地文件         | `visual-creation-agent-output` 目录中存在可打开的图片和可播放的视频   |

如果事件流显示生成成功，但 Files API 尚未返回文件，继续等待注册完成。不要仅根据 Agent 的文本回复判断产物已经可下载。

### 运行完整脚本

以下脚本仅用于演示 Agent、Environment、Session、事件流和 Files API 的完整调用流程。

`CLEANUP_RESOURCES` 默认值为 `0`，脚本成功执行后会保留本次创建的 Agent、Environment 和 Session。如需自动清理，在运行脚本前执行 `export CLEANUP_RESOURCES=1`。脚本执行失败时不会自动清理，会输出已创建的资源 ID，可按需手动删除。

设置 `CLEANUP_RESOURCES=1` 时，清理会按 Session、Agent、Environment 的顺序删除本次创建的资源，删除后不可恢复；删除 Session 会清理方舟默认存储中的关联产物。

```Bash
#!/usr/bin/env bash
set -euo pipefail

: "${ARK_API_KEY:?Set ARK_API_KEY before running this script}"
: "${AGENT_MODEL_ID:?Set AGENT_MODEL_ID to a model shown for Seedance Managed Agent in the console}"
: "${IMAGE_MODEL_ID:?Set IMAGE_MODEL_ID to an image model shown for Seedance Managed Agent in the console}"
: "${VIDEO_MODEL_ID:?Set VIDEO_MODEL_ID to a video model shown for Seedance Managed Agent in the console}"

ARK_BASE_URL="${ARK_BASE_URL:-https://ark.cn-beijing.volces.com/api/v3}"
OUTPUT_DIR="${OUTPUT_DIR:-./visual-creation-agent-output}"
RUN_SUFFIX="${RUN_SUFFIX:-$(date +%Y%m%d%H%M%S)}"
SYSTEM_PROMPT='You are Seed Creation Agent, an interactive creation agent with a sandbox environment. You help users turn ideas, requirements, and source materials into finished creative deliverables.

Supported work includes, but is not limited to, images, videos, audio, scripts, copywriting, storyboards, prompts, presentations, documents, structured content, creative plans, and multi-file projects. Use the instructions below and the available tools to assist the user.'

AGENT_ID=""
ENVIRONMENT_ID=""
SESSION_ID=""
STREAM_PID=""

request_json() {
  local method="$1"
  local url="$2"
  shift 2
  local response_file
  local status

  response_file=$(mktemp)
  if status=$(
    curl -sS -o "$response_file" -w "%{http_code}" \
      -X "$method" "$url" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      "$@"
  ); then
    if [[ "$status" == 2[0-9][0-9] ]]; then
      cat "$response_file"
      rm -f "$response_file"
      return 0
    fi
    printf 'HTTP %s from %s\n' "$status" "$url" >&2
  else
    printf 'Request failed before receiving an HTTP response from %s.\n' \
      "$url" >&2
  fi

  if [[ -s "$response_file" ]]; then
    cat "$response_file" >&2
    printf '\n' >&2
  fi
  rm -f "$response_file"
  return 1
}

stop_stream() {
  if [[ -n "$STREAM_PID" ]]; then
    kill "$STREAM_PID" 2>/dev/null || true
  fi
}

cleanup_resources() {
  local cleanup_status=0

  if [[ -n "$SESSION_ID" ]]; then
    if ! request_json DELETE "$ARK_BASE_URL/sessions/$SESSION_ID" >/dev/null; then
      cleanup_status=1
    fi
  fi
  if [[ -n "$AGENT_ID" ]]; then
    if ! request_json DELETE "$ARK_BASE_URL/agents/$AGENT_ID" >/dev/null; then
      cleanup_status=1
    fi
  fi
  if [[ -n "$ENVIRONMENT_ID" ]]; then
    if ! request_json DELETE "$ARK_BASE_URL/environments/$ENVIRONMENT_ID" >/dev/null; then
      cleanup_status=1
    fi
  fi

  return "$cleanup_status"
}

on_exit() {
  local exit_code=$?

  trap - EXIT
  stop_stream

  if [[ "$exit_code" -ne 0 ]]; then
    if [[ -n "$SESSION_ID" || -n "$AGENT_ID" || -n "$ENVIRONMENT_ID" ]]; then
      printf 'Run failed. Resources created by this script were kept:\n  AGENT_ID=%s\n  ENVIRONMENT_ID=%s\n  SESSION_ID=%s\nDelete them manually if they are no longer needed.\n' \
        "$AGENT_ID" "$ENVIRONMENT_ID" "$SESSION_ID" >&2
    fi
  elif [[ "${CLEANUP_RESOURCES:-0}" == "1" ]]; then
    if ! cleanup_resources; then
      exit_code=1
    fi
  fi

  exit "$exit_code"
}

trap on_exit EXIT

# Create the preset Seedance Managed Agent.
agent_payload=$(jq -n \
  --arg name "visual-creation-agent-$RUN_SUFFIX" \
  --arg agent_model "$AGENT_MODEL_ID" \
  --arg image_model "$IMAGE_MODEL_ID" \
  --arg video_model "$VIDEO_MODEL_ID" \
  --arg system_prompt "$SYSTEM_PROMPT" \
  '{
    name: $name,
    description: "Generate campaign images and videos in one Session.",
    # The visual enhancement Agent requires high reasoning effort.
    model: {
      id: $agent_model,
      reasoning_effort: "high"
    },
    # Select the visual enhancement Agent type.
    base_agent: "ultra_vision_agent_preview",
    system: $system_prompt,
    tools: [
      # Mount the base tools, but disable web_search because general_search is enabled below.
      {
        type: "agent_toolset_20260916",
        default_config: {
          enabled: true
        },
        configs: [
          {name: "web_search", enabled: false}
        ]
      },
      # Disable multimodal defaults and explicitly enable the tools used by this tutorial.
      {
        type: "agent_toolset_multimodal_20260825",
        default_config: {
          enabled: false
        },
        configs: [
          {
            name: "image_generate",
            enabled: true,
            # A single configured model is also the default image model.
            models: [
              {id: $image_model, default: true}
            ]
          },
          {
            name: "video_generate",
            enabled: true,
            # A single configured model is also the default video model.
            models: [
              {id: $video_model, default: true}
            ]
          },
          {name: "visual_search", enabled: true},
          {name: "general_search", enabled: true},
          {name: "compose_video", enabled: true},
          {name: "todo_write", enabled: true}
        ]
      }
    ]
  }')

agent=$(
  request_json POST "$ARK_BASE_URL/agents" \
    -H "Content-Type: application/json" \
    -d "$agent_payload"
)
AGENT_ID=$(jq -er '.id' <<<"$agent")
echo "Agent ID: $AGENT_ID"

# Create a reusable cloud environment.
environment_payload=$(jq -n \
  --arg name "visual-creation-env-$RUN_SUFFIX" \
  '{
    name: $name,
    description: "Cloud environment for visual creation tasks.",
    config: {
      type: "cloud",
      networking: {type: "unrestricted"}
    }
  }')

environment=$(
  request_json POST "$ARK_BASE_URL/environments" \
    -H "Content-Type: application/json" \
    -d "$environment_payload"
)
ENVIRONMENT_ID=$(jq -er '.id' <<<"$environment")
echo "Environment ID: $ENVIRONMENT_ID"

# Create a Session that binds the Agent and environment.
session_payload=$(jq -n \
  --arg agent "$AGENT_ID" \
  --arg environment "$ENVIRONMENT_ID" \
  '{
    agent: $agent,
    environment_id: $environment,
    title: "Coffee campaign visual creation"
  }')

session=$(
  request_json POST "$ARK_BASE_URL/sessions" \
    -H "Content-Type: application/json" \
    -d "$session_payload"
)
SESSION_ID=$(jq -er '.id' <<<"$session")
echo "Session ID: $SESSION_ID"

# Open the event stream before sending the task.
(
  seen_running=0
  stream_error_file=$(mktemp)
  stream_result="ended"

  while IFS= read -r line; do
    [[ "$line" == data:* ]] || continue

    json="${line#data: }"
    event_type=$(jq -r '.type // empty' <<<"$json" 2>/dev/null || true)

    case "$event_type" in
      session.status_running)
        seen_running=1
        echo "[Session] running"
        ;;
      agent.tool_use)
        printf '[Tool] %s\n' "$(jq -r '.name // "unknown"' <<<"$json")"
        ;;
      agent.tool_result)
        jq -c '{type, tool_use_id, is_error}' <<<"$json"
        ;;
      agent.message)
        jq -r '.content[]? | select(.type == "text") | .text' <<<"$json"
        ;;
      session.error)
        jq . <<<"$json" >&2
        stream_result="error"
        break
        ;;
      session.status_idle)
        if [[ "$seen_running" -eq 1 ]]; then
          echo "[Session] idle"
          stream_result="idle"
          break
        fi
        ;;
    esac
  done < <(
    curl -sS -N --fail-with-body --max-time 1800 \
      "$ARK_BASE_URL/sessions/$SESSION_ID/events/stream" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      -H "Accept: text/event-stream" \
      2>"$stream_error_file"
  )

  if [[ "$stream_result" == "idle" ]]; then
    rm -f "$stream_error_file"
    exit 0
  fi

  if [[ "$stream_result" == "error" ]]; then
    rm -f "$stream_error_file"
    exit 1
  fi

  if [[ -s "$stream_error_file" ]]; then
    cat "$stream_error_file" >&2
  fi
  rm -f "$stream_error_file"
  echo "SSE stream ended before the Session returned to idle." >&2
  exit 1
) &
STREAM_PID=$!

sleep 2

task_payload=$(cat <<'EOF'
{
  "events": [
    {
      "type": "user.message",
      "content": [
        {
          "type": "text",
          "text": "为一家城市精品咖啡品牌制作一组新品宣传素材。先生成一张 16:9 的电影感主视觉：清晨城市街角，手冲咖啡放在窗边木桌上，暖色自然光，画面中不要出现文字，并保存为 /mnt/session/outputs/campaign-key-visual.jpg。再以这张图为首帧，生成一段 4 秒、16:9 的宣传视频，镜头缓慢推进，咖啡蒸汽自然上升，并保存为 /mnt/session/outputs/campaign-teaser.mp4。完成后总结两个文件的名称和生成结果。"
        }
      ]
    }
  ]
}
EOF
)

request_json POST \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events" \
  -H "Content-Type: application/json" \
  -d "$task_payload" >/dev/null

wait "$STREAM_PID"
STREAM_PID=""

# Wait for output registration, then download image and video files.
files='{"data":[]}'
image_count=0
video_count=0

for _ in $(seq 1 60); do
  files=$(
    request_json GET "$ARK_BASE_URL/files?scope_id=$SESSION_ID"
  )

  image_count=$(jq '[.data[]? | select((.mime_type // "") | startswith("image/"))] | length' <<<"$files")
  video_count=$(jq '[.data[]? | select((.mime_type // "") | startswith("video/"))] | length' <<<"$files")

  if [[ "$image_count" -ge 1 && "$video_count" -ge 1 ]]; then
    break
  fi

  sleep 2
done

if [[ "$image_count" -lt 1 || "$video_count" -lt 1 ]]; then
  echo "Expected image and video outputs were not registered in time." >&2
  jq . <<<"$files" >&2
  exit 1
fi

mkdir -p "$OUTPUT_DIR"

jq -r '
  .data[]
  | select((.mime_type // "") | test("^(image|video)/"))
  | select(.download_url != null and .download_url != "")
  | [.filename, .download_url]
  | @tsv
' <<<"$files" |
  while IFS=$'\t' read -r filename download_url; do
    safe_name=$(basename "$filename")
    curl -sS --fail-with-body "$download_url" -o "$OUTPUT_DIR/$safe_name"
    echo "Downloaded: $OUTPUT_DIR/$safe_name"
  done

echo "Resources:"
echo "  AGENT_ID=$AGENT_ID"
echo "  ENVIRONMENT_ID=$ENVIRONMENT_ID"
echo "  SESSION_ID=$SESSION_ID"
```

## 成本和性能建议

控制成本和等待时间时，优先采用以下做法：

- 先生成一张候选图，确认主体、构图和风格后再生成视频。

- 视频草稿先使用较短时长和较低分辨率，确认镜头运动后再提高规格。

- 任务已有明确参考素材时，不要求 Agent 额外搜索，减少搜索工具调用。

- 在系统提示词中约束最终文件数量和文件名，避免重复生成无用候选。

- 使用 SSE 等待终态，不要通过重复发送消息催促任务。

## 进阶方向

- **保持品牌视觉一致**：上传品牌图片并作为参考素材，详情请参见 [上传与挂载文件](https://ark.volcengine.com/region:cn-beijing/docs/upload-and-mount-files)。

- **长期保存生成产物**：为 Environment 配置自己的 TOS Bucket，详情请参见 [配置产物存储](https://ark.volcengine.com/region:cn-beijing/docs/configure-cloud-environment#configure-output-storage)。

- **控制高成本工具调用**：为图片和视频生成增加人工确认，详情请参见 [工具权限策略](https://ark.volcengine.com/region:cn-beijing/docs/tool-permission-policy)。

- **提高长任务的恢复能力**：处理 SSE 断线重连和事件去重，详情请参见 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)。

## 清理资源

确认图片和视频已经下载或转存后，按 Session、Agent、Environment 的顺序删除本教程创建的资源：

```Bash
#!/usr/bin/env bash
set -euo pipefail

: "${ARK_API_KEY:?Set ARK_API_KEY before running this script}"
: "${SESSION_ID:?Set SESSION_ID to the Session created by this tutorial}"
: "${AGENT_ID:?Set AGENT_ID to the Agent created by this tutorial}"
: "${ENVIRONMENT_ID:?Set ENVIRONMENT_ID to the Environment created by this tutorial}"

ARK_BASE_URL="${ARK_BASE_URL:-https://ark.cn-beijing.volces.com/api/v3}"

request_json() {
  local method="$1"
  local url="$2"
  shift 2
  local response_file
  local status

  response_file=$(mktemp)
  if status=$(
    curl -sS -o "$response_file" -w "%{http_code}" \
      -X "$method" "$url" \
      -H "Authorization: Bearer $ARK_API_KEY" \
      "$@"
  ); then
    if [[ "$status" == 2[0-9][0-9] ]]; then
      cat "$response_file"
      rm -f "$response_file"
      return 0
    fi
    printf 'HTTP %s from %s\n' "$status" "$url" >&2
  else
    printf 'Request failed before receiving an HTTP response from %s.\n' \
      "$url" >&2
  fi

  if [[ -s "$response_file" ]]; then
    cat "$response_file" >&2
    printf '\n' >&2
  fi
  rm -f "$response_file"
  return 1
}

# Delete child resources before their dependencies.
request_json DELETE "$ARK_BASE_URL/sessions/$SESSION_ID" >/dev/null

request_json DELETE "$ARK_BASE_URL/agents/$AGENT_ID" >/dev/null

request_json DELETE "$ARK_BASE_URL/environments/$ENVIRONMENT_ID" >/dev/null

echo "Deleted Session, Agent, and Environment."
```

> **注意**

> 只删除本教程创建、且已经记录精确 ID 的资源。删除 Session 会清理方舟默认存储中的关联产物；如果 Environment 配置了自己的 TOS Bucket，删除 Session 不会删除 Bucket 中的对象。

<a id="doc-2851837"></a>

---

## 使用知识视频 API 生成讲解视频

> 来源：[https://docs.volcengine.com/docs/82379/2851837?lang=zh](https://docs.volcengine.com/docs/82379/2851837?lang=zh)

## 场景说明

知识视频是 Managed Agents（MA）的视频制作场景。通过知识视频场景 API 可以把你已有的资料做成带画面、配音和字幕的讲解视频。比如，你可以提交一份差旅报销指南，再加一句「给新员工讲清楚，出差回来要准备哪些票据、怎么提交报销申请」。API 会根据指南编写脚本、制作视频，完成后在会话中返回成片下载链接。

需要读取飞书文档时，先配置授权再提交，流程见[使用飞书文档材料](https://www.volcengine.com/docs/82379/2851837#feishu-material)。

## 核心概念

接入知识视频服务，只需要和会话、消息打交道。会话承载一次视频制作任务，消息用于提交材料、接收进度和结果。Agent、运行环境和模型都由服务端配置好，无需自行创建。

| 概念    | 说明                                                                         | 本教程中的角色             |
| ------- | ---------------------------------------------------------------------------- | -------------------------- |
| Session | 一次视频制作任务的上下文容器。每条视频使用一个独立会话。                     | 承载一条视频的完整制作过程 |
| Event   | 向 Session 追加的输入（`user.message`）或服务返回的消息（`agent.message`）。 | 提交材料、接收进度与结果   |
| SSE     | 服务端主动推送事件的实时通道。                                               | 实时观察制作进度           |
| scene   | 创建 Session 时的场景标记。知识视频固定使用 `knowledge-video`。              | 区分业务场景               |

## 前置条件

### 开通服务与模型

按以下步骤接入：

1. 使用调用方账号进入 [Managed Agents 开通页面](https://ark.volcengine.com/region:cn-beijing/openManagement?advancedActiveKey=manageAgent)，开通服务，并确认该账号已获得知识视频场景使用权限。操作说明见 [MA 快速入门（控制台）](https://ark.volcengine.com/region:cn-beijing/docs/quick-start-console)。

2. 进入方舟 [开通管理](https://ark.volcengine.com/region:cn-beijing/openManagement)，分别开通 DeepSeek、Seedream、Seedance。已开通的模型无需重复开通。

3. 进入 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey)，创建或选用具有相应访问权限的 API Key，并保存在调用方服务端。

以下为制作视频所需的模型与资源：

| 模型名称                  | 用途                                                         | 模型 / 资源 ID                   |
| ------------------------- | ------------------------------------------------------------ | -------------------------------- |
| DeepSeek\-V4.1\-Flash     | 理解材料、生成剧本与调度工具                                 | `deepseek-v4-1-flash-261017`     |
| Seedream\-5.0\-pro 260628 | 生成图片素材                                                 | `doubao-seedream-5-0-pro-260628` |
| Seedance\-2.5 260628      | 生成视频素材；人物连续动作、自然变化或复杂运镜等镜头可能用到 | `doubao-seedance-2-5-260628`     |
| 豆包语音合成 2.0          | 生成旁白                                                     | `seed-tts-2.0`                   |
| Seed\-Audio\-1.0          | 按需生成纯音乐配乐                                           | `seed-audio-1.0`                 |

使用自有语音资源时，在豆包语音控制台选择目标项目，开通旁白或配乐所需模型，获取该项目的语音 API Key 并配置在服务端。提交知识视频制作请求时仍使用方舟 API Key。开通与状态说明见 [模型开通指引](https://ark.volcengine.com/region:cn-beijing/docs/activation-management)。

### 配置调用环境

本地已安装 `curl` 7.76.0 或更高版本。

将 API Key 和接入地址配置为环境变量：

```Bash
export ARK_API_KEY="<YOUR_API_KEY>"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
```

向方舟 API 发请求时携带 API Key，在请求头中指定 Bearer 鉴权。有 JSON 请求体的请求同时声明 JSON 格式：

```Plain
Authorization: Bearer <YOUR_API_KEY>
Content-Type: application/json
```

保存响应头中的 `X-Request-Id`，排查请求时使用。

> **注意**

> API Key 会授权模型调用和会话操作。仅在服务端环境中使用，不要写入前端代码、日志或截图。

## 准备材料

### 材料格式要求

根据你手头的材料类型选择提交方式：

- **纯文本制作要求**：直接写入 `text` 内容块。

- **PDF、图片或视频文件**：把可读取的文件地址填入对应内容块的 `source.url`，支持 PDF、JPG/JPEG、PNG、GIF、WEBP、BMP、TIFF、ICO、ICNS、SGI、JP2、HEIC、HEIF 图片，以及 MP4、AVI、MOV 视频。

- **飞书在线文档**：先完成授权并关联用户 Vault，再把文档链接写入 `text`，流程见[使用飞书文档材料](https://www.volcengine.com/docs/82379/2851837#feishu-material)。

> **说明**

> Word、PPT 等格式不在文档清单内，先导出为 PDF 再提交。TXT 等纯文本材料可将正文直接写入 `text`。

### 编写制作要求

材料需写清主题、事实、关键数字、结论、受众和重点。缺失或矛盾的内容先确认再提交。

想指定某一镜使用 Seedance 时，可以写清起始画面、镜头动作和落点。例如：「请用 Seedance 制作开场的连续镜头。从温室外的全景开始，镜头缓缓穿过打开的玻璃门，沿着一排幼苗推进，最后停在叶尖的水珠上。」有参考图时写明对应哪一镜。

### 上传材料

本地文件、较大的图片或视频，先上传到 Files API 取得 `download_url`，再填入 `source.url`。已有可读取的 HTTPS 地址时，直接填入 `source.url`。

文件材料通过 `source` 指定来源：

| **source.type** | 必填字段             | 要求                                                              |
| --------------- | -------------------- | ----------------------------------------------------------------- |
| `url`           | `url`                | 可直接读取文件的 HTTPS 地址，主机名不能为空，不能包含用户名或密码 |
| `base64`        | `media_type`、`data` | 文件的媒体类型与 Base64 编码内容，不能同时提供 `url`              |

`source.url` 必须直接指向文件，不能使用需要登录的网页、知识库入口或数据库地址。需要凭据的文件先取得可直接下载的签名地址。本场景不支持 `source.type=file` 和 `source.file_id`。

上传文件到 Files API，在调用方服务端或受控本机执行。设置 `purpose=agent` 以取得 `download_url`：

```Bash
curl -sS --fail-with-body \
  "$ARK_BASE_URL/files" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -F 'purpose=agent' \
  -F 'file=@/absolute/path/facts.pdf'
```

文件上传使用 multipart/`form-data`，由 curl 的 `-F` 自动生成请求头，不要沿用 `Content-Type: application/json`。

每次上传一个文件。已有公网可读取的文件地址时，用 `--form-string "url=$SOURCE_FILE_URL"` 替代 `-F 'file=@...'`。

上传响应包含文件 `id`、`status` 等字段，但不保证返回 `download_url`。使用文件 ID 查询详情，确认可用并取得下载地址：

```Bash
export INPUT_FILE_ID='<FILE_ID_FROM_UPLOAD_RESPONSE>'
curl -sS --fail-with-body \
  "$ARK_BASE_URL/files/$INPUT_FILE_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

若 `status=processing`，继续查询；可从每 2 秒查询一次、最多等待 10 分钟开始配置，这两个数值是调用方示例值，不是服务承诺。取得 `status=active` 和有效的 `download_url` 后，再提交材料。文件详情示例：

```json
{
  "object": "file",
  "id": "file-facts-example",
  "purpose": "agent",
  "filename": "facts.pdf",
  "status": "active",
  "download_url": "https://example.com/files/facts.pdf?signature=example"
}
```

输入文件的 `download_url` 有效期为 24 小时，最多支持 100 次下载；文件默认保留 7 天，可通过 `expire_at` 设置为 1–30 天。链接有效期与文件保留期相互独立。跨天复用前，确认文件仍存在、`status=active`，且下载链接在实际读取时仍可用。

浏览器上传较大文件时，让浏览器直传 TOS，业务后端只处理签名和完成通知，避免大文件压垮业务入口。完整链路：

1. 浏览器选文件。

2. 后端签发 PUT 上传地址。

3. 浏览器直接上传 TOS。

4. 后端核验对象并签发 GET 读取地址。

5. Files API 以 `url` 导入。

6. 查询至 `active` 取得 `download_url`，填入 `source.url`。

需要弱网续传时，接入 TOS SDK 的分片上传与断点续传。Files API 上传的更多细节见 [上传文件](https://ark.volcengine.com/region:cn-beijing/docs/upload-files-api)。

### 文件材料提交示例

材料为 PDF 时，将示例中的文件地址替换为可读取的真实地址：

```Bash
curl -sS --fail-with-body \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H 'Content-Type: application/json' \
  -d @- <<'JSON'
{
  "events": [
    {
      "type": "user.message",
      "content": [
        {
          "type": "text",
          "text": "根据所附文档制作一条约 60 秒的中文科普视频《缓存是什么》，面向没有技术背景的普通观众，保留关键事实与结论。"
        },
        {
          "type": "document",
          "title": "缓存是什么：事实材料",
          "context": "作为讲解内容依据",
          "source": {
            "type": "url",
            "url": "https://example.com/cache-explainer/facts.pdf"
          }
        }
      ]
    }
  ]
}
JSON
```

提交后按[实时接收进度与结果](https://www.volcengine.com/docs/82379/2851837#step-3-receive-progress)查询会话消息，确认材料读取和制作进度。

## 一句话做成片

以下示例创建一条约 60 秒的中文科普视频《缓存是什么》，面向没有技术背景的观众。按创建会话、提交制作要求、接收消息、下载视频四步调用。每条视频使用一个独立会话。

示例中的 ID、时间、消息和 URL 均为示意值。

### 第 1 步：创建会话

Session 是一次视频制作任务的上下文容器，后续提交材料和接收消息都挂在这个会话下。先创建会话：

```Bash
curl -sS --fail-with-body \
  "$ARK_BASE_URL/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "scene": "knowledge-video",
    "title": "缓存是什么",
    "tags": [
      {"key": "client_job_id", "value": "your_client_job_id"}
    ]
  }'
```

成功后返回 HTTP 200 和会话信息。此时尚未开始制作。

```json
{
  "id": "sesn-cache-explainer-example",
  "type": "session",
  "created_at": "2026-11-14T02:00:00Z",
  "updated_at": "2026-11-14T02:00:00Z",
  "status": "idle",
  "vault_ids": [],
  "tags": [
    {
      "key": "client_job_id",
      "value": "your_client_job_id"
    }
  ],
  "title": "缓存是什么",
  "scene": "knowledge-video"
}
```

保存返回的会话 `id`，后续请求使用该值：

```Bash
export SESSION_ID='<SESSION_ID_FROM_CREATE_RESPONSE>'
```

> **说明**

> 创建会话不是幂等操作。网络超时或连接中断时，不要自动重复创建。调用方为每次业务创建生成唯一的 `client_job_id`，写入会话标签；创建响应丢失后的恢复方式见[请求结果不明时的处理](https://www.volcengine.com/docs/82379/2851837#submit-uncertain)。

### 第 2 步：提交制作要求

在刚创建的会话中提交一句制作要求，即可开始制作视频：

```Bash
curl -sS --fail-with-body \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H 'Content-Type: application/json' \
  -d @- <<'JSON'
{
  "events": [
    {
      "type": "user.message",
      "content": [
        {
          "type": "text",
          "text": "做一条约 60 秒的中文科普视频，用生活中的例子讲清楚什么是缓存。"
        }
      ]
    }
  ]
}
JSON
```

如需实时接收进度，先建立 SSE 连接。保持该终端运行，在另一个已配置环境变量的终端中提交材料：

```Bash
curl -sS --fail-with-body -N \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events/stream" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H 'Accept: text/event-stream'
```

- `events[].id` 为可选字段，用于关联业务记录。填写时，每次提交使用稳定且唯一的值。

- 时长、语言、风格等要求直接写在 `text` 中，它们是制作目标，不是精确保证。

- 每次请求 `events` 必须恰好包含 1 条事件。

成功时返回 HTTP 200 和提交回执：

```json
{
  "data": [
    {
      "id": "evt-cache-explainer-user-example",
      "type": "user.message",
      "content": null
    }
  ]
}
```

HTTP 200 表示已接收，视频尚未完成。回执的 `data[].id` 可能与客户端事件 ID 不同，`content` 可能为 `null`，不能当作成片结果。

#### 提交限制

每次提交消息时：

- 恰好 1 条 `user.message`。

- 1–20 个内容块，至少 1 个非空 `text`。

- 单个文本块最多 32,000 个 Unicode 字符。

- 会话标题最多 255 个 UTF\-8 字节。

- 视频 `source.fps` 可选，范围 0.2–5。

> **说明**

> 以上限制仅用于请求校验，不保证成片时长、质量或文件解析效果。

### 第 3 步：接收进度与结果

进度和结果通过 `agent.message` 事件返回。使用 SSE 时，直接读取连接上的实时消息：

```Plain
id: evt-cache-explainer-progress-example
data: {"id":"evt-cache-explainer-progress-example","type":"agent.message","processed_at":"2026-11-14T02:01:00Z","content":[{"type":"text","text":"正在根据材料编排《缓存是什么》的讲解结构。"}]}

: heartbeat
```

- 连接每 15 秒发送一次注释心跳。

- 连接断开后，通过查询消息历史分页补读，按事件 `id` 去重。目前不支持 `Last-Event-ID` 断点续传，也不会重放建立连接之前的消息。

- 连接关闭不代表制作已经完成。

不使用 SSE 时，轮询消息历史接收进度和结果：

```Bash
curl -sS --fail-with-body --get \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  --data-urlencode 'types=agent.message' \
  --data-urlencode 'types=session.status_idle' \
  --data-urlencode 'order=desc' \
  --data-urlencode 'limit=20'
```

`order=desc` 按时间倒序返回。返回示例：

```json
{
  "data": [
    {
      "id": "evt-cache-explainer-result-example",
      "type": "agent.message",
      "processed_at": "2026-11-14T02:05:00Z",
      "content": [
        {
          "type": "text",
          "text": "《缓存是什么》讲解视频已生成：[缓存是什么.mp4](https://example.com/outputs/cache-explainer.mp4?signature=example)"
        }
      ]
    },
    {
      "id": "evt-cache-explainer-progress-example",
      "type": "agent.message",
      "processed_at": "2026-11-14T02:01:00Z",
      "content": [
        {
          "type": "text",
          "text": "正在根据材料编排《缓存是什么》的讲解结构。"
        }
      ]
    }
  ],
  "next_page": "page-token-example"
}
```

轮询时注意：

- 每轮先省略 `page` 查询最新一页，按事件 `id` 去重。两轮之间新增消息超过一页时，继续传 `next_page` 补读中间消息，直到读到已处理的边界或服务不再返回 `next_page`。

- 按返回的 `processed_at` 时间顺序处理消息，不假定事件 ID 可以排序。

- 以事件 `id` 识别同一条消息。再次读到同一 ID 时，检查返回内容是否有变化；链接尚未可用的结果事件单独保留，通过历史分页找回并检查最新返回内容。

- 设定查询间隔和总等待上限。遇到 HTTP 429 时，按返回的 `retry_after` 等待；未返回该字段时逐步延长查询间隔。

根据新消息继续处理：

- 收到视频下载链接：进入第 4 步。

- 文本是进度说明：继续接收。

- 文本要求确认方案、选择风格、补充材料或澄清制作要求：在[在同一会话中确认方案或补充材料](https://www.volcengine.com/docs/82379/2851837#supplement-material)的规则下，于同一会话回复后继续接收。

- 出现 `session.status_idle` 且 `stop_reason.type` 为 `retries_exhausted`：本轮处理失败，见[处理失败](https://www.volcengine.com/docs/82379/2851837#handle-failure)。

- 等待超时：先查看消息记录。服务可能仍在制作，自动重新提交可能导致重复制作。

### 第 4 步：下载并保存成片

结果消息可能返回纯 HTTPS 下载地址、Markdown 链接，或用反引号包裹的 URL。以下为 Markdown 链接示例：

```Plain
[缓存是什么.mp4](https://example.com/outputs/cache-explainer.mp4?signature=example)
```

Markdown 链接取括号内的完整地址；纯 URL 使用原地址；反引号包裹的 URL 只去除两侧反引号。提取出的地址以 `https://` 开头，并完整保留 `?` 后的签名参数。

若结果仍显示 `/mnt/session/outputs/` 等内部文件路径，表示当前响应没有可直接使用的下载地址，不要将内部路径自行拼接为公网 URL。重新查询相关结果事件，即使事件 ID 未变，也重新检查返回内容。以实际返回的有效链接为准。

```Bash
curl -sS --fail-with-body "<DOWNLOAD_URL_FROM_RESULT_MESSAGE>" -o cache-explainer.mp4
```

下载无需 API Key。文件名和格式以实际链接为准。成片下载链接的签名有效期为 30 天，文件保留期另行约定，取得成片后尽快转存。

> **说明**

> 下载成功不等于成片验收通过。下载后检查能否完整播放、事实与材料一致、时长和画幅符合要求，并核对旁白、字幕及其时间对应关系。

## 判断进展与结果

提交回执和会话状态用于判断不同阶段，均不能单独作为视频制作完成的依据：

| 信号                      | 含义                                                     |
| ------------------------- | -------------------------------------------------------- |
| 提交制作请求返回 HTTP 200 | 请求已受理，不代表视频已制作完成                         |
| 会话 `status=idle`        | 当前空闲；可能尚未开始、本轮结束或等待用户确认、补充材料 |

视频链接位于 `agent.message` 文本中。目前没有独立的视频结果字段或统一的成功事件，不能仅凭出现 HTTPS 链接判断制作成功。结合消息内容、下载文件和验收结果判断。

| 信号                                                                    | 说明             | 下一步                                                                                                    |
| ----------------------------------------------------------------------- | ---------------- | --------------------------------------------------------------------------------------------------------- |
| 提交接口返回 HTTP 200                                                   | 请求已被接收     | 保存回执，开始接收新消息                                                                                  |
| 出现进度类 `agent.message`                                              | 制作进行中       | 继续接收                                                                                                  |
| 出现含 `https://` 下载链接的 `agent.message`                            | 有可下载的文件   | 下载、核对并转存                                                                                          |
| 出现请求补充材料的 `agent.message`                                      | 服务需要更多信息 | 按[在同一会话中确认方案或补充材料](https://www.volcengine.com/docs/82379/2851837#supplement-material)处理 |
| 出现 `session.status_idle` 且 `stop_reason.type` 为 `retries_exhausted` | 本轮处理失败     | 保留会话 ID 与请求 ID，排查后再决定是否重新提交                                                           |
| 会话状态为 `failed` 或 `terminated`                                     | 会话失败或已终止 | 查看已有消息，不要继续向该会话提交                                                                        |

会话状态通过 `GET $ARK_BASE_URL/sessions/{session_id}` 查询：

| **status**                                  | 含义                                                     |
| ------------------------------------------- | -------------------------------------------------------- |
| `initializing`、`rescheduling`、`upgrading` | 准备中或切换中，稍后再查                                 |
| `running`                                   | 执行中                                                   |
| `idle`                                      | 当前空闲；可能尚未开始、本轮结束或等待用户确认、补充材料 |
| `failed`                                    | 会话失败                                                 |
| `terminated`                                | 会话已终止                                               |

### 在同一会话中确认方案或补充材料

收到明确的确认或补充请求时，在原会话发送新的 `user.message`；普通进度通知继续等待。

确认方案的回复示例：

```json
{
  "events": [
    {
      "type": "user.message",
      "content": [
        {
          "type": "text",
          "text": "按刚才推荐的方案继续制作。"
        }
      ]
    }
  ]
}
```

补充材料的回复示例：

```json
{
  "events": [
    {
      "type": "user.message",
      "content": [
        {
          "type": "text",
          "text": "补充说明：讲到缓存更新时，请用一个生活中的例子说明旧内容是怎样出现的，全片避免使用专业术语。"
        }
      ]
    }
  ]
}
```

同一会话内，等上一条消息有回复后再提交下一条，避免并发提交导致归属不清。

### 处理失败

Agent 本轮重试耗尽时，消息历史返回以下事件：

```json
{
  "id": "evt-cache-explainer-failed-example",
  "type": "session.status_idle",
  "processed_at": "2026-11-14T02:10:00Z",
  "stop_reason": {
    "type": "retries_exhausted"
  }
}
```

保留会话 ID 与请求 ID，排查后再决定是否重新提交。单次工具调用出错（`is_error`）可能会在执行过程中被处理掉，不能据此判定整条视频失败。

## 使用飞书文档材料

以飞书文档作为材料时，先取得用户授权，将访问凭据保存到 Credential，再创建关联 Vault 的会话并提交文档链接。仅使用文字或可直接下载的文件时，无需配置飞书授权。

### 配置飞书应用

在 [飞书开放平台](https://open.feishu.cn) 创建或选择已有应用（「创建或选择应用 → 凭证与基础信息」），取得 App ID 和 App Secret。申请以下用户身份权限并发布使其生效：

- `offline_access`：获取刷新令牌，持续访问已授权数据。

- `wiki:node:read`：解析 Wiki 节点及其底层文档。

- `docx:document:readonly`：读取新版文档的正文与文档信息。

在应用安全设置中登记完整的回调地址，例如 `https://app.example.com/oauth/feishu/callback`，由调用方后端提供对应的 GET 路由。授权请求与换 Token 请求使用同一个 `redirect_uri`。

### 完成用户授权并换取 Token

在业务页面提供飞书授权入口，后端引导用户完成授权，回调后换取用户访问令牌（UAT）和刷新令牌。

快速联调时，可在 [飞书 API 调试台](https://open.feishu.cn/api-explorer/) 切换到对应应用，选择 `user_access_token` 并点击获取 Token，完成用户授权。调试台获取的 Token 仅用于临时联调，不含 `refresh_token`。正式接入按 OAuth 流程取得完整授权信息，详见 [获取授权码](https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/reference/authen-v1/authen-request) 和 [获取 user_access_token](https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/reference/authen-v1/authen/access_token)。

核心流程：

1. 后端生成 `state` 并绑定当前用户会话，跳转飞书授权页。

2. 用户授权后，回调携带 `code` 和 `state`，后端校验 `state` 后一次性消费。

3. 用 `code` 向飞书换取 `access_token` 和 `refresh_token`，并校验 `scope` 覆盖所需权限。

授权码有效期为 5 分钟且仅能使用一次。取得令牌后，`auth` 对象包含 UAT、过期时间和刷新配置，继续保存凭据。

### 创建 Vault 并保存凭据

按终端用户维护 Vault 映射。首次接入时创建 Vault：

```Bash
curl -sS --fail-with-body \
  "$ARK_BASE_URL/vaults" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"scene":"knowledge-video","display_name":"缓存讲解材料授权"}'
```

保存返回的 Vault `id`：

```Bash
export VAULT_ID='<VAULT_ID_FROM_CREATE_RESPONSE>'
```

将授权取得的 `auth` 保存到该 Vault，创建 Credential：

```Bash
curl -sS --fail-with-body \
  "$ARK_BASE_URL/vaults/$VAULT_ID/credentials" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H 'Content-Type: application/json' \
  -d @- <<'JSON'
{
  "display_name": "飞书用户授权",
  "auth": {
    "type": "env_oauth",
    "secret_name": "LARKSUITE_CLI_USER_ACCESS_TOKEN",
    "access_token": "<FEISHU_USER_ACCESS_TOKEN>",
    "expires_at": "<EXPIRES_AT>",
    "networking": {"type": "limited", "allowed_hosts": ["open.feishu.cn"]},
    "refresh": {
      "client_id": "<APP_ID>",
      "refresh_token": "<REFRESH_TOKEN>",
      "token_endpoint": "https://accounts.feishu.cn/oauth/v3/token",
      "scope": "offline_access wiki:node:read docx:document:readonly",
      "token_endpoint_auth": {"type": "client_secret_post", "client_secret": "<APP_SECRET>"}
    }
  }
}
JSON
```

保存返回的 Credential `id`，并在业务后端保存用户与 Vault ID、Credential ID 的对应关系。查询响应仅返回公开配置，`access_token`、`refresh_token`、`client_secret` 等秘密值不会回传。

### 创建会话并提交飞书链接

创建会话时，通过 `vault_ids` 关联该用户的 Vault：

```Bash
curl -sS --fail-with-body \
  "$ARK_BASE_URL/sessions" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H 'Content-Type: application/json' \
  -d @- <<JSON
{
  "scene": "knowledge-video",
  "title": "缓存是什么",
  "vault_ids": ["$VAULT_ID"],
  "tags": [
    {"key": "client_job_id", "value": "your_client_job_id"}
  ]
}
JSON
```

保存返回的会话 `id`，将飞书文档链接放入 `text` 内容块提交。飞书文档链接通过已配置的授权读取，不填入 `source.url`，也无需先上传到 Files：

```Bash
curl -sS --fail-with-body \
  "$ARK_BASE_URL/sessions/$SESSION_ID/events" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H 'Content-Type: application/json' \
  -d @- <<'JSON'
{
  "events": [
    {
      "id": "cache-explainer-feishu-001",
      "type": "user.message",
      "content": [
        {
          "type": "text",
          "text": "请读取飞书文档 https://example.feishu.cn/docx/<DOC_TOKEN>，以其中的材料制作一条约 60 秒的中文科普视频《缓存是什么》，面向没有技术背景的观众，保留关键事实与结论。"
        }
      ]
    }
  ]
}
JSON
```

提交后按[实时接收进度与结果](https://www.volcengine.com/docs/82379/2851837#step-3-receive-progress)查询会话消息，确认材料读取和制作进度。首次接入时，可先在独立会话中请求读取文档并返回部分内容，与用户可见正文核对，确认读取成功后再提交制作要求。

### 飞书授权与读取错误

处理飞书相关错误时，先确定失败发生在授权页、回调、换 Token、刷新还是文档读取阶段，再按返回的错误码处理：

| 发生阶段        | 错误                                            | 处理方式                                                     |
| --------------- | ----------------------------------------------- | ------------------------------------------------------------ |
| 授权页          | 20029：`redirect_uri` 不合法                    | 核对授权 URL 中的 `redirect_uri`，确认完整回调登记在同一应用 |
| 授权页          | 20027：`scope` 含未申请权限                     | 检查应用权限申请、发布状态及请求的 `scope`                   |
| 授权回调        | `error=access_denied`：用户拒绝                 | 核对 `state` 后显示取消结果，结束本次授权                    |
| 换 Token        | 20002：App Secret 错误；20024：客户端不匹配     | 核对 App ID、App Secret 和授权码所属应用                     |
| 换 Token        | 20003、20004、20065：授权码无效、到期或已使用   | 重新授权取得新 `code`                                        |
| 刷新 Token      | 20026、20037、20064：刷新令牌无效、到期或已撤销 | 重新授权，更新原 Credential 的完整授权配置                   |
| 飞书 OpenAPI    | 99991679：接口权限不足                          | 核对接口所需的应用权限与授权 `scope`，补齐后重新授权         |
| 读取 Wiki、Docx | 131006（Wiki）、1770032（Docx）                 | 检查用户对节点或文档的阅读权限                               |

API Key 鉴权失败与飞书 Token 失效是两类问题。前者检查调用账号、API Key 和环境；后者检查飞书授权、Token 有效期与文档权限。

## 错误处理

### 常见错误码

业务错误通常返回统一结构，请求 ID 在响应头 `X-Request-Id` 里：

```json
{
  "error": {
    "code": "InvalidSession.NotFound",
    "message": "Session not found",
    "retryable": false
  }
}
```

| HTTP | 错误码                    | 处理方式                                                                                                     |
| ---- | ------------------------- | ------------------------------------------------------------------------------------------------------------ |
| 400  | `InvalidParameter`        | 检查字段、素材来源和参数组合，修正后再提交                                                                   |
| 401  | `AuthenticationError`     | 检查 API Key 和接入环境                                                                                      |
| 403  | `AccessDenied`            | 权限不足；携带请求 ID 联系服务提供方                                                                         |
| 404  | `InvalidSession.NotFound` | 检查会话 ID、账号和环境；不要自动重试                                                                        |
| 409  | `ResourceConflict`        | 会话已结束或不可提交，或同一客户端事件 ID 与已提交内容冲突；核对会话和提交内容                               |
| 413  | 以 HTTP 413 识别          | 缩小请求体，较大的素材改用 URL 或直传 TOS 后导入                                                             |
| 429  | `RateLimitExceeded`       | 按 `retry_after` 等待后重试                                                                                  |
| 429  | `QueueFull`               | 服务繁忙，请求未被接收；按 `retry_after` 等待后，用相同的事件 ID 和内容重试                                  |
| 503  | `QueuePaused`             | 服务暂停接收新消息；等待恢复后，用相同的事件 ID 和内容重试                                                   |
| 503  | `ServiceUnavailable`      | 服务依赖不可用；按[请求结果不明时的处理](https://www.volcengine.com/docs/82379/2851837#submit-uncertain)处理 |

入口或代理返回的错误可能不符合上述 JSON 结构，尤其是 HTTP 413。先检查 HTTP 状态与 `Content-Type`，再尝试解析正文。

### 请求结果不明时的处理

网络超时、断连或返回 `ServiceUnavailable` 时，提交可能已被接收，也可能没有。不要立即自动重发：

1. 保留会话 ID、客户端事件 ID、完整提交内容、提交时间，以及已拿到的请求 ID 和回执事件 ID。

2. 服务支持幂等重放时，用相同的事件 ID 和完全相同的内容重试。此前已受理会返回同一回执，不创建重复制作请求；同一 ID 对应不同内容时返回 409。

3. 不满足重试条件时，通过会话消息历史核对本次提交。相同文字不能作为确认本次提交已被接收的依据。

4. 无法关联本次提交的，停止自动重发，记录「提交结果未知」并联系服务提供方核对。

创建会话同样不是幂等操作。调用方为每次业务创建生成唯一的 `client_job_id`，写入会话标签用于查询。创建响应丢失后，按该标签查询会话列表；未找到匹配会话时，联系服务提供方核对，不要直接重建。

## 接口参考

| 用途                   | 方法与路径                                                                                      |
| ---------------------- | ----------------------------------------------------------------------------------------------- |
| 创建会话               | `POST https://ark.cn-beijing.volces.com/api/v3/sessions`                                        |
| 查询会话               | `GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}`                            |
| 查询会话列表           | `GET https://ark.cn-beijing.volces.com/api/v3/sessions`                                         |
| 删除会话               | `DELETE https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}`                         |
| 提交用户消息           | `POST https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/events`                    |
| 查询消息历史           | `GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/events`                     |
| 实时接收消息           | `GET https://ark.cn-beijing.volces.com/api/v3/sessions/{session_id}/events/stream`              |
| 上传文件               | `POST https://ark.cn-beijing.volces.com/api/v3/files`                                           |
| 查询文件详情           | `GET https://ark.cn-beijing.volces.com/api/v3/files/{file_id}`                                  |
| 创建 Vault             | `POST https://ark.cn-beijing.volces.com/api/v3/vaults`                                          |
| 查询 Vault 列表        | `GET https://ark.cn-beijing.volces.com/api/v3/vaults`                                           |
| 查询 Vault 详情        | `GET https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}`                                |
| 更新 Vault             | `POST https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}`                               |
| 删除 Vault             | `DELETE https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}`                             |
| 创建 Credential        | `POST https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}/credentials`                   |
| 查询 Credential 列表   | `GET https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}/credentials`                    |
| 查询 Credential 详情   | `GET https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}/credentials/{credential_id}`    |
| 更新 Credential／Token | `POST https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}/credentials/{credential_id}`   |
| 删除 Credential        | `DELETE https://ark.cn-beijing.volces.com/api/v3/vaults/{vault_id}/credentials/{credential_id}` |

Files API 的文件上传与文件详情查询步骤见[上传材料](https://www.volcengine.com/docs/82379/2851837#upload-material)。

### ID 一览

| 名称          | 位置                        | 来源       | 用途                                                                                                                         |
| ------------- | --------------------------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------- |
| 会话 ID       | 创建会话响应的 `id`         | 服务生成   | 会话相关接口的路径参数                                                                                                       |
| 客户端事件 ID | 提交请求的 `events[].id`    | 调用方生成 | 关联本次业务提交；请求结果不明时按[请求结果不明时的处理](https://www.volcengine.com/docs/82379/2851837#submit-uncertain)处理 |
| 回执事件 ID   | 回执的 `data[].id`          | 服务返回   | 排查时提供；可能与客户端事件 ID 不同                                                                                         |
| 请求 ID       | 响应头 `X-Request-Id`       | 服务返回   | 排查单次请求                                                                                                                 |
| Vault ID      | 创建 Vault 响应的 `id`      | 服务生成   | 管理凭据集合；创建会话时填入 `vault_ids`                                                                                     |
| Credential ID | 创建 Credential 响应的 `id` | 服务生成   | 与所属 Vault ID 一起用于查询、更新或删除凭据                                                                                 |

### 公开事件类型

消息历史和 SSE 使用相同的公开规则：

| 事件类型                                                                | 公开内容                                                            |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `agent.message`                                                         | 进度、回复和结果消息的文本                                          |
| `session.status_idle`                                                   | 只在 `stop_reason.type` 为 `retries_exhausted` 时出现，表示本轮失败 |
| `user.message`                                                          | 只在消息历史中返回，展示已提交的文本                                |
| `agent.tool_use`、`agent.mcp_tool_use`、`agent.custom_tool_use`         | 仅包含工具名 `name`，用于观察执行进度                               |
| `agent.tool_result`、`agent.mcp_tool_result`、`user.custom_tool_result` | 对应调用 ID，可能带 `is_error`                                      |

正常结束和等待输入（`requires_action`）的状态事件不公开。返回内容不包含 reasoning、工具参数、命令或工具结果正文，客户端通过 `agent.message` 中的下载链接和验收结果判断制作是否完成。

## 生产接入

生产接入前，需确认：

- 生产接入地址、服务配额与并发限制、计费方式；

- 支持的文档、图片、视频格式；

- 视频输出规格；

- 文件保留期限与数据保留策略；

- 自动化结果判断约定（见[判断进展与结果](https://www.volcengine.com/docs/82379/2851837#judge-progress)）。

## 后续阅读

- Session 与事件流的通用用法，见 [启动 Session](https://ark.volcengine.com/region:cn-beijing/docs/start-session) 和 [Session 事件流](https://ark.volcengine.com/region:cn-beijing/docs/session-event-stream)。

- 管理 Session 状态和生命周期，见 [管理 Session](https://ark.volcengine.com/region:cn-beijing/docs/manage-session)。

- 了解 Vaults 凭据托管，见 [使用 Vaults 认证](https://ark.volcengine.com/region:cn-beijing/docs/use-vaults-authentication)。

<a id="doc-2856917"></a>

---

## 在 Managed Agents 上接入 lark-cli 飞书工具

> 来源：[https://docs.volcengine.com/docs/82379/2856917?lang=zh](https://docs.volcengine.com/docs/82379/2856917?lang=zh)

本教程介绍如何在方舟 Managed Agents 的云沙箱中安全接入 `lark-cli`，让 Agent 以 Bot 或 User 身份操作飞书 / Lark。帮助你了解怎么配置环境变量但不泄露 Token（飞书API的访问凭证）、怎么把凭据托管给平台自动刷新、怎么让 Agent 安全调用飞书 API，以及上线前该查哪些东西。

## 场景说明

假设你在 Managed Agents 上部署了一个办公助手，希望它能帮你创建飞书文档、查日程、发消息。这意味着 Agent 需要在沙箱里调飞书 API，而飞书 API 需要鉴权 Token。

但Token 又不能以明文出现在 Agent 的环境变量或日志里，以免造成安全事故。

这一条约束串起了整个接入链路：Token 存哪里、沙箱怎么用到一个"假的"Token、运行时代理怎么换成真的、Agent 能用谁的身份。

## 核心概念

| 概念                   | 说明                                                                                                                                                             |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `lark-cli`             | 飞书 / Lark 的统一命令行工具，沙箱内 Agent 用它操作飞书资源                                                                                                      |
| Token                  | 飞书 API 的访问凭证。Bot 用 `tenant_access_token`（TAT，有效期 2 小时）；User 用 `user_access_token`（UAT，有效期 2 小时）加 `refresh_token`（RT，用于刷新 UAT） |
| Vault                  | 凭据保险柜，绑定到终端用户或 Bot 租户。Bot 建议按「租户 + AppID」独立建，User 建议一人一个。Token 写进去之后平台在运行时自动取，不同主体的凭据互不连通           |
| 占位符                 | 沙箱里 `lark-cli` 看到的环境变量值，形如 `ARK_SECRET_PLACEHOLDER#...`，不是真 Token。沙箱进程永远接触不到真凭据，Agent 即使被恶意指令控制也不会泄露真实凭据      |
| `environment_variable` | 把 Token 以环境变量方式注入沙箱的凭据类型。运行时沙箱看到的是占位符                                                                                              |
| `env_oauth`            | 平台托管 OAuth Token 的凭据类型。把 UAT、RT 和飞书 App 信息写入后，Managed Agents 平台会在 Token 临期前 5 分钟自动触发刷新，业务侧不用写定时任务                 |
| OutBound Egress Proxy  | Managed Agents 的沙箱出网代理。在请求发出沙箱时校验 `allowed_hosts` 白名单、把占位符换成真 Token、按需触发 refresh，然后转发到飞书 OpenAPI                       |
| `STRICT_MODE`          | 锁定 Agent 可用身份的环境变量。设成 `user` 之后 `--as bot` 直接报错，bot 的命令从命令树消失。建议和 `DEFAULT_AS` 设成同一个值                                    |

> **`environment_variable`** ** 和 ** **`env_oauth`** ** 选哪个**：

- Bot 用 `environment_variable`；

- User 优先用 `env_oauth`（平台代刷，零运维），如果公司已有统一 OAuth 中台也可用 `environment_variable` 自己管理。

## 架构总览

需解决的关键问题：

- Token 只有 2 小时，长会话必过期，所以需要后台定时刷新

- 凭据不能混，所以 Vault 需要按主体隔离

- Token 绝不能以明文进沙箱，所以需要用占位符

- 替换和校验放在出口代理，因为那是请求离开沙箱前的最后一道闸。这样才能保证沙箱全程碰不到真实的凭证

因此，在沙箱里使用 `lark-cli` 调飞书 API 时，完整链路五步：

1. 业务后台把 Token 写入 Vault；

2. 创建 Session 时绑定 Vault，注入 `LARKSUITE_CLI_APP_ID` 等非密环境变量；

3. 沙箱内 `lark-cli` 用占位符发起 HTTPS 请求；

4. Managed Agents 的 OutBound Egress Proxy 校验白名单、替换占位符、按需 refresh；

5. 转发请求到飞书 OpenAPI；

**核心原则：真实 Token 绝不进入沙箱进程环境。**

![图片](https://asset.ark-doc-resources.cn/flowcharts/tutorials/lark-cli-vault-proxy.svg)

### 四种接入模式选型

选模式之前，可结合如下问题判断：Agent 用 Bot 还是 User 身份调飞书？用户授权是会话前一次搞定，还是对话中按需触发？

- Bot，不需要用户授权：**模式 A（纯 Bot）**

- User，可以提前完成 OAuth：**模式 B（预授 User）**

- User，没法提前让所有人授权，按需触发：**模式 C（运行时按需授权）**

- User，多用户高安全，需要严格校验：**模式 D（严格先验授权检查）**

四种模式的具体差异：

| 接入模式                               | 适用场景                                                 | 飞书身份 | Token 维护方式                                                              | 参考场景       |
| -------------------------------------- | -------------------------------------------------------- | -------- | --------------------------------------------------------------------------- | -------------- |
| **模式 A：纯 Bot 身份（TAT）**         | 群聊助手、团队共享资源读写、通知汇总，无需个人署名       | `bot`    | 业务后台定时拉取 TAT，原位写入 Vault（`environment_variable`）              | 群聊 / P2P Bot |
| **模式 B：预授 User 身份（平台代刷）** | 固定个人使用，或可在业务控制台预先完成 OAuth 授权        | `user`   | 经 OpenAPI 写入 `env_oauth`（含 Refresh Token），**出网自动续期**           | 固定个人办公   |
| **模式 C：运行时按需授权**             | 通用对话产品，用户未必用到飞书，无法提前强制全员授权     | `user`   | 每用户独立 Vault；配自定义授权工具，遇到 `token_missing` 时动态下发授权链接 | 通用对话产品   |
| **模式 D：严格先验授权检查**           | IM 机器人等多用户高安全场景，严防错号授权或需 \>200 权限 | `user`   | 业务入口先拦截未授权用户完成 OAuth，再创建 Session                          | IM 机器人      |

模式 A 用 `environment_variable`；模式 B/C/D 优先用 `env_oauth`，备选 `environment_variable`。

## 前置条件

- 已开通方舟 Managed Agents 和目标模型服务。

- 已在飞书开放平台创建应用，获取 `cli_xxx` 格式的 App ID 和 App Secret。

### 本地环境准备

后续通过 `curl` 调用 Managed Agents API 的操作都在本地执行，需要提前准备好以下内容：

- 安装 Bash、`curl` 7.76.0 或更高版本，以及 `jq`。

- **方舟 API Key**：已创建，详情请参见 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/docs/manage-api-keys)。

将 API Key 和 Base URL 配置为环境变量，后续 `curl` 命令会用到：

```Bash
export ARK_API_KEY="your_api_key_here"
export ARK_BASE_URL="https://ark.cn-beijing.volces.com/api/v3"
```

### 沙箱环境准备

以下操作在 Agent 运行的沙箱中完成，确保 `lark-cli` 在沙箱内可用。

| 环境类型                          | 操作                                                                                                                                                            |
| --------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 方舟云托管环境                    | 创建 Environment 时选择**预置环境「通用办公（飞书）」（** **`env_preset_feishu-office`** **）** 。创建后在沙箱里执行 `lark-cli --version`，确认已预装且版本正常 |
| 自托管环境 / 未选飞书模板的云环境 | 在沙箱构建脚本中加入 `npm install -g @larksuite/cli`。注意区分与 npm 上同名但不是官方的 `lark-cli` v0.1.0。安装后同样执行 `lark-cli --version` 验证             |

## 第 1 步：配置沙箱非密环境变量

让沙箱里的 `lark-cli` 知道连哪个飞书应用、用哪种身份、走哪个平台，但不碰任何 Token。

在方舟云托管环境里配置下面 4 个变量。

以飞书环境、需锁定 User 身份的场景为例：

```json
{
  "LARKSUITE_CLI_APP_ID": "cli_xxxxxxxxxxxxxxxx",
  "LARKSUITE_CLI_BRAND": "feishu",
  "LARKSUITE_CLI_STRICT_MODE": "user",
  "LARKSUITE_CLI_DEFAULT_AS": "user"
}
```

| 变量名                      | 必填     | 取值说明                                                                                |
| --------------------------- | -------- | --------------------------------------------------------------------------------------- |
| `LARKSUITE_CLI_APP_ID`      | 是       | 飞书应用 `cli_xxx`。**必须和换取 TAT / UAT 的应用完全一致**，不一致沙箱只报「凭据无效」 |
| `LARKSUITE_CLI_BRAND`       | 是       | `feishu`（飞书）或 `lark`（Lark）。两套独立开放平台，凭据和域名不互通                   |
| `LARKSUITE_CLI_STRICT_MODE` | 强烈推荐 | `user` / `bot` / `off`。锁定可用身份，让 Agent 只能以指定身份调用飞书                   |
| `LARKSUITE_CLI_DEFAULT_AS`  | 强烈推荐 | 和 `STRICT_MODE` 同值。省略 `--as` 时的默认身份                                         |

> **注意**

- > **严禁明文注入 Token**：将明文 Token 注入进程环境意味着 Agent 可能随意读取。不要把 `LARKSUITE_CLI_TENANT_ACCESS_TOKEN` 或 `LARKSUITE_CLI_USER_ACCESS_TOKEN` 直接写进 `Environment.env`。

- > **覆盖****`env`****前先合并基础配置**：通过 [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api) 的 `environment_with_overrides.config.env` 配置环境变量时是整张 Map 替换，不是增量合并。因此需要先读取基础 Environment 的 `env`，在此基础上更新或新增变量，避免直接清空原有环境变量。

- > **新建 Session 验证凭据变更**：存量会话的快照和占位符集合在创建时已固定。每次修改 Environment、Vault 绑定或 `STRICT_MODE` 时，需要创建一个新的 Session 进行验证。

## 第 2 步：配置 Vault 与维护 Token 生命周期

飞书 Token 默认只有 2 小时有效期，长会话必然会过期。把飞书 Token 安全托管给平台，让沙箱需要鉴权时自动读取、自动刷新。

Bot TAT 由业务后台定时原位更新，User UAT 优先交给 `env_oauth` 自动刷新。

### 2.1 Vault 隔离与安全规则

在写入 Token 之前，需要先理解以下规则：

| 规则                                                                                                                  | 说明                                                                                                                                                        |
| --------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **按主体严格隔离 Vault**                                                                                              | 每个User创建一个Vault，避免多个User共用一个Vault。Bot 按「租户 + AppID」独立建。业务侧建议把业务主体与 `vault_id` / `credential_id`的映射持久化，按 ID 引用 |
| **锁定 ** **`networking.allowed_hosts`**                                                                              | `networking.type=limited`，`allowed_hosts` 只放 `"open.feishu.cn"`（Lark 用 `"open.larksuite.com"`）                                                        |
| **在 ** [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api) ** 时绑定 ** **`vault_ids`** | 占位符集合在创建沙箱时冻结，因此建 Session 之前凭证必须已经写进 Vault                                                                                       |
| **同 Vault 下 ** **`secret_name`** ** 唯一，刷新时原位更新**                                                          | `environment_variable` 和 `env_oauth` 共用一个名字空间。原位更新同一条 `credential_id`后，运行中的沙箱不用重启就能用上新 Token。                            |

### 2.2 Bot 身份 Token（模式 A）

首次通过方舟 Managed Agents OpenAPI 创建一条 `environment_variable` 凭证：

```Bash
curl "$ARK_BASE_URL/vaults/$VAULT_ID/credentials" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "display_name": "LARKSUITE_CLI_TENANT_ACCESS_TOKEN",
    "auth": {
      "type": "environment_variable",
      "secret_name": "LARKSUITE_CLI_TENANT_ACCESS_TOKEN",
      "secret_value": "<真实 tenant_access_token>",
      "networking": {
        "type": "limited",
        "allowed_hosts": ["open.feishu.cn"]
      }
    }
  }'
```

之后需刷新 Token时 调用 `POST /api/v3/vaults/{vault_id}/credentials/{credential_id}`，只传新的 `auth.secret_value`，原位更新即可。

**刷新时机**：飞书 TAT 有效期 2 小时。剩余超过 30 分钟时请求不会返回新 Token（返回旧的），只有剩余不足 30 分钟才会签发新 Token。建议提前 10–25 分钟触发刷新，避开临界点避免触发频控。

自建应用通过 `/open-apis/auth/v3/tenant_access_token/internal` 获取 TAT；商店应用需逐跳调用 `app_ticket`、`app_access_token`、再按 `tenant_key` 换 TAT。不同应用类型对应的刷新策略：

| 应用类型           | 推荐刷新策略                                                                                              |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| **自建应用**       | 建 Session 前检查剩余有效期，不足 10 分钟立即拉取新 Token；后台每 1 分钟巡检一次，剩余 10–25 分钟主动刷新 |
| **商店应用 / ISV** | 剩 25 min ± 3 min 双向抖动刷新；监控 `app_ticket` 新鲜度，超过 2 小时未收到推送即告警并节流重发           |

自建应用需要后台定时拉取 `tenant_access_token` 并原位更新 Vault 中的 `credential_id`，对仍有未结束长会话的 Bot Vault 持续巡检。商店应用的链路更长：`app_ticket` 由飞书每小时推送一次，需落库保存；先换 `app_access_token`，再按 `tenant_key` 换 TAT。刷新时加上双向抖动避免多副本同时触发，SHA\-256 指纹去重避免值未变时重复写入，刷新失败且旧 Token 未硬过期时继续使用旧值。

### 2.3 User 身份 Token（模式 B/C/D）

飞书 UAT 也是 2 小时有效期，依赖 `refresh_token`（RT）轮换刷新。有以下两种方式，建议优先使用第一种。

**方式一（推荐）：托管为 ** **`env_oauth`** **。** 把用户飞书 UAT 和 RT 以 `auth.type = "env_oauth"` 存入个人 Vault 后，方舟Managed Agents平台的OutBound Egress Proxy 会在每次沙箱出网时检查 `expires_at`。距离过期不足 5 分钟时，会自动完成飞书凭证刷新，业务侧无需编写定时刷新任务。

写入 `env_oauth`：由业务后台完成飞书 OAuth 或 Device Flow 后，调用 API 写入：

```Bash
curl "$ARK_BASE_URL/vaults/$VAULT_ID/credentials" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "display_name": "LARKSUITE_CLI_USER_ACCESS_TOKEN",
    "auth": {
      "type": "env_oauth",
      "secret_name": "LARKSUITE_CLI_USER_ACCESS_TOKEN",
      "access_token": "<首次授权拿到的 user_access_token>",
      "expires_at": "2026-11-24T22:00:00Z",
      "networking": {
        "type": "limited",
        "allowed_hosts": ["open.feishu.cn"]
      },
      "refresh": {
        "refresh_token": "<首次授权拿到的 refresh_token，需开通 offline_access>",
        "token_endpoint": "https://open.feishu.cn/open-apis/authen/v2/oauth/token",
        "client_id": "cli_xxxxxxxxxxxxxxxx",
        "token_endpoint_auth": {
          "type": "client_secret_post",
          "client_secret": "<飞书应用 AppSecret>"
        }
      }
    }
  }'
```

字段说明：

| 参数                          | 必填 | 说明                                                                             |
| ----------------------------- | ---- | -------------------------------------------------------------------------------- |
| `access_token`                | 是   | 首次授权后拿到的 UAT                                                             |
| `expires_at`                  | 是   | RFC 3339 格式的过期时间                                                          |
| `refresh.refresh_token`       | 是   | 首次授权拿到的 RT，须开通 `offline_access` 权限                                  |
| `refresh.token_endpoint`      | 是   | 飞书 refresh 端点：`https://open.feishu.cn/open-apis/authen/v2/oauth/token`      |
| `refresh.client_id`           | 是   | 飞书应用的 App ID                                                                |
| `refresh.token_endpoint_auth` | 是   | 客户端鉴权配置，`type` 为 `client_secret_post`，并在该对象内提供 `client_secret` |

**方式二（备选）：自己管理 RT，使用 ** **`environment_variable`** **。** 如果公司已有统一的飞书 OAuth 中台，不希望将 `client_secret` 和 RT 托管给 Managed Agents，可以建一条普通 `environment_variable` 凭证。由业务后台加分布式锁自行刷新 UAT，刷完后原位更新 `secret_value`。注意不要使用无锁并发刷新，旧 RT 被重复消费会直接导致用户授权作废。

## 第 3 步：设计用户授权与失效恢复闭环（模式 B/C/D）

> **模式 A（纯 Bot）无需关注此步骤。** Bot 没有用户授权环节，可以直接跳到第 4 步。

User 身份场景下，建议在创建Session之前就完成授权。

### 两种授权方式

| 维度           | 方式 A：会话前检查（推荐）                                                  | 方式 B：运行时按需                                                                  |
| -------------- | --------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| **触发时机**   | 收到用户消息时先查个人 Vault 的授权状态。未授权则先发授权链接，暂不创建会话 | 正常创建 Session，Agent 执行 `lark-cli` 碰到 `token_missing` 再调用业务 Custom Tool |
| **占位符生效** | 创建 Session 时凭证已在 Vault 中，直接生效                                  | 中途授权完成后当前沙箱仍缺少占位符，需要新开 Session 或等待平台动态补推             |
| **适用场景**   | 强依赖飞书操作的 IM 机器人和办公助手                                        | 通用对话产品，对非飞书用户零打扰，但需要配套短链服务和精细的工具描述                |

### 需要落实的安全设计

**长 URL 会被模型截断，需要先转短链。** 飞书多权限场景下，OAuth authorize URL 可达 4400 字符。模型在转述长链时可能出现复读塌陷打满 `max_tokens`，或丢失 `%3A` 导致链接不可用。业务侧需要先把长链映射为短链（TTL 建议与 OAuth state 对齐，10–30 分钟），再让模型以 Markdown 链接形式输出短链。不要生成二维码，原始长链超过二维码 2312 字符上限。

**OAuth 回调无法证明操作者身份，需要加一道本人核验。** 浏览器回调成功只表示"某个飞书账号点了同意"。拿到 UAT 后需要立即调用飞书 `user_info` 接口，校验返回的 `(open_id, tenant_key)` 与发起用户是否一致。不一致则拒绝写入 Vault，提示用户用自己的账号重新授权。

**飞书单次 OAuth 最多 200 个 scope，超出需要串行分批授权。** 如果业务应用开通的 User 权限超过 200 项，按每批不超过 200 串行发起授权，全部原位更新到同一条 `credential_id`。

**Vault 中存在凭证不代表凭证有效，重试前需要确认 Token 状态。** 仅凭 Vault 中是否存在凭证记录就判断为"已授权"，一旦 RT 过期或被撤销，就会进入"提示已授权 → 401 → 重试 → 401"的死循环。遇到 `401` 或 `OAuthReauthorizationRequired` 时，引导用户重新授权并原位更新凭据。如果业务支持执行期自动重授续跑：只允许对明确只读的 `lark-cli` 命令自动重试，写操作（创建文档、发送消息、修改日历）不要盲目重放。

## 第 4 步：配置 Agent Skill 与 Prompt 约束规则

不要直接把 `lark-cli` 交给 Agent，也不要原样复制上游的官方 Skill 文档。需要通过定制 Skill 或系统提示词，避免 `lark-cli` 原生报错中可能误导 Agent 的 `hint`。

方舟云托管环境选择预置环境「通用办公（飞书）」（`env_preset_feishu-office`）后，沙箱内可直接使用 `lark-cli` 和内置 Skill。Agent 执行具体业务域操作前（如创建文档、查询日历），先通过 `lark-cli skills read` 读取对应域的工作流。以操作飞书文档为例：

```Bash
lark-cli skills read lark-shared/SKILL.md
lark-cli skills read lark-doc references/lark-doc-xml.md
lark-cli skills read lark-doc references/lark-doc-create.md
```

这比额外挂载 Skill 更轻量，适合已内置 lark\-cli 的场景。

也可以将沙箱专用的 `lark-cli` Skill 打包挂载到 Agent 上。打包方案会自动排除事件订阅、重写不可用命令指引、带上命令优先级和排错规则。挂载后直接可用，无需自己编写 Skill 文档。

> **注意**：单个 Agent 最多挂载 50 个 Skill，且不允许同名 Skill 冲突。挂载前先确认 Agent 当前 Skill 数量。

即使有提示词约束，Agent 仍可能生成错误的 API 参数。对文档、日历、消息等写操作，执行前先加 `--dry-run` 预览即将调用的 API 方法和参数。预览不会产生实际副作用。确认 `api[].method` 和 `body` 正确后再正式执行。

### 需要写进 Agent Prompt / Skill 的五条约束

| 约束规则                                                                         | 原因                                                                                                                      | 写入内容                                                                                                                                |
| -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| **1. 不要执行 ** **`auth`** ** 整组命令和 ** **`config init`**                   | 外部注入凭据时 lark\-cli 会硬性拒绝整个 `auth` 命令组；但缺 Token 时的报错 `hint` 会引导 Agent 执行 `lark-cli auth login` | 遇到 `token_missing` 时不要按照 hint 去执行 `lark-cli auth login`、`auth qrcode` 或 `config init`。立即调用业务授权工具或告知用户去授权 |
| **2. 不要尝试修改 ** **`strict-mode`**                                           | `STRICT_MODE=user` 时 `--as bot` 报 `failed_precondition`，报错提示会引导 Agent 执行 `lark-cli config strict-mode`        | 环境仅支持 `<指定身份>`。遇到需要另一身份处理的任务时，如实告知用户这是环境能力边界                                                     |
| **3. 每条命令显式带 ** **`--as`** **，核对 JSON 中的 ** **`identity`** ** 字段** | 无法通过 `lark-cli auth status` 查询身份，省略 `--as` 依赖默认值也不利于日志追溯                                          | 每条命令显式携带 `--as user` 或 `--as bot`，通过输出 JSON 顶层的 `"identity"` 字段确认执行身份                                          |
| **4. 文件路径只使用相对路径**                                                    | lark\-cli 内置路径安全校验，`/` 开头的绝对路径和 `../` 越界路径都会报 `unsafe file path`                                  | 所有本地文件路径改为 `./report.pdf` 这类形式                                                                                            |
| **5. 不要使用长驻事件监听命令**                                                  | 沙箱是回合制的，长驻阻塞式订阅会把整轮执行挂到超时                                                                        | 不要执行 `lark-cli event consume`、监听交互卡片回调或邮件。全部使用一次性查询命令                                                       |

## 第 5 步：上线自检与高频排障

### 上线前自检清单

- [ ] **lark\-cli 可用性**：方舟云托管环境确认选择了预置环境「通用办公（飞书）」（`env_preset_feishu-office`），沙箱中 `lark-cli --version` 正常。自托管环境或通过未包含飞书的模板创建的环境需确认已安装 `@larksuite/cli`，`--version` 和 `--help` 均正常。

- [ ] **非密 ENV与实际情况一致**：`LARKSUITE_CLI_APP_ID`、`LARKSUITE_CLI_BRAND`、`LARKSUITE_CLI_STRICT_MODE`、`LARKSUITE_CLI_DEFAULT_AS` 已注入，且 `APP_ID` 与换取 TAT / UAT 的应用一致。

- [ ] **无明文凭证泄露**：沙箱中执行 `env | grep LARKSUITE_CLI_`，Token 变量的值形如 `ARK_SECRET_PLACEHOLDER#...`，不是 `t-...` 或 `u-...`。

- [ ] **网络白名单**：Vault 凭证 `networking.type=limited`，`allowed_hosts` 仅包含 `open.feishu.cn`（Lark 使用 `open.larksuite.com`）。如果 Environment 配置的网络权限也是 `limited`，需同步放行对应域名。

- [ ] **多用户隔离**：用户 A 和用户 B 的 Session 绑定各自独立的 `vault_id`，互不串用。

- [ ] **Token 自动续期**：Bot 身份确认提前刷新能原位更新同一条 `credential_id`，且运行中 Session 无感知生效。User 身份使用 `env_oauth`，确认 `refresh` 配置完整、已开通 `offline_access`，超过 2 小时后仍可正常调用。

- [ ] **未授权与过期恢复**：模拟无凭证或 RT 失效的场景，确认 Agent 不会去执行 `lark-cli auth login`，而是正确触发业务授权流程并通过短链交付。

- [ ] **新会话验证**：修改 Environment、Vault 绑定或 `STRICT_MODE` 后，使用全新 Session 进行回归验证。

- [ ] **Skill 上限和重名**：挂载 `lark-cli` Skill 后 Agent 总 Skill 数量不超过 50，且无同名 Skill 冲突。

- [ ] **日志脱敏**：后端日志和 Trace 中不出现 `app_secret`、`access_token`、`refresh_token`、`app_ticket` 及完整的占位符串。

### 最小连通性验证

前四步完成后，在沙箱中创建一篇测试文档验证全链路：

```Bash
cat > test-doc.xml <<'EOF'
<title>lark-cli 连通性测试</title>
<p>Agent 已成功接入飞书。</p>
<callout emoji="✅">
  <p>接入验证时间：替换为实际时间</p>
</callout>
EOF

lark-cli docs +create --content @test-doc.xml --as bot
```

返回 `"ok": true` 且 `data.document.url` 非空，即表示端到端调用链验证通过。

### 高频报错快速排障

| 现象                                                              | 常见根因                                                                                                                    | 排查与修复                                                                                                                                       |
| ----------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| 报 `not_configured` 或 `invalid access token`                     | `LARKSUITE_CLI_APP_ID` 与换取 Token 的应用不一致；`LARKSUITE_CLI_BRAND` 配置错误；`allowed_hosts` 未放行 `open.feishu.cn`   | 检查沙箱中 `env \| grep LARKSUITE_CLI_` 和 Vault 凭证的 `allowed_hosts`。修正后使用**新建 Session** 重新测试                                     |
| Vault 有凭证，但沙箱 `env` 看不到 Token 变量                      | [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api) 漏传 `vault_ids`；凭证在沙箱启动之后才创建 | 确保 [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api) 携带 `vault_id` 且凭证先于沙箱存在。首次授权后重建 Session |
| 报 `"auth" is not supported: credentials are provided externally` | Agent 按照报错的 `hint` 执行了 `lark-cli auth login / status / qrcode`                                                      | 这是外部注入模式的预期行为，不是故障。凭证是否真正生效，以实际 API 调用成功为准。加强 Skill / Prompt 中对 `auth` 整组命令的约束                  |
| 报 `failed_precondition` 或 `--help` 找不到命令                   | 命中 `STRICT_MODE` 限制，被禁用身份的命令已被裁剪                                                                           | 确认业务是否确实需要该身份。如需使用则调整 `STRICT_MODE / DEFAULT_AS` 并新开 Session                                                             |
| 报 `unsafe file path`                                             | 传入了 `/` 开头的绝对路径或 `../` 越界路径                                                                                  | 全部改为 `./xxx` 相对路径                                                                                                                        |
| 授权链接被截断或打不开                                            | 4400 字符的飞书原始 OAuth URL 直接交给模型转述                                                                              | 业务侧接入短链服务，缩短后再返回                                                                                                                 |
| 更新凭证报 `409`                                                  | 同一 Vault 下已存在同 `secret_name` 的活跃凭证                                                                              | 刷新 Token 调用 `POST /credentials/{credential_id}` 原位更新。如需重建则先 `DELETE` 旧凭证                                                       |
| `env_oauth` 刚刷新完仍偶发 `token_expired`                        | 服务端凭据缓存存在最长 60 秒的生效窗口，新 token 可能尚未覆盖全部副本                                                       | 单次 `token_expired` 退避重试一次。持续失败说明 RT 本身已失效，引导用户重新授权                                                                  |
| 调用飞书接口报 `missing_scopes`                                   | Bot：飞书应用后台未开通对应权限或未发布版本；User：授权时未勾选该 scope                                                     | Bot 缺权限由应用管理员在飞书开放平台开通并发布版本。User 缺权限补充 scope 后重新授权并原位更新凭证                                               |

### 资源清理

验证完成后按顺序删除测试资源：

```Bash
# 1. 删除 Session
curl -X DELETE "$ARK_BASE_URL/sessions/$SESSION_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

# 2. 删除 Credential
curl -X DELETE "$ARK_BASE_URL/vaults/$VAULT_ID/credentials/$CREDENTIAL_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"

# 3. 删除 Vault
curl -X DELETE "$ARK_BASE_URL/vaults/$VAULT_ID" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

> **注意**

> 删除是不可恢复的撤权操作。执行前请确认操作对象无误。

<a id="doc-2880672"></a>

---

## 规格与限制

> 来源：[https://docs.volcengine.com/docs/82379/2880672?lang=zh](https://docs.volcengine.com/docs/82379/2880672?lang=zh)

本页按用户任务链组织。先按场景速查找到你正在做的事，再查这个阶段的限制值、适用条件和达到限制时的表现。

## 按场景速查

| 我要做什么           | 重点检查                                                      | 跳转位置                                                                                      |
| -------------------- | ------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| 开通服务、规划容量   | 账号可创建的 Agent 数量                                       | [开通与容量规划](https://www.volcengine.com/docs/82379/2880672#capacity)                      |
| 上传和维护 Skill     | 上传大小、版本文件数、ZIP 限制、目录结构                      | [上传与维护 Skill](https://www.volcengine.com/docs/82379/2880672#skill)                       |
| 配置 Agent 和工具    | 绑定 Skill 数、展示名、压缩指令、MCP、工具绑定模型            | [配置 Agent 与工具](https://www.volcengine.com/docs/82379/2880672#agent-config)               |
| 准备环境、记忆和凭证 | 沙箱规格、出网域名、TOS、Memory、Dream、Vault                 | [准备环境、记忆和凭证](https://www.volcengine.com/docs/82379/2880672#environment-credentials) |
| 创建和绑定 Session   | 初始事件、挂载文件、Memory Store、Deployment 资源、初始化脚本 | [创建并绑定 Session](https://www.volcengine.com/docs/82379/2880672#session-create)            |
| 提交任务和运行       | 后台任务、分页、Run 快照、Multi Agent 成员与层级              | [提交任务与运行](https://www.volcengine.com/docs/82379/2880672#run-tasks)                     |
| 查询结果和处理保留   | 事件保留、Session 空闲归档、沙箱回收                          | [查询结果与保留](https://www.volcengine.com/docs/82379/2880672#retention)                     |

## 开通与容量规划

| 规格项          | 规格与限制                        | 适用场景与说明       |
| --------------- | --------------------------------- | -------------------- |
| 账号 Agent 数量 | 单个账号最多创建 10000 个 Agent。 | 适用于账号容量规划。 |

## 上传与维护 Skill

| 规格项               | 规格与限制                                                                       | 适用场景与说明                     |
| -------------------- | -------------------------------------------------------------------------------- | ---------------------------------- |
| 单次创建 Skill 数    | 每次请求只能创建一个 Skill。                                                     | 批量创建需要多次请求。             |
| Skill 上传大小       | 每次请求上传的原始文件总大小不超过 30 MiB。                                      | 适用于按文件上传方式。             |
| Skill 版本文件数     | 单个版本最多包含 500 个文件。                                                    | 适用于单个 Skill 版本。            |
| ZIP 解压后单文件大小 | ZIP 解压后单个文件不超过 30 MiB。                                                | 适用于 ZIP 上传方式。              |
| ZIP 解压后总大小     | ZIP 解压后全部文件总大小不超过 120 MiB。                                         | 适用于 ZIP 上传方式。              |
| Skill 目录结构       | 所有文件必须位于同一个顶层目录，且该目录下必须直接包含且仅包含 1 个 `SKILL.md`。 | 目录结构不符合要求时无法创建版本。 |

## 配置 Agent 与工具

| 规格项              | 规格与限制                                                                                                             | 适用场景与说明                              |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| Agent 绑定 Skill 数 | 单个 Agent 最多配置 50 个 Skills。                                                                                     | 定义 Agent 时生效。                         |
| Agent 展示名长度    | 展示名最长 256 字符。                                                                                                  | 定义 Agent 时生效。                         |
| 上下文压缩指令长度  | 上下文压缩指令最长 100,000 字符，压缩策略数组最多 1 项，`type` 固定为 `compaction`。                                   | 配置上下文压缩时生效。                      |
| 上下文压缩阈值      | 未显式配置时默认阈值为 192,000 token；显式配置的 `compact_threshold` 不能小于 50,000，也不能超过模型上下文窗口的 80%。 | 超过上限时请求返回 400 `InvalidParameter`。 |
| 工具绑定模型数      | 单个工具最多绑定 10 个模型。                                                                                           | 配置工具时生效。                            |
| MCP Server 名称长度 | MCP Server 名称最长 255 字符，建议使用归一化后唯一的 `[a-z0-9_-]{1,64}` 小写名称。                                     | 配置 MCP 时生效。                           |
| MCP URL 唯一性      | 同一 Agent 内 `mcp_servers.url` 不能重复。                                                                             | 名称冲突时服务端自动追加数字后缀。          |

## 准备环境、记忆和凭证

| 规格项                | 规格与限制                                                                              | 适用场景与说明                                                            |
| --------------------- | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| 沙箱规格              | 沙箱规格可选 `1x`、`2x`、`4x`、`8x`，对应 2、4、8、16 vCPU，每个 vCPU 搭配 2 GiB 内存。 | 未选择时默认 `1x`。                                                       |
| 环境模板              | 环境模板可选 `base` 和 `browser`。                                                      | `base` 面向常规命令行、代码执行和文件处理；`browser` 预置浏览器运行依赖。 |
| 出网域名数            | `allowed_hosts` 允许沙箱直接访问的外部域名列表，最多 64 个域名。                        | 仅支持裸域名或最左侧通配符域名，不支持 IP、端口、路径。                   |
| TOS Bucket 名长度     | TOS Bucket 名最长 63 字符。                                                             | 配置产物存储时生效。                                                      |
| TOS Prefix 长度       | TOS Prefix 最长 512 字符。                                                              | `bucket` 和 `prefix` 必须同时提供。                                       |
| 单条 Memory 大小      | 单条 Memory 最长 100 KiB（102,400 字节），约 25K tokens。                               | 写入 Memory 时生效。                                                      |
| Memory Store 条数     | 单个 Store 最多保存 2,000 条 Memory。                                                   | 达到上限后新 Memory 写入会失败，已有 Memory 仍可读取和更新。              |
| Dream 输入 Session 数 | 每个 Dream 需要选择 1～100 个历史 Session。                                             | 创建 Dream 时生效。                                                       |
| Vault 凭据数          | 每个 Vault 最多包含 100 个凭据。                                                        | 超出限制时返回 409。                                                      |
| Vault 匹配键唯一性    | `mcp_server_url` 和 `secret_name` 在同一 Vault 的有效凭据中不能重复，且不可修改。       | 修改需要删除旧凭据后重新创建。                                            |

## 创建并绑定 Session

| 规格项                       | 规格与限制                                                                                  | 适用场景与说明                                                                             |
| ---------------------------- | ------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| 初始事件条数                 | 创建 Session 时最多传入 50 条 `initial_events`，至少 1 条，当前仅支持 `user.message`。      | 用 `initial_events` 启动首轮任务时生效。                                                   |
| Agent 活跃会话数             | 单个智能体默认最多可同时拥有 10000 个活跃会话，活跃状态指非 `archived`、`terminated` 状态。 | 达到配额时创建会话接口返回 HTTP 429 `SessionQuotaExceeded`；实际配额可能因账号配置而不同。 |
| Session 挂载文件数           | 单个 Session 最多支持挂载 100 个文件。                                                      | 通过 `resources` 挂载文件时生效。                                                          |
| Session 挂载 Memory Store 数 | 单个 Session 最多挂载 10 个 Memory Store。                                                  | 创建 Session 时生效。                                                                      |
| Deployment resources 项数    | 单个 Deployment 的 `resources` 最多 500 项，其中 Memory Store 最多 10 个。                  | 自托管环境不支持挂载资源。                                                                 |
| Deployment vault_ids 数量    | 单个 Deployment 最多关联 50 个 Vault。                                                      | Vault 必须属于当前账号和项目。                                                             |
| Deployment 标签数量          | 单个 Deployment 最多 50 个标签，标签键最长 128 字符，标签值最长 256 字符。                  | 创建或更新 Deployment 时生效。                                                             |
| 初始化脚本大小               | `config.setup_script` 最大 256 KiB（262,144 字节）。                                        | 脚本在 `/workspace` 目录运行。                                                             |

## 提交任务与运行

| 规格项               | 规格与限制                                                                             | 适用场景与说明                                                            |
| -------------------- | -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| 后台工具任务数       | 单个 Session 最多 32 个后台工具任务，包括尚未转为后台任务的 Bash 命令。                | 超出时返回 `ToolTaskLimitExceeded`。                                      |
| 后台任务列表分页大小 | 分页查询默认返回 20 条，最多 50 条。                                                   | 查询后台工具任务列表时生效。                                              |
| Run 配置快照大小     | Run 配置快照最大 1 MiB。                                                               | 超出时创建或更新接口返回 HTTP 413。                                       |
| 固定成员列表项数     | 固定成员列表最多包含 20 项。                                                           | 配置 `predefined_agents` 或 `agents` 时生效。                             |
| Session Thread 数    | 同一 Session 默认最多包含 20 个 Thread，包括 Main Thread；账号和项目可以配置其他上限。 | 规划 Multi Agent 并发度时生效。                                           |
| 子 Agent 层级        | 子 Agent 最多嵌套 3 层。                                                               | 仅 `multiagent_20261001`；预定义 Agent、Self、Inline Agent 均计入层级。   |
| `coordinator` 层级   | `coordinator` 模式最多 1 层。                                                          | 每次委派创建一次性子 Thread。                                             |
| Agent 树模型资源数   | 单个 Agent 树的模型资源为 1～50 个，主 Agent 和 Subagent 至少引用一个模型。            | 模型提供方必须为方舟；同一 Agent 树不能混用自定义推理接入点和预置接入点。 |

## 查询结果与保留

| 规格项             | 规格与限制                                                                                                  | 适用场景与说明                                                |
| ------------------ | ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Session 事件保留期 | 每条已持久化的完整事件默认保留 6 个月。                                                                     | `event_start` 和 `event_delta` 预览帧不写入历史。             |
| Webhook 接入点数量 | 同一地域、账号和项目内最多创建 20 个接入点，启用和停用状态均计入配额；同一项目内回调 URL 必须唯一。         | 订阅业务事件时生效。                                          |
| Session 空闲归档   | Session 连续处于 `idle` 达到 21 天后自动归档（进入 `terminated`，`archived_at` 记录首次进入该状态的时间）。 | 到期前发送一条 `content` 非空的 `user.message` 可刷新保留期。 |

模型对 `thinking`、`reasoning_effort`、`service_tier` 的支持情况，参见[模型支持的参数列表](https://ark.volcengine.com/region:cn-beijing/docs/model-parameter-support)。

<a id="doc-2662855"></a>

---

## 模型支持的参数列表

> 来源：[https://docs.volcengine.com/docs/82379/2662855?lang=zh](https://docs.volcengine.com/docs/82379/2662855?lang=zh)

本文介绍方舟 Managed Agents 在定义 Agent 或创建 Session 时可配置的 `thinking`、`reasoning_effort` 和 `service_tier` 参数，并列出当前各模型对思考与服务档位参数的支持情况。

Managed Agents 会根据目标模型版本分别校验 `thinking`、`reasoning_effort` 和 `service_tier`。在创建 Agent、更新 Agent 或临时覆写 Session 模型参数前，应先确认目标模型版本是否支持对应取值。

> **说明**

> 模型支持范围可能随模型版本发布而变化，各字段实际支持的取值和默认值以目标模型版本为准。调用时，如果传入当前模型不支持的取值，Managed Agents 会返回 400 `InvalidParameter`。

## 模型参数字段

| 字段                     | 可选取值                                                   | 说明                                                                                                  |
| ------------------------ | ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `model.id`               | 模型 ID 或推理接入点 ID                                    | Agent 使用的模型或推理接入点。使用推理接入点 ID 时，Managed Agents 根据接入点关联的模型校验运行参数。 |
| `model.thinking`         | `enabled`、`disabled`、`auto`                              | 思考开关，对应底层模型调用的 `thinking.type` 字段。`auto` 表示由模型判断是否思考，不表示继承。        |
| `model.reasoning_effort` | `none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max` | 推理投入档位，对应底层模型调用的 `reasoning_effort` 字段。不同模型支持的档位不同。                    |
| `model.service_tier`     | `auto`、`default`、`fast`                                  | 推理服务档位，对应底层模型调用的 `service_tier` 字段。只有部分模型版本支持 `fast` 快速档位。          |

> **说明**

> 创建或更新 Agent 时，`model.id` 支持模型 ID 和推理接入点 ID。创建 Session 时，`agent_with_overrides.model.id` 仅支持模型 ID；Dream 的 `model` 字段也仅支持模型 ID。如果基础 Agent 使用推理接入点，Session 响应中的模型快照仍会返回该推理接入点 ID。

## 默认值与校验规则

- 不设置 `thinking`、`reasoning_effort` 或 `service_tier`，或在 Agent 定义中传空字符串时，Managed Agents 会优先使用模型元数据中的默认值。

- 如果模型元数据未配置默认值，Managed Agents 不会向底层模型调用传递对应字段，由底层模型服务按默认策略处理。

> **说明**

> Seedance Managed Agent 不使用 `reasoning_effort` 的模型默认值。创建 Seedance Managed Agent 时，省略 `reasoning_effort` 会由服务端补齐为 `high`；显式填写时只能设置为 `high`，其他值会返回 400 `InvalidParameter`。从控制台的 Seedance Managed Agent 创建页面展示的模型中选择，并确认该模型支持 `high`。

## 支持模型与参数列表

表中取值后标注“默认”的值，表示该模型版本的默认值。

| 模型 ID                              | **thinking**              | **reasoning_effort**                  | **service_tier**            |
| ------------------------------------ | ------------------------- | ------------------------------------- | --------------------------- |
| `doubao-seed-evolving`               | enabled（默认）、disabled | low、medium、high（默认）、minimal    | auto、default（默认）       |
| `doubao-seed-2-1-pro-260915`         | enabled（默认）、disabled | low、medium、high（默认）、minimal    | auto、default（默认）       |
| `doubao-seed-2-1-lite-260915`        | enabled（默认）、disabled | low、medium、high（默认）、minimal    | auto、default（默认）、fast |
| `doubao-seed-2-1-pro-260628`         | enabled（默认）、disabled | low、medium、high（默认）、minimal    | auto、default（默认）       |
| `doubao-seed-2-1-turbo-260628`       | enabled（默认）、disabled | low、medium、high（默认）、minimal    | auto、default（默认）、fast |
| `doubao-seed-2-0-lite-260428`        | enabled（默认）、disabled | low、medium（默认）、high、minimal    | auto、default（默认）、fast |
| `deepseek-v4-pro-ga-260813`          | enabled（默认）、disabled | none、low、high（默认）、max、minimal | auto、default（默认）       |
| `deepseek-v4-flash-ga-260731`        | enabled（默认）、disabled | none、low、high（默认）、max、minimal | auto、default（默认）       |
| `deepseek-v4-1-flash-260910`         | enabled（默认）、disabled | low、high（默认）、max、none          | auto、default（默认）       |
| `deepseek-v4-1-flash-261017`         | enabled（默认）、disabled | low、high（默认）、max、none          | auto、default（默认）       |
| `deepseek-v4-1-flash-261214`         | enabled（默认）、disabled | low、high（默认）、max、none          | auto、default（默认）       |
| `deepseek-v4-1-flash-economy-261017` | enabled（默认）、disabled | low、high（默认）、max、none          |                             |
| `deepseek-v4-1-flash-economy-261214` | enabled（默认）、disabled | low、high（默认）、max、none          |                             |
| `glm-5-2-260617`                     | enabled（默认）、disabled | none、minimal、high、max（默认）      | auto、default（默认）       |
| `glm-5-3-flash-260828`               | enabled（默认）           | low、high、max（默认）                | auto、default（默认）       |
| `glm-5-4-261123`                     | enabled（默认）           | low、high、max（默认）                |                             |
| `kimi-k3-1-pro-261024`               | enabled（默认）           | low、high、max（默认）                |                             |

`glm-5-3-flash-260828`、`glm-5-4-261123` thinking 字段传入 `auto`、`disabled` 时，实际使用 `enabled`。

## 支持快速服务档位的模型

以下模型版本支持 `service_tier: "fast"`：

- `doubao-seed-2-0-lite-260428`

- `doubao-seed-2-1-lite-260915`

- `doubao-seed-2-1-turbo-260628`

其他模型版本支持 `auto` 和 `default`，默认值以表中标注为准。

> **说明**

> `service_tier: "fast"` 只表示请求快速服务档位，不改变模型本身的能力边界。配置快速档位前，应确认业务能够接受对应模型版本的能力边界和推理参数限制。

## 配置示例

创建 Agent 时，可以在 `model` 对象中显式配置支持的运行参数：

```json
{
  "model": {
    "id": "doubao-seed-2-1-turbo-260628",
    "thinking": "enabled",
    "reasoning_effort": "high",
    "service_tier": "fast"
  }
}
```

如果只希望使用模型默认策略，可以只设置 `model.id`。`model.id` 的取值可以是模型 ID 或推理接入点 ID；以下示例使用模型 ID：

```json
{
  "model": {
    "id": "doubao-seed-2-1-turbo-260628"
  }
}
```

<a id="doc-2886109"></a>

---

## 计费与用量

> 来源：[https://docs.volcengine.com/docs/82379/2886109?lang=zh](https://docs.volcengine.com/docs/82379/2886109?lang=zh)

默认情况下，Managed Agents 按量后付费，费用由模型调用、Agent 运行时和工具调用三项累加。你需要先确认哪些状态和调用会计费，再按示例估算金额，最后到费用中心核对用量和账单。模型调用单价以 [模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing) 为准。

使用豆包工作的企业也可以使用豆包 AI 额度直连计费，具体规则详情请参见 [豆包 AI 额度直连计费](https://www.volcengine.com/docs/82379/2886109#billing-doubao-quota)。

## 计费方式

- **计费依据**：按 Agent 运行过程中实际产生的模型 token 用量、Agent 运行时时长和工具调用次数三项累加。

- **付费方式**：方舟账单按量后付费。免费额度优先抵扣，用完后超出部分按后付费结算。

## 豆包 AI 额度直连计费

2026 年 12 月 18 日起，Managed Agents 支持使用豆包 AI 点数计费。通过豆包工作或飞书使用时，默认扣减可用的豆包 AI 点数，不需要额外开通；通过 API 使用点数计费时，需要先联系产品解决方案团队申请开通邀测。按点数计费的会话不产生方舟侧账单。

采用点数计费后，整条会话的模型调用、图片生成、视频生成、工具调用和 Agent 运行时费用均计入豆包 AI 额度；方舟统计用量，不向客户出账单，额度扣减明细由豆包工作侧出具。

### 支持的订阅与可用额度

所有豆包团队订阅、企业订阅客户，都可以消耗以下额度来使用火山 Managed Agents：

- 豆包团队订阅 \- 标准套餐席位赠送的可共享点数

- 豆包企业订阅 \- 领航套餐席位自带与赠送的点数

- 豆包订阅用量套餐（月）/（年）的点数

- 豆包企业用量套餐 \- 200 万点 / 600 万点 / 2000 万点 / 2 亿点的点数

> **说明**

> 以下额度不能用于 Managed Agents：豆包团队订阅 \- 标准套餐席位自带的点数、AI 基础版、豆包企业版的点数。

额度来源和扣减规则可以查看以下文档：

- [豆包工作 AI 同事用量与额度说明](https://www.doubao.com/work/docs/zh-cn/articles/205315927051-ai-coworker-credits)

- [豆包团队订阅、企业订阅额度使用说明](https://www.doubao.com/work/docs/zh-cn/articles/071094041699-quota-rules)

### AI 点数如何换算

Managed Agents 的费用由模型调用、运行时和工具调用三部分组成，原始定价详情请参见 [模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#managed-agents)。豆包 AI 点数按 1 元 ≈ 20.2 点换算，下面以 Doubao\-Seed\-2.1\-pro 为例：

| 计费项目                            | 单价（刊例价）      | 扣减点数                 |
| ----------------------------------- | ------------------- | ------------------------ |
| 模型输入（≤1024K 档）               | 6 元 / 百万 Token   | 121.21 点数 / 百万 Token |
| 模型缓存命中                        | 1.2 元 / 百万 Token | 24.24 点数 / 百万 Token  |
| 模型输出                            | 30 元 / 百万 Token  | 606.06 点数 / 百万 Token |
| 运行时（2C4G 基准，按规格倍率放大） | 0.50 元 / 小时      | 10.10 点数 / 小时        |
| 工具调用（网页搜索、图文搜索等）    | 0.02 元 / 次        | 0.404 点数 / 次          |

> **说明**

> 表里的模型行以 Doubao\-Seed\-2.1\-pro 为例，实际支持方舟的全部模型。单价和扣减点数以官网定价和实际账单为准。

模型调用、Agent 运行时和工具调用的计数规则与完整单价详情请参见 [计费规则与价格](https://www.volcengine.com/docs/82379/2886109#billing-rules-and-prices)。

### 通过 API 使用豆包 AI 点数

通过 API 使用豆包 AI 点数计费，目前处于邀测阶段。如需使用，请联系产品解决方案团队申请开通。开通方式和完整请求示例详情请参见 [通过 API 调用](https://ark.volcengine.com/region:cn-beijing/docs/use-managed-agents-in-doubao-work#api-access)。

开通邀测后，调用 Session API 时传入飞书 UAT 请求头，会话就会按豆包 AI 额度计费：

| 请求头                         | 值                                        |
| ------------------------------ | ----------------------------------------- |
| `Ark-Agent-Billing-User-Token` | 需自行配置为飞书 User Access Token（UAT） |

计费方式在创建或分叉会话时确定，已有会话不能中途切换。接口支持范围及请求头携带规则详情请参见 [创建会话](https://ark.volcengine.com/region:cn-beijing/docs/create-session-api)、[分叉会话](https://ark.volcengine.com/region:cn-beijing/docs/fork-session-api)、[发送会话事件](https://ark.volcengine.com/region:cn-beijing/docs/send-event-api) 的 Header 参数说明。

## 计费规则与价格

### 费用构成

![图片](https://asset.ark-doc-resources.cn/flowcharts/managed-agent/managed-agents-billing-composition.svg)

三项费用相加：

```text
Managed Agents 费用 = 模型调用费用 + Agent 运行时费用 + 工具调用费用
```

- **模型调用费用**：Agent 调用模型产生的 token 或生成费用。

- **Agent 运行时费用**：Session 内的云端隔离沙箱执行代码、读写文件、运行命令行所产生的时长费用；独立沙箱实例按实例运行时长单独计费。

- **工具调用费用**：Agent 调用支持计费的工具产生的费用。

### 计数规则

**模型调用**按 token 后付费，单价以实际调用的模型和服务档位为准。

**Session 内的 Agent 运行时**只在 Session 状态为 `running` 时计费：

| Session 状态   | 是否产生运行时费用 |
| -------------- | ------------------ |
| `running`      | 计费               |
| `idle`         | 不计费             |
| `rescheduling` | 不计费             |
| `terminated`   | 不计费             |

运行时长精确到秒，按所选沙箱规格（`config.spec`）的倍率线性计费，`1x` 为 2 vCPU/4 GiB 基准。状态含义参见 [管理 Session](https://ark.volcengine.com/region:cn-beijing/docs/manage-session)。

不经过 Session 的独立沙箱实例不适用这张状态表，按实例处于运行中状态的累计时长计费；实例进入 `paused` 状态后停止计费，恢复运行后重新开始计费。

**工具调用**按 Agent 实际调用次数计费，按小时出账。

### 单价

**模型调用**：通用模型参见模型价格页的 [标准在线推理](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) 和 [低延迟推理](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#low-latency-inference)；SeeDream 图片生成和 Seedance 视频生成参见 [图像生成模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#image-generation-models) 和 [视频生成模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#video-generation-models)。

**Agent 运行时**：

| 沙箱规格 | <br>单价（元/小时）<br> |
| -------- | ----------------------- |
| `1x`     | <br>0.50<br>            |
| `2x`     | <br>1.00<br>            |
| `4x`     | <br>2.00<br>            |
| `8x`     | <br>4.00<br>            |

**工具调用**：

| 工具             | 单价       |
| ---------------- | ---------- |
| `web_search`     | 0.02 元/次 |
| `web_fetch`      | 限时免费   |
| `general_search` | 0.02 元/次 |
| `visual_search`  | 0.02 元/次 |
| `compose_video`  | 限时免费   |

**免费额度**：首次开通赠送 30 小时 Agent 运行时和 500 次 `web_search`。每个账号只赠送一次，有效期 2 年；调用时优先抵扣剩余额度，用完后按后付费计费。赠送的 30 小时仅抵扣 Agent 运行时费用，500 次 `web_search` 仅抵扣 `web_search` 工具调用费用，两类额度均不抵扣模型调用或其他工具费用。剩余额度可在 [费用中心](https://console.volcengine.com/finance/resource-package) 查看。

### 不同能力的计费项

#### Seedance Managed Agent

- **应用场景**：通过 `image_generate` 调用 SeeDream 模型生成图片、通过 `video_generate` 调用 Seedance 模型生成视频，或对生成结果做搜索和视频合成。参见 [使用 Seedance Managed Agent 生成图片和视频](https://ark.volcengine.com/region:cn-beijing/docs/visual-creation-agent)。

- **对应计费项**：不新增独立计费项；图片和视频生成归入模型调用费用，搜索和视频合成归入工具调用费用。

#### Dream

- **应用场景**：多个 Session 积累的记忆出现重复、过期或冲突时，用 Dream 在后台整理成一个新的 Memory Store。参见 [使用 Dream 整理长期记忆](https://ark.volcengine.com/region:cn-beijing/docs/dream-overview)。

- **对应计费项**：记忆整理模型调用费用按输入、输出和缓存 token 计费；Agent 运行时费用按 `running_time` 计费。

- **注意事项**：`running_time` 排除空闲间隔；Dream 的费用同样由模型调用和 Agent 运行时两项构成。

#### Multi Agent

- **应用场景**：把复杂任务拆给多个子 Agent 并行处理，主 Agent 汇总结果。参见 [编排 Multi Agent](https://ark.volcengine.com/region:cn-beijing/docs/multi-agent)。

- **对应计费项**：同一 Session 的多个线程共享运行资源。模型调用按各线程实际产生的 token 分别计费；Agent 运行时按 Session 处于 `running` 状态的累计时长计费，至少一个线程运行即计费，多线程并行时重叠时长只计一次。

- **注意事项**：线程不是独立计费单元，费用仍归入所在 Session 的三项费用。

#### 独立沙箱实例

- **应用场景**：不经过 Session，直接创建和连接独立沙箱实例，兼容 E2B SDK。参见 [通过 E2B SDK 调用](https://ark.volcengine.com/region:cn-beijing/docs/e2b-compatibility)。

- **对应计费项**：实例运行时长。

- **注意事项**：实例进入 `paused` 状态后停止计费，恢复运行后重新开始计费；恢复为冷启动，原有进程不会自动续接。

#### 会话分析

- **应用场景**：对已完成的会话执行分析任务，提取执行过程和结果中的关键信息。参见 [会话分析](https://ark.volcengine.com/region:cn-beijing/docs/session-analysis)。

- **对应计费项**：Beta 阶段暂不收费。

- **注意事项**：后续计费口径以产品公告为准。

## 方舟账单计费示例

示例模型为 Doubao\-Seed\-2.1\-pro，输入 6.00 元/M tokens、输出 30.00 元/M tokens；沙箱规格为 `1x`（0.50 元/小时）；`web_search` 为 0.02 元/次。实际单价以模型价格页为准。

以下示例基于相同的模型用量，分别展示免费额度未超和已超两种情景的计费结果：

| 情景     | 用量                                                                             | 计算                                                                                 | <br>合计（元）<br> |
| -------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ------------------ |
| 额度未超 | 模型输入 1M tokens、输出 200K tokens；`1x` 沙箱运行 20 小时；`web_search` 400 次 | 模型 1×6.00 + 0.2×30.00 = 12.00 元；运行时 20 ≤ 30，0.00 元；搜索 400 ≤ 500，0.00 元 | <br>12.00<br>      |
| 额度已超 | 模型输入 1M tokens、输出 200K tokens；`1x` 沙箱运行 40 小时；`web_search` 600 次 | 模型 12.00 元；运行时 (40\-30)×0.50 = 5.00 元；搜索 (600\-500)×0.02 = 2.00 元        | <br>19.00<br>      |

两行都包含模型调用、Agent 运行时和工具调用三项费用；三项相加即为示例的总费用，未使用的工具不产生费用。

## 查询用量和费用

- **方舟账单**：费用中心的免费额度和账单明细查询适用于方舟账单；豆包 AI 点数计费的扣减明细由豆包工作侧出具。

- **Session 用量**：查询会话详情接口的 `usage` 字段，返回 `active_seconds`（实际运行累计秒数）、`input_tokens`、`output_tokens`、缓存 token 和 `server_tool_use`（服务端工具用量）。`input_tokens` 已包含缓存读取部分，缓存字段是明细，不是额外累加项。字段说明参见 [查询会话详情](https://ark.volcengine.com/region:cn-beijing/docs/get-session-api)。

- **免费额度**：在 [费用中心资源包页面](https://console.volcengine.com/finance/resource-package) 查看剩余额度。

- **账单明细**：在 [费用中心账单页面](https://console.volcengine.com/finance/bill/detail/) 查看实际费用。

- **数据延迟**：账单数据与实际调用存在小时级延迟，刚发生的调用可能还未显示。

- **口径差异**：Session `usage` 是会话观测口径，不等同于账单金额；账单金额以实际结算结果为准。
