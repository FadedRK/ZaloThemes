# ZaloThemes

Community theme library for the **ZolaRK Global Theme Engine (ZTE)**.

This repository keeps downloadable theme packs, unpacked reference templates, previews, DIY documentation, and validation tools separate from the ZolaRK codebase.

## Theme gallery

| Theme | Package | Reference template | Particle |
|---|---|---|---|
| Christmas Night / 圣诞夜 | Binary upload pending | [templates/christmas](templates/christmas) | `snow` |
| New Year 2027 / 2027 元旦 | Binary upload pending | [templates/newyear_2027](templates/newyear_2027) | `confetti` |

The original ZIP archives and unpacked asset directories are included in the downloadable complete repository bundle supplied with this update. They still need to be uploaded as binary assets to GitHub's `dist/`, `templates/`, and `previews/` paths; the connected GitHub write interface available here accepts text files only.

## Quick import

For a ZolaRK build that integrates the global ZTE theme engine:

1. Download the theme ZIP after its binary upload is published under `dist/`.
2. Open **ZolaRK Settings → Themes & Appearance → Import Theme**.
3. Select the ZIP, then activate the imported theme.
4. Test light/dark appearance, page backgrounds, chat bubbles, icons, and particle effects.

## Verified package format

Both reference ZIPs contain 153 entries: three root files (`config.json`, `colors.json`, `cover.png`), 21 images (12 page backgrounds, one launch image, eight bubble assets), and 129 icon PNGs.

Measured assets:
- Page backgrounds and launch image: **1179×2556 RGB PNG**
- Eight bubble assets: **240×180 RGBA PNG**
- Both packs use `bubble.capInsets: [18, 22, 18, 22]`
- Christmas particle: `snow`; New Year 2027 particle: `confetti`

The exact JSON keys, filenames, and dimensions are documented in [docs/DIY_GUIDE.md](docs/DIY_GUIDE.md).

## Validate and package

Requires Python 3 and Pillow:

```bash
python -m pip install Pillow
python tools/validate_theme.py dist/ZTE_Christmas_Theme.zip
python tools/validate_theme.py dist/ZTE_NewYear2027_Theme.zip
python tools/pack_theme.py templates/christmas --output dist/MyChristmasTheme.zip
```

## Icon alias map

Each supplied theme contains 129 icon PNGs. The authoritative `spec/zalo_alias_map.json` was not present in the inspected private `FadedRK/ZolaRK-src` repository tree (only the `main` branch was found). The icon filenames are listed in `spec/christmas-icon-files.txt` and `spec/newyear_2027-icon-files.txt`, but these are **not** a substitute for alias-to-filename mapping. Alias coverage remains unverified until the actual map is supplied.

## Contributing

Community themes and remixes are welcome. Include author credit, a preview, the original ZIP, validation output, and the ZolaRK build used for testing. Only submit artwork you may legally redistribute.
