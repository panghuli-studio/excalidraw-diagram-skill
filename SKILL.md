---
name: excalidraw-diagram
description: 使用 Excalidraw 绘制兼具视觉论证与代码/JSON 证据的配图（.excalidraw 源文件 + 高清 PNG/SVG 导出 + 浏览器几何自动质检）。当用户说画架构图、画流程图、Excalidraw、重绘 README 的图、画系统拓扑图、画概念对比图、画生活类比图、画事件风暴图、画排障时间轴、做客户需求流程草图或做竖版科普配图时使用。
---

# Excalidraw 多题材视觉论证绘图（Excalidraw Diagram）

> **类型**：能力技能。
>
> **不归这里**：技术博客的体裁结构、段落节奏与配图取舍判据走 `blog-writing`；代码仓库的文档同步、禁用套话与演进历史去处走 `doc-style`；九层架构拆分与 ADR 十段结构走 `arch-doc`；超过 6 条消息的严格协议时序表或大型类继承图优先用 PlantUML。

## 核心原则：图用来论证，不是把文字塞进方框

一张合格的图必须同时通过两项检验：

1. **同构检验（Isomorphism Test）**：遮住图里全部文字，光看几何形状、疏密与连线拓扑，读者依然能看出这是“一对多扇出”“多路汇聚”“左右好坏对照”“主路与异常分支”还是“协议隔离边界”。把 5 段文字塞进 5 个一模一样的圆角矩形排成一行，属于必须重画或删掉的废图。
2. **教学与证据检验（Education & Evidence Test）**：技术架构与排障图必须展示**真实长相**——真实接口路径（`POST /v1/tasks`）、真实事件或字段名（`waiting_input`、`Idempotency-Key`）、真实报错切口或 JSON 载荷摘要，禁止只写抽象占位词（`Frontend -> Protocol -> Backend`）。

**少用容器框**：默认用**自由悬浮文字 + 结构线条**（时间轴脊柱、树状分叉线、汇聚母线）建立层级，只在表示独立实体、决策分流、起止状态或深色代码证据卡时才加几何外框。全图装在几何框里的文字元素占比控制在 **30% 以内**。

---

## 第一步：按载体与题材选定预设（`--preset`）

动手写任何坐标之前，先按目标载体选定预设档位。不同载体的画布宽度、手机端字号下限、色板和笔触完全不同（各题材的完整排版母版见 `references/genre-playbooks.md`，色板色值见 `references/color-palette.md`）：

| `--preset` | 适用题材与载体 | 画布宽度预算 | 高宽比上限 | 最小字号 | `roughness` | 绑定色板 | 核心结构限制 |
|---|---|---|---|---|---|---|---|
| `blog` | 技术博客流程图、左右心智对照、排障因果时间轴（桌面 `700px` / 手机 `343px` 正文栏） | `860～1000px` | `≤ 0.75` | `18px` | `0` | `editorial-mono-accent` | 单图只讲一件事，主路径节点 `≤ 5`；浅灰圆角底卡 `#f5f5f5` + **唯一橙色 `#eb6c36` 标主路径** |
| `blog-analogy` | 博客抽象概念的生活类比卡片图（如身份证/工牌类比证书签名链） | `860～1000px` | `≤ 0.75` | `18px` | `1`（微手绘） | `analogy-illustration` | 上排日常物件 ↔ 下排技术概念一一虚线对应；图底必须有一行具体事实写明**类比停在哪里** |
| `readme` | GitHub `README.md` 首页全景架构图、复杂多组件协议协同图 | `1280～1520px` | `≤ 0.65` | `12px` | `0` | `architecture-semantic` | 三层缩放：顶层步骤脉络轴 + 中层虚线分区与异构拓扑 + 底层 `#1e293b` 真实接口/JSON 证据卡 |
| `arch` | `docs/01..07` 架构文档（事件风暴轴、C4 L1/L2 数据流、ADR 约束漏斗） | `1000～1360px` | `≤ 0.75` | `13px` | `0` | `architecture-semantic` 或 `editorial-mono-accent` | **消息总线/状态库必须画成独立节点**（禁省成点对点连线）；**未实现部分强制用 `dashed` 虚线** |
| `topology` | 部署与运维仓（宿主机、LXD 容器、K8s 集群、网段端口与凭据落点） | `1080～1440px` | `≤ 0.75` | `13px` | `0` | `architecture-semantic` | 用 `frame` 或浅色虚线框圈定主机/网段边界，箭头方向严格对应**主动发起网络连接的一方** |
| `sketch` | 客户需求调研（`client-discovery`）角色泳道草图、报价一期/二期范围边界图 | `1000～1360px` | `≤ 0.80` | `15px` | `1`（白板手绘） | `architecture-semantic` | 按客户岗位分泳道；推测环节挂黄色 `?` 标签供客户纠错；实线框 = 一期交付，虚线框 = 二期/外部 |
| `social-card` | 小红书 / 手机竖屏技术科普图卡 | `1080px`（高 `1440px`） | `3:4` 竖版 | `24px` | `0` 或 `1` | `architecture-semantic` | 自上而下纵向脊柱或上下反差对比，标题 `36～44px`，单屏不超过 4 个视觉锚点 |

