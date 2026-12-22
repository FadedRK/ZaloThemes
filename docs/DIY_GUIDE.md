# ZolaRK 全局主题 DIY 开发指南

适用于集成 **ZolaRK 全局主题引擎（ZTE）** 的新版构建。本指南已依据两份真实主题包逐项反校：

- `ZTE_Christmas_Theme.zip` — Christmas Night / 圣诞夜
- `ZTE_NewYear2027_Theme.zip` — New Year 2027 / 2027 元旦

## 1. 标准主题包结构

两份真实主题包结构完全一致，压缩包根目录直接包含：

```text
Theme.zip
├── config.json
├── colors.json
├── cover.png
├── images/                    # 21 张 PNG
│   ├── launch_logo@3x.png
│   ├── home_bg@3x.png
│   ├── home_bg_dark@3x.png
│   ├── contacts_bg@3x.png
│   ├── contacts_bg_dark@3x.png
│   ├── discover_bg@3x.png
│   ├── discover_bg_dark@3x.png
│   ├── timeline_bg@3x.png
│   ├── timeline_bg_dark@3x.png
│   ├── me_bg@3x.png
│   ├── me_bg_dark@3x.png
│   ├── chat_bg@3x.png
│   ├── chat_bg_dark@3x.png
│   ├── bubble_me@3x.png
│   ├── bubble_me_dark@3x.png
│   ├── bubble_me_hl@3x.png
│   ├── bubble_me_hl_dark@3x.png
│   ├── bubble_other@3x.png
│   ├── bubble_other_dark@3x.png
│   ├── bubble_other_hl@3x.png
│   └── bubble_other_hl_dark@3x.png
└── icon/                      # 129 个语义图标 PNG
```

注意：两个模板内 `images/` 共 21 张图，包括 12 张页面背景、1 张启动图、8 张气泡图。不能把背景另放到 `bg/`。

## 2. config.json 真实字段

圣诞包的真实配置如下；元旦包使用相同字段结构，仅主题信息、颜色和粒子类型不同。

```json
{
  "themeId": "ZTE_Christmas_Night",
  "name": "Christmas Night",
  "name_zh": "圣诞夜",
  "name_vi": "Đêm Giáng Sinh",
  "author": "ZolaThemeEngine",
  "version": "1.0.0",
  "appearance": "auto",
  "description": "Christmas Night dual-mode global theme: frost-white winter day & starry midnight dark wallpapers, velvet red/gold bubbles, and 129 semantic Christmas icons.",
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
    "type": "snow",
    "density": 1.0,
    "speed": 1.0,
    "opacity": 0.85
  },
  "blacklistViewControllers": []
}
```

真实字段：`themeId`、`name`、`name_zh`、`name_vi`、`author`、`version`、`appearance`、`description`、`bubble`、`pageBackgrounds`、`particle`、`blacklistViewControllers`。

两份样包粒子配置：
- Christmas Night：`type=snow`、density 1.0、speed 1.0、opacity 0.85。
- New Year 2027：`type=confetti`、density 1.0、speed 1.0、opacity 0.85。

## 3. colors.json 真实字段

两个主题都采用以下四个分组：`global`、`navbar`、`tabbar`、`bubble`。动态色值数组顺序是 **[浅色, 深色]**。

圣诞包的真实结构：

```json
{
  "$schema_note": "Christmas Night dual-mode palette ([light, dark])",
  "global": {
    "accent": ["#D32F2F", "#E54848"],
    "secondaryAccent": ["#2E7D32", "#43A047"],
    "gold": ["#D4AF37", "#F2D16B"],
    "background": ["#F5F9FD", "#0C182B"],
    "surface": ["#FFFFFF", "#152338"],
    "text_primary": ["#1A222C", "#F4F7FA"],
    "text_secondary": ["#5F6E7D", "#A9B8C8"]
  },
  "navbar": {
    "icon": ["#2E7D32", "#F2D16B"],
    "title": ["#1B2632", "#F8FAFC"]
  },
  "tabbar": {
    "icon_selected": ["#D32F2F", "#EF5350"],
    "icon_normal": ["#2E7D32", "#88C999"],
    "badge_background": ["#D32F2F", "#D32F2F"],
    "badge_text": "#FFFFFF"
  },
  "bubble": {
    "me_text": ["#FFFFFF", "#FFFFFF"],
    "me_link": ["#FFF1C1", "#FFF1C1"],
    "other_text": ["#1C1E21", "#F5F7FA"]
  }
}
```

