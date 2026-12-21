# 飞书卡片标签速查

[完整本地文档目录](feishu_cards/README.md)收录官方「飞书卡片」栏目每一页的正文。查字段、示例或旧版本时，可直接读取对应的本地文件。

> **先看标签写在哪儿。** 做按钮，用 `{"tag":"button"}`；在一句话里显示彩色状态，用 `<text_tag>`；在卡片标题旁显示同样的状态，用 `header.text_tag_list`。三者写法不能互换。

来源：[飞书卡片概述](https://open.larkoffice.com/document/feishu-cards/feishu-card-overview) → [JSON 2.0 组件目录](https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/component-json-v2-overview)。下表按官方目录排列；点击组件名可查看必填字段和完整示例。JSON 2.0 需要显式声明 `"schema": "2.0"`，基础客户端版本为 7.20，个别功能要求更高。

## JSON 2.0 卡片示例

标题、标题后缀和正文分别写在三个位置。下面的卡片不需要用户 ID、图片或回调服务。

```json
{
  "schema": "2.0",
  "header": {
    "title": {"tag": "plain_text", "content": "发布进度"},
    "text_tag_list": [
      {"tag": "text_tag", "text": {"tag": "plain_text", "content": "测试环境"}, "color": "blue"}
    ]
  },
  "body": {
    "elements": [
      {"tag": "markdown", "content": "回归测试：<text_tag color='green'>已通过</text_tag>"},
      {"tag": "hr"},
      {"tag": "div", "text": {"tag": "plain_text", "content": "下一步：发布到生产环境。"}}
    ]
  }
}
```

## 按组件查标签

除表中注明的两项外，写法都形如 `{"tag":"组件名", ...}`。放在 `body.elements` 或允许它的父容器中，具体嵌套限制见各组件页。“搭建工具”表示能否在飞书可视化编辑器里添加该项。

<!-- official-index:start -->

### 容器类组件

| 组件（官方说明） | JSON 写法 | 搭建工具 | 用途 |
| --- | --- | --- | --- |
| [分栏](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/containers/column-set) | `column_set` | 支持 | 分栏支持横向排布多列，在列内自由组合图文内容，搭建出如数据表、商品或文章列表、差旅信息等图文并茂、交互友好的卡片。 |
| [循环容器](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-components/containers/recycling-container) | 仅限搭建工具，无 JSON 标签 | 支持 | 循环容器支持内嵌所有展示、交互类组件和分栏组件。通过使用循环容器，你可以高效地组织一系列排版类似、数据不同的内容。仅支持通过搭建工具搭建使用。 |
| [表单容器](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/containers/form-container) | `form` | 支持 | 表单容器支持用户在前端本地录入一批表单项后，通过点击一次 提交 按钮，将这一批本地缓存的表单内容一次回调至开发者的服务端，实现异步提交多个表单项数据的效果。 |
| [交互容器](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/containers/interactive-container) | `interactive_container` | 支持 | 交互容器允许你基于业务需求在交互容器中内嵌组件，并灵活组合多个交互容器，并统一定义多个交互容器的样式、交互能力等，实现多种组合效果和丰富的卡片交互。 |
| [折叠面板](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/containers/collapsible-panel) | `collapsible_panel` | 不支持 | 折叠面板允许你在卡片中折叠次要信息，如备注、较长文本等，以突出主要信息。 |

### 展示类组件

| 组件（官方说明） | JSON 写法 | 搭建工具 | 用途 |
| --- | --- | --- | --- |
| [标题](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/content-components/title) | 顶层 `header` 字段 | 支持 | 标题组件用于构建飞书卡片的标题样式与内容，支持添加卡片主标题、副标题、后缀标签和标题图标。 |
| [普通文本](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/content-components/plain-text) | `div` | 支持 | 普通文本组件支持添加普通文本和前缀图标，并设置文本大小、颜色、对齐方式等展示样式。 |
| [富文本](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/content-components/rich-text) | `markdown` | 支持 | 富文本（Markdown）组件支持渲染文本、图片、分割线等元素。 |
| [图片](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/content-components/image) | `img` | 支持 | 图片组件支持通过调用[上传图片](https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/image/create)接口或在新版飞书卡片搭建工具中上传图片，在卡片内添加图片。 |
| [多图混排](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/content-components/multi-image-laylout) | `img_combination` | 支持 | 多图混排组件支持通过调用[上传图片](https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/image/create)接口或在新版飞书卡片搭建工具中上传图片，在卡片内添加多张图片。 |
| [人员](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/content-components/user-profile) | `person` | 支持 | 人员组件支持展示人员的用户名和头像。你可通过传入人员的 open_id、user_id 或 union_id 使用该组件。 |
| [人员列表](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/content-components/user-list) | `person_list` | 支持 | 人员列表组件支持展示多个人员的用户名和头像。你可通过传入人员的 open_id、user_id 或 union_id 使用该组件。 |
| [图表](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/content-components/chart) | `chart` | 支持 | 图表组件基于 [VChart](https://www.visactor.io/) 的图表定义，支持折线图、面积图、柱状图、饼图、词云等多种数据呈现方式，帮助你可视化各类信息，提高信息沟通效率。 |
| [表格](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/content-components/table) | `table` | 支持 | 表格组件支持在表格中添加普通文本、选项标签、人员列表以及数字格式的内容。 |
| [分割线](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/content-components/divider) | `hr` | 支持 | 分割线组件是一条长横线，用于分割卡片的内容，使呈现内容更清晰。 |

### 交互类组件

| 组件（官方说明） | JSON 写法 | 搭建工具 | 用途 |
| --- | --- | --- | --- |
| [输入框](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/input) | `input` | 支持 | 输入框组件支持收集不固定的文本内容，如原因、评价、备注等。 |
| [按钮](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/button) | `button` | 支持 | 按钮组件提供配置按钮的回传交互能力或者链接跳转能力，并支持多种样式和尺寸。 |
| [折叠按钮组](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/overflow) | `overflow` | 支持 | 折叠按钮组组件支持将多个按钮添加在折叠按钮组中，默认情况下按钮组为折叠状态，点击按钮组将会展示组内所有按钮。 |
| [下拉选择-单选](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/single-select-dropdown-menu) | `select_static` | 支持 | 下拉选择-单选组件支持自定义单选菜单的选项文本、图标和回传参数。 |
| [下拉选择-多选](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/multi-select-dropdown-menu) | `multi_select_static` | 支持 | 下拉选择-多选组件支持自定义多选菜单的选项文本、图标和回传参数。 |
| [人员选择-单选](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/single-select-user-picker) | `select_person` | 支持 | 从指定人员中选择一人。 |
| [人员选择-多选](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/multi-select-user-picker) | `multi_select_person` | 支持 | 人员选择-多选组件支持添加指定人员作为多选选项。 |
| [日期选择器](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/date-picker) | `date_picker` | 支持 | 日期选择器组件支持提供日期选项。 |
| [时间选择器](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/time-selector) | `picker_time` | 支持 | 时间选择器组件支持提供时间选项。 |
| [日期时间选择器](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/date-time-picker) | `picker_datetime` | 支持 | 日期时间选择器组件支持提供时间和日期选项。 |
| [多图选择](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/image-picker) | `select_img` | 不支持 | 多图选择组件支持提供图片选项，支持单选、多选图片。 |
| [勾选器](https://open.feishu.cn/document/uAjLw4CM/ukzMukzMukzM/feishu-cards/card-json-v2-components/interactive-components/checker) | `checker` | 不支持 | 勾选器支持配置回调响应，主要用于任务勾选的场景。 |

<!-- official-index:end -->

## 只能写在父对象里的标签

| `tag` | 写在哪里 | 用途 |
| --- | --- | --- |
| `column` | `column_set.columns[]` | 定义一列；该列里的内容放进它自己的 `elements`。 |
| `plain_text` | 如 `header.title`、`button.text`、`div.text` | 用 `content` 放普通文字。正文要用普通文本组件时，外层写 `div`。 |
| `lark_md` | 如 `div.text`、`header.title` | 字段内的简化 Markdown；不同字段支持的语法不同。完整富文本用 `markdown` 组件。 |
| `text_tag` | `header.text_tag_list[]` | 在标题旁显示短标签。文字再放进内层 `text` 对象。 |
| `standard_icon` | 支持图标的组件的 `icon` 等字段 | 用 `token` 选择飞书图标库中的图标。 |
| `custom_icon` | 支持自定义图标的 `icon` 等字段 | 用 `img_key` 指向上传好的图片。 |

另有 `fallback_text` 出现在官方表单回调示例的 `fallback.tag` 中；它描述兜底文本，不是正文组件。[卡片结构](https://open.larkoffice.com/document/feishu-cards/card-json-v2-structure)中的 `body`、`elements`、`header` 都是字段名，不要写成 `tag`。

## 富文本里的尖括号标签

以下写法放在 `{"tag":"markdown","content":"…"}` 的 `content` 字符串里。[富文本组件原文](https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/content-components/rich-text)同时列出了完整 Markdown 语法和各属性的限制。

| 标签 | 写法示例 | 用途 |
| --- | --- | --- |
| `br` | `第一行<br/>第二行` | 换行，也可在 JSON 字符串中用 `\n`。 |
| `hr` | `上文\n<hr/>\n下文` | 分割线，须独占一行。 |
| `font` | `<font color='red'>延期</font>` | 改文字颜色。 |
| `text_tag` | `<text_tag color='green'>已通过</text_tag>` | 显示带底色的短标签。 |
| `number_tag` | `<number_tag>3</number_tag>` | 显示数字角标，可配置颜色和跳转。 |
| `at` | `<at id='ou_xxx'></at>` | 提及指定人；将示例 ID 换成真实 ID。`<at id=all></at>` 受群权限限制。 |
| `person` | `<person id='ou_xxx' show_name=true show_avatar=true></person>` | 展示成员姓名和头像；需要通知对方时用 `at`。 |
| `a` | `<a href='https://open.feishu.cn'>开放平台</a>` | 普通网页链接。 |
| `link` | `<link icon='chat_outlined' url='https://open.feishu.cn'>查看详情</link>` | 带图标的链接，还可给各客户端设置不同地址。 |
| `local_datetime` | `<local_datetime millisecond='1767225600000' format_type='date_num'></local_datetime>` | 按读者当地时区显示时间；输入 Unix 毫秒时间戳。 |
| `raw` | `<raw>**原文**</raw>` | 原样展示文本。 |
| `audio` | `<audio file_key='file_v3_xxx' audio_id='1'></audio>` | 内嵌音频。替换为真实文件 key；低于 7.49 的客户端可配置兜底文案和链接。 |

粗体 `**文字**`、图片 `![说明](image_key)` 和飞书表情 `:DONE:` 都是富文本语法，但不写成尖括号标签。

## 维护旧卡片：JSON 1.0

旧卡片往往没有 `schema`，正文放在顶层 `elements`。[1.0 组件目录](https://open.larkoffice.com/document/feishu-cards/card-components/component-overview)和 [2.0 迁移说明](https://open.larkoffice.com/document/feishu-cards/card-json-v2-breaking-changes-release-notes)需对照使用。尤其留意两个已移除的标签：

| 1.0 标签 | 原用途 | 迁移到 2.0 |
| --- | --- | --- |
| `note` | 弱化显示备注 | 用 `div`，设置 `notation` 字号、灰色文字，按需添加图标。 |
| `action` | 将交互控件装进一个模块 | 直接放置 `button`、`overflow` 等组件；需要横排时使用 `column_set`。 |
