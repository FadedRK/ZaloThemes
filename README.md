**English** | [Tiếng Việt](README.vi.md) | [简体中文](README.zh-CN.md)

# ZaloThemes — ZolaRK Global Theme DIY

## 1. About

**ZaloThemes** is the official DIY tutorial, specification, and local toolkit repository for creating global themes for the **ZolaRK Global Theme Engine** (Light & Dark dual mode, full-color icon rendering, custom chat bubbles, launch splash, and particle effects).

This repository provides guides, machine-readable specs, minimal config templates, and local validation/packaging scripts only — it does **not** host ready-made theme `.zip` downloads.

## 2. Two ways to build a theme

- **Manual lightweight or full DIY:** follow the [English DIY Guide](docs/DIY_GUIDE.en.md) and browse [Asset Quick Reference](spec/ASSET_REFERENCE.md).
- **AI-assisted generation (Procedural or Custom Posters/Game Assets):** copy the ready-to-use prompts in [AI Theme Generation](docs/DIY_GUIDE.en.md#ai-theme-generation).

## 3. Repository layout

| Path | Purpose |
| --- | --- |
| [docs/](docs/DIY_GUIDE.md) | DIY tutorials in English, Tiếng Việt, and 简体中文 |
| [spec/ASSET_REFERENCE.md](spec/ASSET_REFERENCE.md) | Grouped quick-reference table for backgrounds, bubbles, icons, and contrast rules |
| [spec/theme_file_manifest.json](spec/theme_file_manifest.json) | Canonical package manifest (153 core files + optional extended assets) |
| [spec/zalo_alias_map.json](spec/zalo_alias_map.json) | Mapping between canonical ZolaRK theme tokens and native Zalo resource aliases |
| `templates/` | Minimal `config.json` & `colors.json` reference examples (`christmas`, `newyear_2027`) |
| `tools/` | Cross-platform validator (`validate_theme.py`) and flat-root ZIP packager (`pack_theme.py`) |

## 4. Validate and package locally

Requires Python 3 and Pillow:

```bash
python -m pip install Pillow

# Lightweight or partial theme check (prints coverage without blocking)
python tools/validate_theme.py path/to/theme-folder

# Strict 100% full-coverage check (for complete themes & AI workflows)
python tools/validate_theme.py path/to/theme-folder --strict

# Package into a flat-root ZIP ready for ZolaRK
python tools/pack_theme.py path/to/theme-folder --output dist/MyTheme.zip
```

## 5. Import into ZolaRK

1. Transfer the generated `.zip` file to your iPhone / iPad (Files, AirDrop, or iCloud Drive).
2. In Zalo, open **ZolaRK Settings → Appearance & Themes → Global Themes → Import Theme** and select the `.zip`.
