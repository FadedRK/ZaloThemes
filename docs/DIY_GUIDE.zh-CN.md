[English](DIY_GUIDE.en.md) | [Tiếng Việt](DIY_GUIDE.vi.md) | **简体中文**

# ZolaRK 全局主题 DIY 开发指南

本指南用于制作适配 **ZolaRK 全局主题引擎** 的浅色/深色双模式主题。手动替换素材请查 [分组素材速查表](../spec/ASSET_REFERENCE.md)，AI 或自动化脚本请直接读取 [theme_file_manifest.json](../spec/theme_file_manifest.json) 与 [zalo_alias_map.json](../spec/zalo_alias_map.json)。

---

## 1. 引擎核心特性与规则

- **覆盖优先级**：`单独自定义聊天背景 / 气泡` > `全局主题包` > `Zalo 原生界面`。
- **支持轻量换皮与全量定制**：ZIP 根目录仅需 `config.json`（推荐附带 `colors.json`），任何未提供的页面背景、气泡或图标都会平滑回退到 Zalo 原生样式。
- **全彩图标原色渲染（`AlwaysOriginal`）**：引擎已自动为全部主题图标开启原色保护并拦截 Zalo 单色着色，可直接放入彩色游戏装备、角色徽章或手绘插画，不会被染成纯色方块。
- **浅色 / 深色双模式自动切换**：在 `@3x` 前加 `_dark` 即为深色版本（如 `images/chat_bg_dark@3x.jpg`）。页面背景与图标在缺少 `_dark` 时自动回退浅色版，**聊天气泡在深色模式下必须提供对应 `_dark` 文件**。
- **支持格式与体积上限**：支持 `.png`、`.jpg` / `.jpeg` 与 `.pdf`（推荐 `@3x`）。高清海报背景推荐用 `.jpg` 以轻松控制在引擎 **64 MB 解压上限**内；聊天气泡与图标必须使用透明底 **RGBA `.png`**。

---

## 2. 目录结构（扁平 ZIP 根目录）

```text
MyTheme/
├── config.json         # 必需：主题信息、气泡 capInsets 与粒子配置
├── colors.json         # 推荐：[浅色, 深色] 配色表
├── cover.png           # 推荐：600×780 封面图（PNG 或 JPG）
├── images/             # 可选：启动图、浅/深页面背景与 8 张聊天气泡
└── icon/               # 可选：部分图标或完整 129 个 RGBA PNG 图标
```

> 请**不要**放入 `tabbar_bg` 或 `navbar_bg`，以免破坏 ZolaRK 的悬浮液态玻璃底栏与透明顶栏。

---

## 3. `config.json` 与 `colors.json`

### `config.json`

引擎真实支持的 `particle.type` 枚举值仅包含：`"none"`、`"snow"`、`"confetti"`（`density`：`0.2–2.0`，`speed`：`0.3–2.0`，`opacity`：`0.15–1.0`）。

```json
{
  "themeId": "MyCustomTheme",
  "name": "My Theme",
  "name_zh": "我的主题",
  "name_vi": "Chủ đề của tôi",
  "author": "YourName",
  "version": "1.0.0",
  "appearance": "auto",
  "description": "适用于 ZolaRK 的浅色/深色双模式全局主题。",
  "bubble": {
    "capInsets": [18, 22, 18, 22],
    "senderTextColor": ["#FFFFFF", "#FFFFFF"],
    "senderLinkColor": ["#FFF1C1", "#FFF1C1"],
    "receiverTextColor": ["#1C1E21", "#F5F7FA"]
  },
  "pageBackgrounds": {
    "dimAlphaLight": 0.0,
    "dimAlphaDark": 0.0,
    "useGlobalFallback": false
  },
  "particle": {
    "type": "none",
    "density": 1.0,
    "speed": 1.0,
    "opacity": 0.85
  },
  "blacklistViewControllers": []
}
```

- 轻量换皮若只提供一张 `images/chat_bg@3x.jpg`（或 `home_bg`）并希望其他页面复用，将 `"useGlobalFallback"` 设为 `true` 即可。

### `colors.json`

