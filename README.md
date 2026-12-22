**English** | [Tiếng Việt](README.vi.md) | [简体中文](README.zh-CN.md)

# ZolaRK Global Theme DIY

## 1. About

ZaloThemes is a creator-focused guide and toolkit for building themes for the ZolaRK Global Theme Engine. This repository provides tutorials, specification references, and local validation/packaging tools only; it does not publish any ready-made theme packs.

## 2. Two ways to create a theme

- **Manual DIY:** follow the [English DIY guide](docs/DIY_GUIDE.en.md).
- **AI-assisted generation:** use the [AI theme generation prompt](docs/DIY_GUIDE.en.md#ai-assisted-theme-generation) with your image assets and theme folder.

## 3. Repository contents

| Path | Purpose |
|---|---|
| docs/ | DIY tutorials in English, Vietnamese, and Simplified Chinese |
| spec/theme_file_manifest.json | Standard file-name and image-dimension manifest (153 entries: 3 root files, 21 images, 129 icons) |
| templates/ | Reference config.json and colors.json examples |
| tools/ | Local theme validation and ZIP packaging scripts |

## 4. Validate and package

Requires Python 3 and Pillow:

~~~bash
python -m pip install Pillow
python tools/validate_theme.py path/to/theme-folder
python tools/pack_theme.py path/to/theme-folder --output dist/MyTheme.zip
~~~

The validator checks the exact paths and image specifications in the manifest.

## 5. Import into ZolaRK

1. Run the packaging command to create your theme ZIP.
2. In ZolaRK, open **Settings → Themes & Appearance → Import Theme** and select the ZIP.