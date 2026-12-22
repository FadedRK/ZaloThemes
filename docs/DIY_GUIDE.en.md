**English** | [Tiếng Việt](DIY_GUIDE.vi.md) | [简体中文](DIY_GUIDE.zh-CN.md)

# ZolaRK Global Theme DIY Guide

This guide is for creating themes for ZolaRK builds that include the Global Theme Engine. Use the manifest as the exact file-name and image-spec reference while preparing your theme folder.

## 1. Theme folder structure

The ZIP root must contain these three files and two asset directories:

~~~text
Theme/
├── config.json
├── colors.json
├── cover.png
├── images/       # 21 PNG files
└── icon/         # 129 PNG files
~~~

The 21 files in images/ are:

- Launch image: launch_logo@3x.png.
- Six page backgrounds in light and dark variants: home, contacts, discover, timeline, me, and chat (12 files total).
- Eight chat bubbles: bubble_me, bubble_me_dark, bubble_me_hl, bubble_me_hl_dark, bubble_other, bubble_other_dark, bubble_other_hl, bubble_other_hl_dark (all with the @3x.png suffix).

The complete 153-entry list (3 root files, 21 images, 129 icons) and per-image specifications are in [theme_file_manifest.json](../spec/theme_file_manifest.json).

## 2. config.json

Use the field names and nesting shown below. The reference configs use snow and confetti particle types; none disables the effect.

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

Color values can be a single hex string or a two-value array in [light, dark] order. Keep the four groups global, navbar, tabbar, and bubble.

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

## 4. Image preparation

| Asset | Quantity | Reference specification |
|---|---:|---|
| Page backgrounds | 12 | 1179×2556, RGB PNG |
| Launch image | 1 | 1179×2556, RGB PNG |
| Chat bubbles | 8 | 240×180, RGBA PNG |
| Cover | 1 | 600×780, RGB PNG |
| Icons | 129 | Use each file's dimensions in the manifest |

Keep the central area of page backgrounds uncluttered so messages remain readable. Preserve transparency and bubble edges. The exact bubble filenames and all icon filenames are listed in the manifest.

## 5. Manual DIY workflow

1. Create a theme folder with config.json, colors.json, images/, and icon/ at its root.
2. Use the manifest to copy the exact file names. Replace only the artwork you want to customize; keep every required file in place.
3. Edit theme metadata, colors, bubble text colors, capInsets, and particle settings.
4. Run the validator and fix every missing, extra, or incorrectly sized asset it reports.
5. Package the folder as a flat-root ZIP.

<a id="ai-assisted-theme-generation"></a>
## 6. AI-assisted theme generation

Give your coding assistant your source images, a working theme folder, and the manifest. Use this prompt:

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

## 7. Validate, package, and import

Install the dependency:

~~~bash
python -m pip install Pillow
~~~

Validate your folder:

~~~bash
python tools/validate_theme.py path/to/theme-folder
~~~

Create the ZIP:

~~~bash
python tools/pack_theme.py path/to/theme-folder --output dist/MyTheme.zip
~~~

Then open **ZolaRK Settings → Themes & Appearance → Import Theme** and select the ZIP.

## 8. ZIP packaging rules

- Keep config.json, colors.json, cover.png, images/, and icon/ directly at the ZIP root.
- Use forward slashes in archive paths.
- Do not include an extra enclosing theme folder, __MACOSX, .DS_Store, absolute paths, parent-directory paths, or symbolic links.
- The validator checks exact filenames and image specifications from the manifest.