# ZaloThemes DIY Guide (English)

This guide is based on two real packs: Christmas Night and New Year 2027. Each pack uses a flat ZIP root with config.json, colors.json, cover.png, images/, and icon/.

Verified inventory per pack: 153 ZIP entries; 21 images (12 light/dark page backgrounds, one launch image, eight chat bubbles); 129 icon PNGs. Background and launch dimensions are 1179×2556 RGB. Bubble dimensions are 240×180 RGBA. Bubble capInsets is [18,22,18,22].

config.json uses themeId, name, name_zh, name_vi, author, version, appearance, description, bubble, pageBackgrounds, particle, and blacklistViewControllers. colors.json uses global, navbar, tabbar, and bubble groups. Color arrays are [light,dark]. Christmas uses snow; New Year 2027 uses confetti.

See the Chinese [full DIY guide](../../DIY_GUIDE.md) for exact filenames and JSON examples. The authoritative zalo_alias_map.json was not found in the inspected private source repository, so alias coverage is not verified. Do not infer or fabricate that mapping.