每个颜色值支持单个十六进制字符串（`"#FFFFFF"`）或 `[浅色, 深色]` 二元数组：

```json
{
  "global": {
    "accent": ["#1A56B8", "#38C8FF"],
    "secondaryAccent": ["#C89428", "#F2C957"],
    "gold": ["#C89428", "#F2C957"],
    "background": ["#F5F7FC", "#0D1322"],
    "surface": ["#FFFFFF", "#161E32"],
    "text_primary": ["#1A222C", "#F4F7FA"],
    "text_secondary": ["#5F6E7D", "#A0AEC0"]
  },
  "navbar": {
    "icon": ["#1A56B8", "#F2C957"],
    "title": ["#1B2632", "#F8FAFC"]
  },
  "tabbar": {
    "icon_selected": ["#1A56B8", "#38C8FF"],
    "icon_normal": ["#5B6880", "#9AA5B4"],
    "badge_background": ["#D9381E", "#E5482E"],
    "badge_text": "#FFFFFF"
  },
  "bubble": {
    "me_text": ["#FFFFFF", "#FFFFFF"],
    "me_link": ["#FFE896", "#8CF2FF"],
    "other_text": ["#1C1E21", "#F5F7FA"]
  }
}
```

---

## 4. 素材规格与气泡亮度保护规则

| 素材类别 | 核心数量 | 推荐规格 | 说明 |
| --- | ---: | --- | --- |
| 封面图（`cover.png`） | 1 | `600×780`，PNG/JPG | 主题管理页卡片封面 |
| 启动图（`images/launch_logo@3x.*`） | 1 | `1179×2556`，PNG/JPG | 全屏开屏启动图 |
| 页面背景（`images/*_bg@3x.*`） | 12 *(+4 可选)* | `1179×2556`，PNG/JPG | 6 大主页面（`home`、`contacts`、`discover`、`timeline`、`me`、`chat`）浅/深各一张；可选 `settings_bg` 与 `profile_header_bg`（`1179×720`） |
| 聊天气泡（`images/bubble_*@3x.png`） | 8 | `240×180` 或 `198×144`，RGBA PNG | `bubble_me` / `bubble_other` × 常态/`_hl` × 浅色/`_dark` |
| 功能图标（`icon/*@3x.png`） | 129 *(+1 可选)* | `48` / `72` / `84` / `96` / `144` px RGBA PNG | 全彩原色渲染，完整分组见 [ASSET_REFERENCE.md](../spec/ASSET_REFERENCE.md) |

### 可读性与气泡中心亮度护栏

- **页面背景**：中间阅读区尽量保持柔和（浅色模式推荐亮度 `~0.76–0.85` 保障黑字清晰；深色模式 `~0.14–0.24` 保障白字清晰）。
- **聊天气泡**：引擎会自动计算气泡中心 `40%×40%` 区域感知亮度（`0.0–1.0`），撞色气泡会被自动跳过以防文字看不清：
  - 浅色 `bubble_other`：**必须 `>= 0.45`**（推荐 `>= 0.56`，配原生黑字）；
  - 深色 `bubble_other_dark`：**必须 `< 0.58`**（推荐 `< 0.45`，配原生白字）；
  - 深色 `bubble_me_dark`：**必须 `< 0.68`**（推荐 `< 0.56`，配白字）。

---

## 5. 手动轻量换皮流程

1. 从 `templates/christmas/` 或 `templates/newyear_2027/` 复制 `config.json` 和 `colors.json` 到新目录 `MyTheme/`。
2. 修改 `themeId`、`name`、`name_zh`、`name_vi`、`author` 与 `particle.type`。
3. 按需放入你想替换的图片即可（例如只换 `images/chat_bg@3x.jpg`、`images/chat_bg_dark@3x.jpg` 和底栏 5 组图标 `icon/tab_*@3x.png`，文件名查 [ASSET_REFERENCE.md](../spec/ASSET_REFERENCE.md)）。
4. 运行本地校验（默认模式支持轻量换皮，仅提示图标覆盖率而不阻断打包）：
   ```bash
   python tools/validate_theme.py MyTheme
   ```
5. 一键打包扁平根目录 ZIP：
   ```bash
   python tools/pack_theme.py MyTheme --output dist/MyTheme.zip
   ```