---

## 第二步：概念到视觉结构的同构映射

每个主要概念按它**实际执行的动作**选几何结构，同一张多模块图里严禁所有区域都摆成同款矩形网格：

| 概念行为 | 视觉结构（Pattern） | Excalidraw 元素组合 |
|---|---|---|
| 一处触发、多路并行分发 | **扇出（Fan-Out）** | 1 个主节点向右侧 2～4 个并行节点发射放射状 `arrow` |
| 多路产物合并校验或汇总 | **汇聚母线（Collector Bus）** | 各并行节点右侧引出短水平 `line` 汇入一条垂直母线，再由**单根** `arrow` 指向终点 `ellipse`（避免多箭头叠压同一锚点） |
| 层级目录、注册表、分类树 | **无框树（Line Tree）** | 1 根垂直主干 `line` + 多根水平短横枝 `line` + 右侧自由悬浮 `text`（零外框） |
| 按时间或阶段推进的脉络 | **时间轴脊柱（Timeline Spine）** | 贯穿水平/垂直 `line` + `12～16px` 语义色圆点 `ellipse` + 悬浮步骤说明 |
| 请求分流、轻重路由、条件守卫 | **菱形分流（Decision Split）** | `diamond` 节点 + 一条就近短闭环虚线（如日常直答/快速拒绝）+ 一条主干实线 |
| 直觉误区 vs 真实设计、改造前后 | **左右并置反差（Side-by-Side）** | 左区灰虚线画高耦合旧做法，右区实线 + 主强调色画解耦新做法 |
| 协议隔离边界、域术语切换点 | **留白通道 + 分段虚线（Protocol Gap）** | 垂直 `dashed` 分隔线在跨界箭头穿过处**主动断开留出空白通道**，避免虚线切穿连线上的中文标签 |
| 真实请求体、CLI 命令、报错证据 | **深色证据卡（Evidence Card）** | `#1e293b` 圆角矩形 + `#ffffff` 卡片小标题 + `#22c55e` 等宽代码正文 |

### 双字体与语义形状规范

渲染器按元素的 `fontFamily` 字段自动绑定中英文字体栈，混排时严格分层：

- **`fontFamily: 2`（中文无衬线正文栈）**：映射 `PingFang SC, Hiragino Sans GB, Noto Sans CJK SC, sans-serif`。用于总标题、分区标题、节点名称、业务说明和箭头上的中文动作词。
- **`fontFamily: 3`（代码与协议等宽栈）**：映射 `JetBrains Mono, Cascadia, SFMono-Regular, Noto Sans Mono CJK SC, monospace`。专用于 `#1e293b` 深色证据卡正文、HTTP 路径、CLI 命令、文件名与标识符。
- **`fontFamily: 1`（手绘白板栈）**：仅在 `sketch` 或 `blog-analogy` 需要纯手绘白板字感时按需选用。
- **标点纪律**：中文句子内部统一使用全角标点（`（`、`）`、`：`、`？`、`·`），汉字与英文单词/数字之间留一个半角空格；代码证据卡内部使用英文半角标点。
- **`opacity` 固定为 `100`**：用字号、粗细和语义色区分主次，不用半透明降低可读性。

---

## 第三步：分节构建 `.excalidraw` JSON（禁止写脚本拼坐标、禁止一次吐整张大图）

