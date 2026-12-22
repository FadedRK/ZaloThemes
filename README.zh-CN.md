[English](README.md) | [Tiếng Việt](README.vi.md) | **简体中文**

# ZaloThemes — ZolaRK 全局主题 DIY 指南与工具库

## 1. 简介

**ZaloThemes** 是面向 **ZolaRK 全局主题引擎** 创作者的开源 DIY 教程、权威规范与本地工具库（支持浅色/深色双模式、全彩图标原色渲染、9-Slice 聊天气泡、启动图与全屏粒子特效）。

本仓库仅提供制作教程、资产规范、精简配置示例和本地校验/打包脚本，**不发布**任何成品主题 `.zip` 下载。

## 2. 两种制作方式

- **手动 DIY（轻量换皮或全量定制）：** 阅读 [简体中文 DIY 指南](docs/DIY_GUIDE.zh-CN.md) 与 [分组素材速查表](spec/ASSET_REFERENCE.md)。
- **AI 一键生成（纯代码绘制 / 自备海报与游戏装备素材打包）：** 直接复制 [使用 AI 生成主题](docs/DIY_GUIDE.zh-CN.md#ai-theme-generation) 中的两套提示词模板。

## 3. 仓库目录

| 路径 | 用途 |
| --- | --- |
| [docs/](docs/DIY_GUIDE.md) | 英文、越南语、简体中文三语 DIY 指南 |
| [spec/ASSET_REFERENCE.md](spec/ASSET_REFERENCE.md) | 按页面与功能分组的素材文件名、尺寸与亮度规范速查表 |
| [spec/theme_file_manifest.json](spec/theme_file_manifest.json) | 标准包结构清单（153 项核心文件 + 可选扩展资产） |
| [spec/zalo_alias_map.json](spec/zalo_alias_map.json) | ZolaRK 标准文件名与 Zalo 原生资源别名映射表 |
| `templates/` | 精简 `config.json` 与 `colors.json` 示例配置（`christmas`、`newyear_2027`） |
| `tools/` | 跨平台主题校验脚本（`validate_theme.py`）与扁平根目录 ZIP 打包脚本（`pack_theme.py`） |

## 4. 本地校验与打包

需要 Python 3 与 Pillow：

```bash
python -m pip install Pillow

# 轻量/局部换皮校验（检查结构与已提供图片，打印图标覆盖率而不阻断）
python tools/validate_theme.py path/to/theme-folder

# 全量严格校验（强制要求 100% 核心素材覆盖，适用于完整主题与 AI 生成）
python tools/validate_theme.py path/to/theme-folder --strict

# 打包为扁平根目录 ZIP（可直接导入 ZolaRK）
python tools/pack_theme.py path/to/theme-folder --output dist/MyTheme.zip
```

## 5. 导入 ZolaRK

1. 将生成的 `.zip` 传输到 iPhone / iPad（文件 App、隔空投送或 iCloud 云盘）。
2. 在 Zalo 中打开 **ZolaRK 设置 → 外观与主题美化 → 全局主题 → 导入主题**，选择该 `.zip` 即可生效。
