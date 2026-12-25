# Excalidraw 元素 JSON 模板（Element Templates）

复制以下 JSON 结构拼装元素。颜色一律从 `references/color-palette.md` 中对应预设取值；中文标题与说明使用 `"fontFamily": 2`（无衬线），代码路径、标识符与深色证据卡正文使用 `"fontFamily": 3`（等宽）。

## 1. 自由悬浮文字（默认首选，无外框）

```json
{
  "type": "text",
  "id": "sec1_title",
  "x": 40,
  "y": 174,
  "width": 290,
  "height": 26,
  "text": "入口系统（开放接入规范）",
  "originalText": "入口系统（开放接入规范）",
  "fontSize": 20,
  "fontFamily": 2,
  "textAlign": "left",
  "verticalAlign": "top",
  "strokeColor": "#1e40af",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 1,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 110001,
  "version": 1,
  "versionNonce": 110002,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "containerId": null,
  "lineHeight": 1.25
}
```

## 2. 结构线段（时间轴脊柱、无框树干/树枝、汇聚母线、分段虚线分隔符）

```json
{
  "type": "line",
  "id": "spine_line",
  "x": 80,
  "y": 116,
  "width": 840,
  "height": 0,
  "strokeColor": "#4f5d75",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 2,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 100010,
  "version": 1,
  "versionNonce": 100011,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "points": [[0, 0], [840, 0]]
}
```

## 3. 时间轴锚点圆点（12～16px）

```json
{
  "type": "ellipse",
  "id": "spine_dot_1",
  "x": 140,
  "y": 109,
  "width": 14,
  "height": 14,
  "strokeColor": "#eb6c36",
  "backgroundColor": "#f3e9e5",
  "fillStyle": "solid",
  "strokeWidth": 2,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 100012,
  "version": 1,
  "versionNonce": 100013,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false
}
```

## 4. 圆角矩形 + 框内居中绑定文字（成对出现）

矩形的 `boundElements` 必须同时列出内部文字 ID 和所有连向它的箭头 ID：

```json
{
  "type": "rectangle",
  "id": "step_verify",
  "x": 360,
  "y": 240,
  "width": 240,
  "height": 96,
  "strokeColor": "#eb6c36",
  "backgroundColor": "#f3e9e5",
  "fillStyle": "solid",
  "strokeWidth": 2,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 200010,
  "version": 1,
  "versionNonce": 200011,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": [
    {"id": "step_verify_txt", "type": "text"},
    {"id": "arr_in", "type": "arrow"}
  ],
  "link": null,
  "locked": false,
  "roundness": {"type": 3}
},
{
  "type": "text",
  "id": "step_verify_txt",
  "x": 380,
  "y": 264,
  "width": 200,
  "height": 48,
  "text": "拓扑无环校验\n按波次推进子任务",
  "originalText": "拓扑无环校验\n按波次推进子任务",
  "fontSize": 18,
  "fontFamily": 2,
  "textAlign": "center",
  "verticalAlign": "middle",
  "strokeColor": "#2d3142",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 1,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 200012,
  "version": 1,
  "versionNonce": 200013,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "containerId": "step_verify",
  "lineHeight": 1.3
}
```

## 5. 深色代码 / JSON 证据卡（外框 + 白色标题 + 绿色等宽代码）

代码文字使用独立的悬浮左对齐 `text`（`containerId: null`），四周留足 `≥ 18px` 内边距，防止右边界溢出：

```json
{
  "type": "rectangle",
  "id": "ev_card_1",
  "x": 44,
  "y": 420,
  "width": 380,
  "height": 132,
  "strokeColor": "#4f5d75",
  "backgroundColor": "#1e293b",
  "fillStyle": "solid",
  "strokeWidth": 2,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 210010,
  "version": 1,
  "versionNonce": 210011,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "roundness": {"type": 3}
},
{
  "type": "text",
  "id": "ev_card_1_hdr",
  "x": 62,
  "y": 434,
  "width": 344,
  "height": 22,
  "text": "出站 Webhook 事件头与载荷",
  "originalText": "出站 Webhook 事件头与载荷",
  "fontSize": 15,
  "fontFamily": 2,
  "textAlign": "left",
  "verticalAlign": "top",
  "strokeColor": "#ffffff",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 1,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 210012,
  "version": 1,
  "versionNonce": 210013,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "containerId": null,
  "lineHeight": 1.25
},
{
  "type": "text",
  "id": "ev_card_1_code",
  "x": 62,
  "y": 464,
  "width": 344,
  "height": 72,
  "text": "Idempotency-Key: evt-9c2a...\nX-Superagent-Event: waiting_input\n{\"task_id\":\"tsk-4f8a\",\"depth\":1}",
  "originalText": "Idempotency-Key: evt-9c2a...\nX-Superagent-Event: waiting_input\n{\"task_id\":\"tsk-4f8a\",\"depth\":1}",
  "fontSize": 14,
  "fontFamily": 3,
  "textAlign": "left",
  "verticalAlign": "top",
  "strokeColor": "#22c55e",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 1,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 210014,
  "version": 1,
  "versionNonce": 210015,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "containerId": null,
  "lineHeight": 1.35
}
```

## 6. 连接箭头（含折线绕行点与双端绑定）

给箭头配说明标签时，用独立的悬浮 `text` 放在水平线段的**正上方（`y - 22`）或正下方（`y + 8`）**，绝不叠在线段坐标上：

```json
{
  "type": "arrow",
  "id": "arr_in",
  "x": 220,
  "y": 288,
  "width": 136,
  "height": 0,
  "strokeColor": "#eb6c36",
  "backgroundColor": "transparent",
  "fillStyle": "solid",
  "strokeWidth": 2,
  "strokeStyle": "solid",
  "roughness": 0,
  "opacity": 100,
  "angle": 0,
  "seed": 220010,
  "version": 1,
  "versionNonce": 220011,
  "isDeleted": false,
  "groupIds": [],
  "boundElements": null,
  "link": null,
  "locked": false,
  "points": [[0, 0], [136, 0]],
  "startBinding": {"elementId": "origin_node", "focus": 0, "gap": 4},
  "endBinding": {"elementId": "step_verify", "focus": 0, "gap": 4},
  "startArrowhead": null,
  "endArrowhead": "arrow"
}
```
