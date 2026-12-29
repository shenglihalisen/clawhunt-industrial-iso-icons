# 工业控制台 · 等距机械图标系统

![首屏截图](evidence/shot_1440.png)

![768px](evidence/shot_768.png) · ![390px](evidence/shot_390.png)


给工业设备监控控制台做的 24 枚等距（30°）机械图标：24×24 网格、1.5 px 描边、圆头圆角，按「动力 / 流体 / 控制 / 结构」四组各 6 枚。每个体块用顶面、左面、右面三层明度区分，状态灯和操作焦点统一用橙色。

## 怎么跑

双击 `solution/index.html`，或者 `cd solution && python -m http.server 8000`。

## 仓库里有什么

- `task/brief.md` —— 需求书（R1–R11）
- `inputs/data/icons.json` —— 24 枚图标的几何定义（等距体块与辅助原语）
- `inputs/design/spec.md` —— 等距投影、尺寸、配色与主题规范；`reference.png` 是 1440×900 参考截图
- `solution/` —— `index.html` / `styles.css` / `app.js` / `data.js`
- `rubric.md` —— 评分表（V1–V5 / F1–F6 / Q1–Q6）
- `tools/` —— `gen_icons.py`、`build_data_js.py`、`capture_reference.py`、`verify.py`

## 实测

| 项 | 结果 |
|---|---|
| `python tools/verify.py` | 72/72 |
| 参考截图相似度 | 1.0000 |
| 确定性截图 SHA-256 | `597d1755…`（两次独立加载相同） |
| 聚合哈希（JS vs Python） | `be473e15`，一致 |
| 图标数量 | 24 枚，4 组 × 6 |
| 视口 | 390 / 768 / 1440 无横向滚动 |

## 说明

- 等距体块统一走 `iso(cx, cy, w, h, z)` 构造：顶面 `p`、左侧面 `s`、右侧面 `p` 减淡；强调 `a` / `d` 只给灯、焦点这类小部件。
- 网格 24×24、安全区 1.5、描边 1.5 px；尺寸 24 / 32 / 48 / 64，描边 1.25 / 1.5 / 2。
- 主题两套：「控制台暗 / 蓝图亮」，角色色映射在 `inputs/design/spec.md`。
- SVG 字符串 JS 与 Python 各自独立生成并逐字符比对，数字格式必须统一。

> 逐条验收自查：[ACCEPTANCE.md](ACCEPTANCE.md)

## 已知边界

- 等距体块共用 `iso()` 构造，复杂机械细节会被限制在 3–6 个原语内。
- 暗/亮主题色值在 `app.js` 调色表里，未做对比度自动检测。

## 授权

MIT。几何、规范、参考图均为原创。详见 `PROVENANCE.md`。

---

**English.** A 24-icon isometric (30°) system for an industrial console: 24×24 grid, 1.5 px strokes, four groups of six (power, fluid, control, structure). Every solid is built from a shared isometric helper with top/left/right faces shaded separately, and amber is reserved for status lights and focus states. Search, group filter, size/stroke switching, dark/blueprint themes, guides, SVG copy and sprite/JSON export; `python tools/verify.py` runs 72 checks with a JS==Python aggregate hash. MIT.