不要使用早期泛化示例中的 `light.primary` 或 `dark.primary`，它们并非样包的真实键。

## 4. 图片规格（两个 ZIP 实测）

| 素材 | 数量 | 尺寸 | PNG 模式 |
|---|---:|---:|---|
| 6 组页面背景（浅/深） | 12 | 1179×2556 | RGB |
| 启动图 `launch_logo@3x.png` | 1 | 1179×2556 | RGB |
| 聊天气泡 | 8 | 240×180 | RGBA |
| 封面 `cover.png` | 1 | 按主题原图 | PNG |
| 功能图标 | 129 | 按各图标原图 | PNG/RGBA |

8 个气泡文件名：
1. `bubble_me@3x.png`
2. `bubble_me_dark@3x.png`
3. `bubble_me_hl@3x.png`
4. `bubble_me_hl_dark@3x.png`
5. `bubble_other@3x.png`
6. `bubble_other_dark@3x.png`
7. `bubble_other_hl@3x.png`
8. `bubble_other_hl_dark@3x.png`

两包 `bubble.capInsets` 实测均为 `[18, 22, 18, 22]`。

## 5. icon 目录与映射表

两个真实样包均包含 **129 个同名语义图标**，覆盖原生界面和 ZolaRK 专属功能，例如：

```text
tab_chat@3x.png
tab_chat_active@3x.png
tab_contacts@3x.png
chat_header_call@3x.png
attach_camera@3x.png
msg_action_copy@3x.png
zolark_ai_reply@3x.png
zolark_chat_lock@3x.png
zolark_chat_lock_active@3x.png
```

全量文件名可查看 `templates/christmas/ICON_FILES.txt` 和 `templates/newyear_2027/ICON_FILES.txt`。

**映射表状态：** 已只读检查私有仓库 `FadedRK/ZolaRK-src` 的 `main` 分支（当前仅发现该分支）、递归文件树和代码搜索；未发现 `zalo_alias_map.json`，仓库根目录也没有 JSON 文件。因此没有把猜测内容写成映射表。图标文件数 129/129 不等于 alias mapping 覆盖率 100%。

## 6. 打包安全规则

- ZIP 根目录必须直接包含 `config.json`、`colors.json`、`cover.png`、`images/`、`icon/`。
- 不要额外套一层主题文件夹。
- 路径分隔符使用正斜杠 `/`。
- 不允许绝对路径、`..`、反斜杠、符号链接。
- 不要包含 `__MACOSX/`、`.DS_Store`。
- 两个真实 ZIP 都是 153 个条目：3 个根文件 + 21 张 images + 129 张 icon。

## 7. 校验与打包

安装依赖：`python -m pip install Pillow`

```bash
python tools/validate_theme.py dist/ZTE_Christmas_Theme.zip
python tools/validate_theme.py dist/ZTE_NewYear2027_Theme.zip
python tools/pack_theme.py templates/christmas --output dist/MyChristmasTheme.zip
python tools/pack_theme.py templates/newyear_2027 --output dist/MyNewYear2027Theme.zip
```

当 `spec/zalo_alias_map.json` 存在时，校验器会计算 alias 到图标文件的覆盖；缺失时会明确输出未核验，不会伪报覆盖率。

## 8. AI 制作提示词

```text
请以本仓库 templates/christmas/ 或 templates/newyear_2027/ 中的真实主题为基础制作主题。
严格保留真实的 config.json 字段、colors.json 的 global/navbar/tabbar/bubble 分组、
images/ 的 21 个准确文件名、气泡尺寸和 icon/ 的文件名。
不要猜测缺失的 alias map。修改后先运行 validate_theme.py，再用 pack_theme.py 打包。
生成预览图，并报告背景、气泡和图标文件数量；映射表缺失时必须标注 alias 覆盖率未核验。
```
