**English** | [Tiếng Việt](DIY_GUIDE.vi.md) | [简体中文](DIY_GUIDE.zh-CN.md)

# ZolaRK Global Theme DIY Guide

Build custom Light & Dark themes for the **ZolaRK Global Theme Engine**. Browse [Asset Quick Reference](../spec/ASSET_REFERENCE.md) for grouped filenames, or use [theme_file_manifest.json](../spec/theme_file_manifest.json) and [zalo_alias_map.json](../spec/zalo_alias_map.json) as machine-readable references.

---

## 1. Engine Capabilities & Rules

- **Priority order**: `Per-slot Custom Chat Background / Bubble` > `Active Global Theme Pack` > `Native Zalo`.
- **Lightweight or full themes**: You only need `config.json` (plus `colors.json` if overriding colors) at the ZIP root. Any omitted wallpaper, bubble, or icon safely falls back to native Zalo.
- **Full-color icon rendering**: All themed icons are automatically locked to `AlwaysOriginal` with anti-tinting guards, so colorful game gear, stickers, or painted art keep their original colors instead of turning into monochrome blocks.
- **Light & Dark auto-switching**: Append `_dark` before `@3x` (e.g., `images/chat_bg_dark@3x.jpg`). Page backgrounds and icons fall back to the light file when `_dark` is absent; **chat bubbles require an explicit `_dark` file** in Dark Mode.
- **Supported formats & size cap**: `.png`, `.jpg` / `.jpeg`, and `.pdf` (`@3x` recommended). Use `.jpg` for HD photographic backgrounds to stay comfortably under the **64 MB uncompressed ZIP limit**, and transparent **RGBA `.png`** for bubbles and icons.

---

## 2. Folder Structure (Flat ZIP Root)

```text
MyTheme/
├── config.json         # Required metadata, bubble capInsets & particle config
├── colors.json         # Recommended [light, dark] palette
├── cover.png           # Recommended 600×780 preview card (PNG or JPG)
├── images/             # Optional launch splash, Light/Dark backgrounds & 8 chat bubbles
└── icon/               # Optional subset or full 129 RGBA PNG icons
```

> Do **not** include `tabbar_bg` or `navbar_bg` so ZolaRK's Liquid Glass bottom bar and transparent navigation bar stay intact.

---

## 3. `config.json` & `colors.json`

### `config.json`

Supported `particle.type` values: `"none"`, `"snow"`, `"confetti"` (`density`: `0.2–2.0`, `speed`: `0.3–2.0`, `opacity`: `0.15–1.0`).