---

<a id="ai-theme-generation"></a>
## 6. 使用 AI 一键生成主题

### 提示词模板 A — 纯代码绘制完整主题（Python / Pillow）

```text
请为 ZolaRK 全局主题引擎制作一套浅色/深色双模式完整主题，主题风格为「<你的主题概念，如：赛博霓虹 / 樱花初春>」。

要求：
1. 严格按照 spec/theme_file_manifest.json 与 spec/zalo_alias_map.json 生成全部 153 个核心文件（config.json、colors.json、cover.png、launch_logo、6 浅 + 6 深页面背景、8 张 RGBA 9-Slice 聊天气泡、全部 129 个 RGBA 图标）。
2. 浅色背景中间阅读区保持柔和（亮度 0.76–0.85，黑字清晰），深色背景氛围浓郁且可读（亮度 0.14–0.24，白字清晰）。
3. 气泡与图标均采用 3x–4x 超采样绘制再 LANCZOS 缩回目标尺寸；气泡中心亮度严格满足引擎护栏（浅色 bubble_other >= 0.56、深色 bubble_other_dark < 0.45、深色 bubble_me < 0.56）；所有 *_active 图标做出明显的高亮选中态。
4. particle.type 仅允许 "snow"、"confetti" 或 "none"；不要生成 tabbar_bg 或 navbar_bg。
5. 运行 `python tools/validate_theme.py <主题目录> --strict` 修复全部问题，再用 `python tools/pack_theme.py <主题目录> --strict --output dist/<主题名>.zip` 打包，并输出一张包含背景、气泡与全部图标的预览拼图。
```

### 提示词模板 B — 自备海报与游戏装备 / 插画素材打包

```text
请使用我提供的官方高清海报与装备/角色 PNG 素材，制作一套 100% 全量覆盖、兼容浅色/深色双模式的 ZolaRK 全局主题包。

要求：
1. 严禁用几何图形或字母方块凑数——所有页面背景必须使用我提供的真实海报，spec/theme_file_manifest.json 与 spec/zalo_alias_map.json 中的全部 129 个图标必须使用真实 PNG 素材。
2. 将海报智能构图裁剪为 1179×2556（保存为质量 88 的 .jpg，确保解压总大小远低于 64 MB 上限）：launch_logo 保持高清锐利；浅色页面背景中间叠加柔雾遮罩（中心亮度 0.78–0.85），深色页面背景叠加暗角压暗（中心亮度 0.15–0.22）。
3. 全部图标以全彩原色封装统一质感边框（ZolaRK 已保护原色渲染），兼顾浅色与深色背景辨识度，所有 *_active 状态加入高亮发光边框区分。
4. 制作 8 张风格统一的 RGBA HUD 聊天气泡（capInsets [18, 22, 18, 22]），确保通过引擎中心亮度校验。
5. 运行 `python tools/validate_theme.py <主题目录> --strict` 与 `python tools/pack_theme.py <主题目录> --strict --output dist/<主题名>.zip`，并输出含浅/深模拟文字对比、气泡与全图标网格的视觉验收预览图。
```

---

## 7. 校验、打包与导入

```bash
python -m pip install Pillow

# 默认模式（兼容轻量换皮与完整主题）
python tools/validate_theme.py path/to/MyTheme

# 严格模式（强制校验 100% 覆盖 153 项核心素材）
python tools/validate_theme.py path/to/MyTheme --strict

# 打包为扁平根目录 ZIP（如需严格模式可加 --strict）
python tools/pack_theme.py path/to/MyTheme --output dist/MyTheme.zip
```

**ZIP 打包规范**：
- `config.json`、`colors.json`、`cover.png`、`images/` 和 `icon/` 必须直接位于 ZIP 根目录，禁止外层多套一层文件夹。
- 统一使用正斜杠 `/`；禁止包含 `__MACOSX`、`.DS_Store`、`Thumbs.db`、符号链接或 `..` 路径；解压总体积需小于 **64 MB**。
- 在 iOS 设备中打开 **ZolaRK 设置 → 外观与主题美化 → 全局主题 → 导入主题** 即可导入生效。
