# ZolaRK 全局主题 DIY 指南 / Global Theme DIY Guide

> **重要：实现状态说明（2026-12-22）**
>
> 当前公开的 `FadedRK/ZolaCN` README 与 `dylib/ZolaTheme.m` 可确认的能力是：单独设置己方聊天气泡、对方聊天气泡、聊天背景，以及顶栏/底栏透明开关。当前检查未找到 `config.json`、`colors.json`、全局六页面背景、全量图标别名表、粒子引擎或 ZIP 全局主题导入器的源码依据。
>
> 因此，本指南分为**当前已验证能力**和**拟议的全局主题包格式**。拟议格式只有在对应 ZolaRK 构建版本实现并发布 ZIP 导入器后才可导入生效。不要向用户承诺现有版本支持这些功能。

## 1. Current verified feature set

The current public implementation in `dylib/ZolaTheme.m` indicates:

- My Bubble: user-side chat bubble image.
- Other Bubble: other-party chat bubble image.
- Chat Background: individual chat background image.
- Global Background switch: controls the existing chat-background setting.
- Transparent Top Bar and Transparent Bottom Bar switches.

The current implementation stores these image paths under the app's Library directory at `ZolaCN/Theme`. It imports images individually through Photos or Files. This is not equivalent to importing a full ZIP theme.

## 2. Proposed repository structure

The planned community package layout is:

```text
MyTheme/
├── config.json                 # proposed metadata; requires ZIP importer
├── colors.json                 # proposed colors; requires color loader
├── cover.png                   # repository gallery cover
├── README.txt                  # optional author notes
├── images/
│   ├── launch_logo@3x.png      # proposed; loader not verified
│   ├── home_bg.png             # proposed; loader not verified
│   ├── home_bg_dark.png
│   ├── contacts_bg.png
│   ├── contacts_bg_dark.png
│   ├── discover_bg.png
│   ├── discover_bg_dark.png
│   ├── timeline_bg.png
│   ├── timeline_bg_dark.png
│   ├── me_bg.png
│   ├── me_bg_dark.png
│   ├── chat_bg.png
│   ├── chat_bg_dark.png
│   └── bubble_*.png            # exact filenames must come from a real template
└── icon/
    └── *.png                   # proposed; alias mapping not yet verified
```

This is a **proposed community convention**. The exact bubble filenames, icon aliases, color keys, capInsets, pixel sizes, and supported particle options must be copied from a real official template and verified against the runtime implementation. Do not infer them from generic examples.

## 3. Proposed config examples

The following are illustrative draft examples only. They are not guaranteed to be accepted by any currently released build.

### config.json (draft)

```json
{
  "name": "My Custom Theme",
  "author": "YourName",
  "version": "1.0.0",
  "useGlobalFallback": true,
  "particle": {
    "type": "none",
    "density": 1.0,
    "speed": 1.0,
    "opacity": 0.75
  }
}
```

### colors.json (draft)

```json
{
  "accent": "#D32F2F",
  "light": {
    "primary": "#D32F2F",
    "secondary": "#2E7D32"
  },
  "dark": {
    "primary": "#E6B84C",
    "secondary": "#66BB6A"
  }
}
```

Only JSON syntax is validated by the included tools unless a maintainer adds a real schema definition. Color key semantics must be validated in the target app.

## 4. Visual asset guidance

The following are design recommendations, not verified engine constraints:

| Asset | Suggested preparation | Notes |
|---|---|---|
| Cover | 600×400 or square PNG | For repository gallery display |
| Phone background | 1179×2556 PNG as a working target | Confirm actual display/cropping behavior on device |
| Bubble | Transparent RGBA PNG | Preserve corners and tail; test long and short messages |
| Icons | Transparent RGBA PNG | No canonical alias list is available yet |

For legibility, keep busy artwork away from the central text area. Test both light and dark appearances with real message content and accessibility text sizes.

## 5. Current manual workflow

For the currently verified feature set:

1. Prepare an image for your own chat bubble.
2. Prepare an image for the other party's chat bubble.
3. Prepare a chat background image.
4. Open ZolaCN theme settings in Zalo and import each image through the individual image picker.
5. Test both incoming and outgoing messages, long text, multiline text, photos, and dark/light appearances.
6. Use reset controls to return bubbles to the native style when needed.

## 6. Future ZIP package workflow

When a compatible global ZIP importer is released:

1. Use a real official template ZIP as the source of truth.
2. Preserve exact filenames, folder structure, JSON keys, and image sizing.
3. Replace only assets you intend to customize.
4. Keep the ZIP root flat: `config.json`, `images/`, and `icon/` must be at archive root.
5. Run `tools/validate_theme.py`.
6. Build with `tools/pack_theme.py`.
7. Install on a real supported device and verify every screen and asset.

Do not publish a pack as “tested” unless it was tested with a build that contains the corresponding importer.

## 7. AI generation prompt

```text
Inspect this repository before generating assets. Treat only the checked-in official
template and spec files as authoritative. Do not invent filenames, JSON keys, icon
aliases, or supported features.

Generate original theme artwork based on my supplied style brief. Keep the archive
root flat, preserve exact filenames, use transparent RGBA PNGs for bubbles/icons,
create a preview sheet, then run the repository validator and packer.

If the official template or alias map is missing, stop and report which files are
needed. Do not claim that a proposed ZIP can be imported by the current app build.
```

## 8. FAQ

**Can I import a global theme ZIP in the current public build?**  
The current public source checked for this guide does not establish a global ZIP importer. Use individual image imports for the verified bubble/background settings.

**Why is the alias map missing?**  
No `zalo_alias_map.json` was found in the tracked public ZolaCN file tree when this repository was prepared. Add the authoritative map when the maintainer publishes or supplies it.

**Are six page backgrounds and particle effects supported?**  
They are part of the proposed future package concept, not capabilities verified in the source examined for this guide.

**Why are exact bubble filenames not listed?**  
The current public source accepts individually selected images and persists them as `my_bubble.png`, `other_bubble.png`, and `chat_background.png` internally. It does not define the proposed packaged bubble asset naming convention.
