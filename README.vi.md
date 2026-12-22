[English](README.md) | **Tiếng Việt** | [简体中文](README.zh-CN.md)

# ZaloThemes — Hướng dẫn DIY chủ đề toàn cục cho ZolaRK

## 1. Giới thiệu

**ZaloThemes** là kho tài liệu hướng dẫn, bộ quy cách chuẩn và công cụ chạy trên máy cá nhân giúp bạn tự tạo chủ đề toàn cục cho **ZolaRK Global Theme Engine** (hỗ trợ song song chế độ Sáng/Tối, hiển thị icon màu nguyên bản, bong bóng chat 9-slice, ảnh khởi động và hiệu ứng hạt).

Kho này chỉ cung cấp hướng dẫn, quy cách chuẩn, cấu hình mẫu gọn nhẹ và script kiểm tra/đóng gói — **không** phát hành các gói theme `.zip` làm sẵn.

## 2. Hai cách tạo chủ đề

- **Tự làm thủ công (gọn nhẹ hoặc đầy đủ):** xem [Hướng dẫn DIY Tiếng Việt](docs/DIY_GUIDE.vi.md) và bảng tra cứu [Asset Quick Reference](spec/ASSET_REFERENCE.md).
- **Nhờ AI tạo nhanh (vẽ bằng code hoặc ghép poster & icon game có sẵn):** sao chép mẫu prompt tại mục [Tạo chủ đề bằng AI](docs/DIY_GUIDE.vi.md#ai-theme-generation).

## 3. Cấu trúc kho

| Đường dẫn | Mục đích |
| --- | --- |
| [docs/](docs/DIY_GUIDE.md) | Hướng dẫn DIY bằng English, Tiếng Việt và 简体中文 |
| [spec/ASSET_REFERENCE.md](spec/ASSET_REFERENCE.md) | Bảng tra cứu nhanh theo nhóm: ảnh nền, bong bóng, icon và quy tắc độ tương phản |
| [spec/theme_file_manifest.json](spec/theme_file_manifest.json) | Manifest chuẩn của gói theme (153 file cốt lõi + tài nguyên mở rộng tùy chọn) |
| [spec/zalo_alias_map.json](spec/zalo_alias_map.json) | Bảng ánh xạ tên chuẩn ZolaRK sang tên tài nguyên gốc của Zalo |
| `templates/` | Ví dụ `config.json` & `colors.json` gọn nhẹ (`christmas`, `newyear_2027`) |
| `tools/` | Công cụ kiểm tra (`validate_theme.py`) và đóng gói ZIP gốc phẳng (`pack_theme.py`) |

## 4. Kiểm tra và đóng gói trên máy tính

Yêu cầu Python 3 và Pillow:

```bash
python -m pip install Pillow

# Kiểm tra theme gọn nhẹ hoặc thay một phần (báo tỷ lệ phủ icon, không chặn đóng gói)
python tools/validate_theme.py path/to/theme-folder

# Kiểm tra nghiêm ngặt đủ 100% tài nguyên (dành cho theme đầy đủ & AI)
python tools/validate_theme.py path/to/theme-folder --strict

# Đóng gói ZIP gốc phẳng sẵn sàng nhập vào ZolaRK
python tools/pack_theme.py path/to/theme-folder --output dist/MyTheme.zip
```

## 5. Nhập vào ZolaRK

1. Chuyển file `.zip` vừa đóng gói sang iPhone / iPad (Tệp, AirDrop hoặc iCloud Drive).
2. Trong Zalo, mở **Cài đặt ZolaRK → Giao diện & Chủ đề → Chủ đề toàn cục → Nhập chủ đề**, rồi chọn file `.zip`.
