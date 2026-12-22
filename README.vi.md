[English](README.md) | **Tiếng Việt** | [简体中文](README.zh-CN.md)

# DIY chủ đề toàn cục cho ZolaRK

Kho này dành cho người tự tạo giao diện bằng ZolaRK Global Theme Engine. Kho chỉ cung cấp hướng dẫn, tài liệu quy cách và công cụ kiểm tra/đóng gói chạy trên máy cá nhân; không phát hành các gói theme hoàn chỉnh.

## 1. Bắt đầu tạo theme

- **Tự làm thủ công:** xem [hướng dẫn DIY tiếng Việt](docs/DIY_GUIDE.vi.md).
- **Dùng AI tạo theme:** dùng [prompt tạo theme bằng AI](docs/DIY_GUIDE.vi.md#ai-theme-generation) cùng thư mục ảnh và tài nguyên của bạn.

## 2. Cấu trúc kho

| Đường dẫn | Nội dung |
|---|---|
| docs/ | Hướng dẫn DIY bằng tiếng Anh, tiếng Việt và tiếng Trung giản thể |
| spec/theme_file_manifest.json | Danh sách tên file và kích thước ảnh chuẩn (153 mục: 3 file gốc, 21 ảnh, 129 icon) |
| templates/ | Ví dụ config.json và colors.json để tham khảo |
| tools/ | Công cụ kiểm tra theme và đóng gói ZIP trên máy cá nhân |

## 3. Kiểm tra và đóng gói

Cần Python 3 và Pillow:

~~~bash
python -m pip install Pillow
python tools/validate_theme.py path/to/theme-folder
python tools/pack_theme.py path/to/theme-folder --output dist/MyTheme.zip
~~~

Công cụ kiểm tra đối chiếu từng đường dẫn, tên file và thông số ảnh theo manifest.

## 4. Nhập theme vào ZolaRK

1. Chạy lệnh đóng gói để tạo file ZIP của theme.
2. Trong ZolaRK, mở **Cài đặt → Chủ đề & Giao diện → Nhập chủ đề**, rồi chọn file ZIP.