# 工业控制台 · 等距机械图标系统规范（v1.0.0）

## 1. 网格与构造
| 项 | 规定值 |
|---|---|
| 画布 / viewBox | `0 0 24 24` |
| 安全区（padding） | `1.5`（全部坐标落在 `0..24`） |
| 统一描边 | `1.5 px`（交互可切换 `1.25 / 1.5 / 2`） |
| 端点 / 连接 | `round` / `round` |
| 构造基准 | 30° 等距投影 · 三面明度分层 |
| 图标数量 | `24` 枚，动力 / 流体 / 控制 / 结构 四组各 6 枚 |
| 每枚原语数 | `3–6` 个 SVG 几何原语（line / circle / ellipse / rect / path） |

## 2. 语义与颜色角色
| role | 含义 | 暗色主题 | 亮色主题 |
|---|---|---|---|
| `p` | 主轮廓与顶面 | #dfe7ef | #233447 |
| `s` | 侧面与辅助结构 | #7d90a6 | #71849a |
| `a` | 状态灯与操作焦点 | #ff9f43 | #c96a10 |
| `d` | 强调实心点 | #ff9f43 | #c96a10 |

## 3. 目录与命名
- 图标 id 使用小写英文短词，与 `inputs/data/icons.json` 一一对应；导出 symbol 命名为 `ico-<id>`。
- 全部素材与代码由 `tools/gen_icons.py` 参数化合成，无外部图片、字体、CDN 或第三方库。
- `solution/data.js` 由 `tools/build_data_js.py` 自动生成，运行时不发起网络请求。

## 4. 导出约定
- SVG Sprite：`viewBox="0 0 24 24"`，所有 symbol 统一 `stroke-width="1.5"`。
- 单图标 SVG：带 `data-icon` / `role="img"` / `aria-label`，可直接复制。
- JSON：含 `system / version / grid / stroke / icons`。