```json
{
  "themeId": "MyCustomTheme",
  "name": "My Theme",
  "name_zh": "我的主题",
  "name_vi": "Chủ đề của tôi",
  "author": "YourName",
  "version": "1.0.0",
  "appearance": "auto",
  "description": "Dual-mode global theme for ZolaRK.",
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

- Set `"useGlobalFallback": true` in lightweight themes if you only supply `images/chat_bg@3x.jpg` (or `home_bg`) and want other tabs to reuse it automatically.

### `colors.json`

Every value accepts either a single hex string (`"#FFFFFF"`) or a `[light, dark]` pair:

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

## 4. Asset Specifications & Bubble Contrast Rules

| Asset | Core Count | Recommended Spec | Notes |
| --- | ---: | --- | --- |
| Cover (`cover.png`) | 1 | `600×780`, PNG/JPG | Card thumbnail in Theme Manager |
| Launch (`images/launch_logo@3x.*`) | 1 | `1179×2556`, PNG/JPG | Full-bleed splash screen |
| Page Backgrounds (`images/*_bg@3x.*`) | 12 *(+4 opt.)* | `1179×2556`, PNG/JPG | 6 core pages (`home`, `contacts`, `discover`, `timeline`, `me`, `chat`) × Light/Dark; optional `settings_bg` & `profile_header_bg` (`1179×720`) |
| Chat Bubbles (`images/bubble_*@3x.png`) | 8 | `240×180` or `198×144`, RGBA PNG | `bubble_me` / `bubble_other` × Normal/`_hl` × Light/`_dark` |
| Icons (`icon/*@3x.png`) | 129 *(+1 opt.)* | `48` / `72` / `84` / `96` / `144` px RGBA PNG | Full-color supported; see [ASSET_REFERENCE.md](../spec/ASSET_REFERENCE.md) |

### Readability & Bubble Luminance Guards

- **Backgrounds**: Keep the middle reading band soft (Light mode target luminance `~0.76–0.85` for black text; Dark mode `~0.14–0.24` for white text).
- **Bubbles**: ZolaRK measures the center `40%×40%` perceived luminance (`0.0–1.0`) and skips unreadable bubbles:
  - `bubble_other` (Light): **must be `>= 0.45`** (recommended `>= 0.56`, paired with dark text).
  - `bubble_other_dark` (Dark): **must be `< 0.58`** (recommended `< 0.45`, paired with white text).
  - `bubble_me_dark` (Dark): **must be `< 0.68`** (recommended `< 0.56`, paired with white text).

---

## 5. Manual Lightweight DIY Workflow

1. Copy `config.json` and `colors.json` from `templates/christmas/` or `templates/newyear_2027/` into a new folder `MyTheme/`.
2. Update `themeId`, `name`, `name_zh`, `name_vi`, `author`, and `particle.type`.
3. Drop only the assets you want to customize (for example `images/chat_bg@3x.jpg`, `images/chat_bg_dark@3x.jpg`, and the 10 bottom tab icons `icon/tab_*@3x.png` from [ASSET_REFERENCE.md](../spec/ASSET_REFERENCE.md)).
4. Validate (default mode checks structure & quality without requiring all 129 icons):
   ```bash
   python tools/validate_theme.py MyTheme
   ```
5. Package into a flat-root ZIP:
   ```bash
   python tools/pack_theme.py MyTheme --output dist/MyTheme.zip
   ```

---

<a id="ai-theme-generation"></a>
## 6. AI-Assisted Theme Generation

### Prompt A — Procedural Theme (Code-Drawn via Python/Pillow)

```text
Create a complete dual-mode (Light & Dark) ZolaRK Global Theme Engine pack for the theme "<YOUR THEME CONCEPT, e.g. Cyber Neon / Sakura Spring>".

Rules:
1. Follow spec/theme_file_manifest.json and spec/zalo_alias_map.json strictly (153 core files: config.json, colors.json, cover.png, launch_logo, 6 Light + 6 Dark page backgrounds, 8 RGBA 9-slice bubbles, and all 129 RGBA icons).
2. Keep Light backgrounds soft in the middle band (luminance 0.76–0.85 for dark text) and Dark backgrounds rich but readable (luminance 0.14–0.24 for white text).
3. Render bubbles and icons at 3x–4x supersampling then LANCZOS downscale. Ensure bubble center luminance passes engine guards (bubble_other Light >= 0.56, bubble_other_dark < 0.45, bubble_me Dark < 0.56). Give *_active tab/lock icons a clear luminous highlight.
4. Set particle.type to "snow", "confetti", or "none" only. Do not include tabbar_bg or navbar_bg.
5. Run `python tools/validate_theme.py <theme_dir> --strict`, fix every error, then run `python tools/pack_theme.py <theme_dir> --strict --output dist/<ThemeName>.zip`. Generate a preview contact sheet and report validation results.
```

### Prompt B — Custom Posters & Game / Artwork Asset Pack

```text
Build a 100%-coverage dual-mode ZolaRK Global Theme Engine pack using my supplied HD posters/wallpapers and PNG item/equipment/character icons.

Rules:
1. Never draw geometric placeholder shapes or letter tiles — every background must use my supplied posters, and all 129 icons in spec/theme_file_manifest.json + spec/zalo_alias_map.json must use real supplied PNG artwork.
2. Smart-crop posters to 1179×2556 (.jpg quality 88 to stay well under the 64 MB limit): keep launch_logo sharp; add a smooth mid-band frost veil for Light pages (center luminance 0.78–0.85) and a dark vignette for Dark pages (center luminance 0.15–0.22).
3. Frame all icons in full original color (ZolaRK protects AlwaysOriginal rendering) with crisp contrast on both Light & Dark backgrounds, and add a glowing active frame/badge to all *_active icons.
4. Create 8 matching RGBA HUD chat bubbles (capInsets [18, 22, 18, 22]) that strictly pass the engine luminance guards.
5. Run `python tools/validate_theme.py <theme_dir> --strict` and `python tools/pack_theme.py <theme_dir> --strict --output dist/<ThemeName>.zip`, and output a visual QA preview sheet showing Light/Dark backgrounds with simulated text, bubbles, and the full icon grid.
```

---

## 7. Validate, Package & Import

```bash
python -m pip install Pillow

# Default mode (supports lightweight & full themes)
python tools/validate_theme.py path/to/MyTheme

# Strict mode (requires 100% of the 153 core manifest files)
python tools/validate_theme.py path/to/MyTheme --strict

# Build flat-root ZIP (add --strict for full-coverage enforcement)
python tools/pack_theme.py path/to/MyTheme --output dist/MyTheme.zip
```

**ZIP packaging rules**:
- `config.json`, `colors.json`, `cover.png`, `images/`, and `icon/` must sit directly at the ZIP root (no outer wrapper folder).
- Use forward slashes `/`; exclude `__MACOSX`, `.DS_Store`, `Thumbs.db`, symlinks, and `..` paths; keep uncompressed total under **64 MB**.
- Import on iOS via **ZolaRK Settings → Appearance & Themes → Global Themes → Import Theme**.