元素模板与字段定义见 `references/element-templates.md` 与 `references/json-schema.md`。

1. **分节写入（Section-by-Section）**：
   - 中大型图（元素 `> 25` 个）**必须分 2～4 次构建**：先用 `write_file` 创建 JSON 外壳与第 1 节（如顶层脉络 + 左侧入口区），再用 `edit_file` 逐节追加中层与右侧分区。
   - **禁止写 Python 脚本批量算坐标生成 `.excalidraw`**：手写语义化字符串 ID（如 `"task_hub"`、`"arr_entry_post"`）并在分节时精调间距，后续修几何质检告警时一眼就能定位。
2. **种子与双端绑定**：
   - 按分区给 `seed` 分段（如第 1 区 `100xxx`、第 2 区 `200xxx`、第 3 区 `300xxx`）。
   - 凡是带 `startBinding` / `endBinding` 的 `arrow`，目标形状的 `boundElements` 数组里必须同步登记 `{"id": "<arrow_id>", "type": "arrow"}`；框内居中文字同时设置形状 `boundElements` 与文字 `containerId`。

---

## 第四步：渲染、浏览器 `getBBox()` 自动几何质检与视觉闭环（必做）

JSON 写完绝不等于画完。必须运行渲染与自动几何质检脚本，并用 `Read` 工具亲眼查看导出的 PNG，循环修到**质检脚本零报错且视觉排版均衡**为止：

```bash
# 渲染高清 2x PNG 并执行对应题材的 DOM 几何与可读性质检
python3 ~/.agents/skills/excalidraw-diagram/references/render_excalidraw.py <path/to/diagram.excalidraw> --preset <preset>

# 博客配图额外加 --mobile-preview（同步生成 700px 桌面栏与 343px 手机栏实测预览图，可选 --svg 导出纯净 SVG）
python3 ~/.agents/skills/excalidraw-diagram/references/render_excalidraw.py <path/to/diagram.excalidraw> --preset blog --mobile-preview
```

> 运行环境自动托管在本机 `~/.cache/excalidraw-diagram/`（首次运行缺少虚拟环境或离线包时脚本自动初始化，不在 `~/.agents/skills/` 内产生平台相关的 `.venv` 目录）。

### 自动质检拦截的 7 类缺陷（脚本返回非零码时必须修完重跑）

1. `TEXT_OVERFLOW`：文字渲染后的真实像素包围盒超出了所属容器或深色证据卡的内边距（修法：加宽卡片或精简代码行）。
2. `TEXT_OVERLAP`：两个文字元素的真实渲染包围盒发生重叠（修法：拉开 `x`/`y` 间距）。
3. `LINE_CROSSES_TEXT`：箭头折线或分隔虚线穿过了文字阅读区（修法：把标签移到线段上方/下方留白处，或在跨界通道处断开垂直分隔虚线）。
4. `ASPECT_RATIO`：画布高宽比超出当前 `--preset` 上限（如博客图高超过宽的 `0.75` 倍；修法：改为横向双列或拆成总览 + 局部两张图）。
5. `MOBILE_FONT_TOO_SMALL`：`blog` / `blog-analogy` 折算到 `700px` 文章显示栏后最小字号低于 `12 CSS px`（修法：画布宽 `1000px` 时字号调至 `≥ 18px`，或收窄画布总宽）。
6. `ASCII_PUNCT_NEAR_CJK`：中文说明文字（非代码卡）紧挨英文半角 `, : ; ? ! ( )`（修法：换全角中文标点）。
7. `PALETTE_DRIFT`：使用了当前预设色板之外的野生颜色（修法：严格从 `references/color-palette.md` 取值）。

### 交付与入库准则

1. **源文件与导出图并存**：代码仓与文档仓同时提交 `<name>.excalidraw` 与 `<name>.png`（或 `<name>.svg`），并在仓库文档检查脚本中校验 `.excalidraw` JSON 合法且对应导出图非空，方便后续随代码演进直接局部修改重渲。
2. **至少 2 轮视觉审视**：即便第一遍自动几何质检 `PASS`，也必须用 `Read` 工具打开 PNG（博客图同时看 `.700w.png` 与 `.343w.png`）检查视觉重心、留白呼吸感与箭头落点，清理完临时预览文件后再交付。
