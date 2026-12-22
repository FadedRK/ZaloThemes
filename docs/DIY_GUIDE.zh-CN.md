[English](DIY_GUIDE.en.md) | [Tiếng Việt](DIY_GUIDE.vi.md) | **简体中文**

# ZolaRK 全局主题 DIY 开发指南

本指南适用于集成了 Global Theme Engine 的 ZolaRK 版本。制作主题时，请以 Manifest 中的文件名和图片规格为准。

## 1. 主题目录结构

ZIP 解压根目录必须包含三个根文件和两个素材目录：

~~~text
Theme/
├── config.json
├── colors.json
├── cover.png
├── images/       # 21 张 PNG
└── icon/         # 129 张 PNG
~~~

images/ 中的 21 张图片包括：

- 启动图：launch_logo@3x.png。
- 6 个页面各自的浅色、深色背景：home、contacts、discover、timeline、me、chat，共 12 张。
- 8 张聊天气泡：bubble_me、bubble_me_dark、bubble_me_hl、bubble_me_hl_dark、bubble_other、bubble_other_dark、bubble_other_hl、bubble_other_hl_dark，文件名均带 @3x.png 后缀。

完整的 153 项文件清单（3 个根文件、21 张 images 图片、129 张 icon 图标）以及每张图片的尺寸，见 [theme_file_manifest.json](../spec/theme_file_manifest.json)。

## 2. config.json

请保持字段名和嵌套结构一致。参考配置使用的粒子类型包括 snow 和 confetti；设置为 none 则关闭效果。

~~~json
{
  "themeId": "MyTheme",
  "name": "My Theme",
  "name_zh": "我的主题",
  "name_vi": "Chủ đề của tôi",
  "author": "YourName",
  "version": "1.0.0",
  "appearance": "auto",
  "description": "A short theme description.",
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
~~~

## 3. colors.json

颜色值可以是单个十六进制字符串，也可以是两个值的数组，顺序为 [浅色, 深色]。请保留 global、navbar、tabbar、bubble 四个分组。

~~~json
{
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
~~~

## 4. 图片素材规格

| 素材 | 数量 | 参考规格 |
|---|---:|---|
| 页面背景 | 12 | 1179×2556，RGB PNG |
| 启动图 | 1 | 1179×2556，RGB PNG |
| 聊天气泡 | 8 | 240×180，RGBA PNG |
| 封面图 | 1 | 600×780，RGB PNG |
| 功能图标 | 129 | 按 Manifest 中每个文件的独立尺寸 |

页面背景中间区域尽量保持干净，避免影响文字阅读。气泡需保留透明背景、圆角和尾部。全部气泡及图标的准确文件名均记录在 Manifest 中。

## 5. 手动 DIY 制作流程

1. 创建主题目录，将 config.json、colors.json、images/ 和 icon/ 直接放在根目录。
2. 根据 Manifest 使用准确的文件名。只替换需要修改的素材，保留所有必需文件。
3. 修改主题信息、配色、气泡文字颜色、capInsets 和粒子效果。
4. 运行校验工具，根据提示修复缺失文件、多余文件或尺寸不正确的素材。
5. 将主题目录按扁平根目录结构打包成 ZIP。

<a id="ai-theme-generation"></a>
## 6. 使用 AI 生成主题

把原始图片素材、主题目录和 Manifest 提供给编程 AI，并使用以下提示词：

~~~text
Create a ZolaRK Global Theme Engine theme using the supplied assets and
spec/theme_file_manifest.json as the exact source of truth.

Preserve every required path and filename. Do not invent, rename, or omit
assets. Generate or adapt config.json and colors.json using the documented
field names. Prepare light/dark backgrounds, all eight bubbles, and all icons.

Run tools/validate_theme.py on the finished folder. Fix every reported issue,
then run tools/pack_theme.py to create a flat-root ZIP. Show a preview sheet
and summarize the validation result.
~~~

## 7. 校验、打包与导入

安装依赖：

~~~bash
python -m pip install Pillow
~~~

校验主题目录：

~~~bash
python tools/validate_theme.py path/to/theme-folder
~~~

打包 ZIP：

~~~bash
python tools/pack_theme.py path/to/theme-folder --output dist/MyTheme.zip
~~~

然后在 ZolaRK 中打开 **设置 → 主题与美化 → 导入主题**，选择刚刚生成的 ZIP。

## 8. ZIP 打包规则

- config.json、colors.json、cover.png、images/ 和 icon/ 必须直接位于 ZIP 根目录。
- 压缩包路径统一使用正斜杠。
- 不要额外套一层外层文件夹；不要包含 __MACOSX、.DS_Store、绝对路径、上级目录路径或符号链接。
- 校验工具会根据 Manifest 检查具体文件名和图片规格。