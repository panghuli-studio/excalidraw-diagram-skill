# Excalidraw v2 JSON 结构参考（JSON Schema）

## 顶层文档骨架

```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",
  "elements": [],
  "appState": {
    "viewBackgroundColor": "#ffffff",
    "gridSize": 20
  },
  "files": {}
}
```

## 常用元素类型

| `type` | 用途 | 关键属性 |
|---|---|---|
| `rectangle` | 处理步骤、核心枢纽、深色代码证据卡、拟物类比卡 | `"roundness": {"type": 3}` 开启圆角 |
| `ellipse` | 流程起止点、汇总完成态、时间轴 `12～16px` 标记圆点 | 起止胶囊宽 `180～240`、高 `66～76` |
| `diamond` | 分流判断、推测待确认节点 | 菱形内部有效文字区约为宽高的 `60%`，文字宜精炼为两行短词 |
| `line` | 时间轴脊柱、无框目录树、多路汇聚母线、分段虚线边界 | `points` 为相对 `(x, y)` 的折点数组 `[[0, 0], [dx, dy], ...]` |
| `arrow` | 有向流转、扇出、回调与重排闭环 | `points`、`startBinding`、`endBinding`、`endArrowhead: "arrow"` |
| `text` | 悬浮标题/说明（`containerId: null`）或框内绑定文字（`containerId: "<shape_id>"`） | `text` 与 `originalText` 保持一致，只放可读文本 |
| `frame` | 主机、容器或交付期数边界分组框 | `"name": "宿主机 (198.51.100.1)"` |

## 字体与笔触属性枚举

| 属性 | 取值 | 含义与适用场景 |
|---|---|---|
| `fontFamily` | `2` | **中文无衬线正文栈**（`PingFang SC, Noto Sans CJK SC, sans-serif`）：标题、说明、节点名、中文边标签 |
| `fontFamily` | `3` | **等宽代码栈**（`JetBrains Mono, Cascadia, Noto Sans Mono CJK SC, monospace`）：接口路径、命令、JSON 证据卡 |
| `fontFamily` | `1` | **手绘白板栈**（`Virgil` + 中文回退）：可选用于纯手绘风草图 |
| `roughness` | `0` | 利落平滑几何线条（`blog`、`readme`、`arch`、`topology` 默认） |
| `roughness` | `1` | 自然白板微手绘笔触（`blog-analogy`、`sketch` 默认） |
| `strokeStyle` | `"solid"` / `"dashed"` / `"dotted"` | 实线为主路径与已实现模块；`dashed` 为回退旁路、分区边界、对应映射线及**未实现规划模块** |
| `strokeWidth` | `1` / `2` / `3` | `1` 用于辅助分隔虚线；`2` 用于常规形状与箭头；`3` 仅用于全图唯一 Hero 核心框或主路径强调 |
| `opacity` | `100` | 固定 `100`，不靠透明度做层级 |
