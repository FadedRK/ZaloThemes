# ZaloThemes

ZolaRK Global Theme Engine (ZTE) 的主题规范、真实参考配置与社区工具仓库。它与 ZolaRK 代码仓库分离，专注于主题包制作、校验和分享。

## 主题发布

成品主题 \`.zip\` 将统一发布在本仓库的 **[GitHub Releases](https://github.com/FadedRK/ZaloThemes/releases)**，并在 Release 说明中附带预览图、版本要求和校验结果。

当前仓库优先提供：

- 基于真实主题包整理的 DIY 规范文档；
- Christmas Night 与 New Year 2027 的真实 \`config.json\` / \`colors.json\` 参考配置；
- 两份样包逐项比对生成的 \`spec/theme_file_manifest.json\`；
- 根据 manifest 校验文件名、图片尺寸及 ZIP 根目录的工具；
- 自动打包工具和社区投稿规范。

## 真实样包

本仓库的文件规范由以下两份主题包提取并相互验证：

| 主题 | 主题 ID | 粒子效果 | 参考配置 |
|---|---|---|---|
| Christmas Night / 圣诞夜 | \`ZTE_Christmas_Night\` | \`snow\` | \`templates/christmas/\` |
| New Year 2027 / 2027 元旦 | \`ZTE_NewYear_2027\` | \`confetti\` | \`templates/newyear_2027/\` |

两份样包的包内文件清单完全一致：3 个根文件、21 张 \`images/\` PNG、129 张 \`icon/\` PNG，共 153 个文件条目。所有 150 张 PNG 的文件名、尺寸、颜色模式和格式一致。

## 真实文件规范

查看 [主题文件清单 manifest](spec/theme_file_manifest.json)。它记录包内实际文件名和逐图尺寸，不推测 Zalo 原生内部图标别名。图标 alias 映射表是另一份独立资料，不包含在这个 manifest 中。

## DIY、校验与打包

完整说明见 [DIY 开发指南](docs/DIY_GUIDE.md)。本地使用需要 Python 3 和 Pillow：

\`\`\`bash
python -m pip install Pillow
python tools/validate_theme.py path/to/theme-folder
python tools/validate_theme.py path/to/theme.zip
python tools/pack_theme.py path/to/theme-folder --output dist/MyTheme.zip
\`\`\`

校验器默认读取 \`spec/theme_file_manifest.json\`，逐项核对 manifest 中的路径、文件名、尺寸、颜色模式和 PNG 格式，同时检查漏文件、多余文件、JSON 结构和 ZIP 安全路径。

## 图标 alias 映射说明

\`theme_file_manifest.json\` 仅记录两个真实包中的文件名和素材规格，不代表 Zalo 原生内部资源映射。权威 \`zalo_alias_map.json\` 尚未从私有源码仓库中找到；在获得原始文件之前，不报告 alias 覆盖率，也不猜测映射关系。

## 社区投稿

欢迎提交原创主题或允许再分发的素材。请附主题名称、作者署名、预览图、目标 ZolaRK 版本及 \`validate_theme.py\` 校验结果。成品 ZIP 经校验后通过 GitHub Releases 发布。
