[English](README.md) | [Tiếng Việt](README.vi.md) | **简体中文**

# ZolaRK 全局主题 DIY

## 1. 简介

ZaloThemes 是面向 ZolaRK 全局主题引擎创作者的教程与工具库。本仓库只提供教程、规范参考与本地校验/打包工具，不发布任何成品主题包。

## 2. 两种制作方式

- **手动 DIY：** 阅读[简体中文 DIY 指南](docs/DIY_GUIDE.zh-CN.md)。
- **AI 一键生成：** 使用教程中的 [AI 主题生成提示词](docs/DIY_GUIDE.zh-CN.md#ai-theme-generation)，配合自己的图片素材和主题目录。

## 3. 仓库目录

| 路径 | 用途 |
|---|---|
| docs/ | 英文、越南语、简体中文三语 DIY 教程 |
| spec/theme_file_manifest.json | 标准文件名与图片尺寸清单（共 153 项：3 个根文件、21 张图片、129 个图标） |
| templates/ | config.json 和 colors.json 参考配置 |
| tools/ | 本地主题校验与 ZIP 打包工具 |

## 4. 本地校验与打包

需要 Python 3 和 Pillow：

~~~bash
python -m pip install Pillow
python tools/validate_theme.py path/to/theme-folder
python tools/pack_theme.py path/to/theme-folder --output dist/MyTheme.zip
~~~

校验器会根据 Manifest 检查具体路径、文件名和图片规格。

## 5. 导入 ZolaRK

1. 运行打包命令，生成主题 ZIP。
2. 在 ZolaRK 中打开 **设置 → 主题与美化 → 导入主题**，选择刚生成的 ZIP。