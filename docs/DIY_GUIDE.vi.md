[English](DIY_GUIDE.en.md) | **Tiếng Việt** | [简体中文](DIY_GUIDE.zh-CN.md)

# Hướng dẫn DIY theme toàn cục cho ZolaRK

Hướng dẫn này dành cho các bản ZolaRK đã tích hợp Global Theme Engine. Hãy dùng manifest làm chuẩn về tên file và thông số ảnh khi chuẩn bị thư mục theme.

## 1. Cấu trúc thư mục theme

Thư mục gốc của ZIP phải có ba tệp và hai thư mục tài nguyên:

~~~text
Theme/
├── config.json
├── colors.json
├── cover.png
├── images/       # 21 file PNG
└── icon/         # 129 file PNG
~~~

21 file trong images/ gồm:

- Ảnh khởi động: launch_logo@3x.png.
- Sáu trang, mỗi trang có bản sáng và tối: home, contacts, discover, timeline, me và chat (tổng cộng 12 ảnh nền).
- Tám ảnh bong bóng: bubble_me, bubble_me_dark, bubble_me_hl, bubble_me_hl_dark, bubble_other, bubble_other_dark, bubble_other_hl, bubble_other_hl_dark (tất cả có hậu tố @3x.png).

Danh sách đầy đủ 153 mục (3 file gốc, 21 ảnh, 129 icon) cùng kích thước từng ảnh nằm trong [theme_file_manifest.json](../spec/theme_file_manifest.json).

## 2. config.json

Giữ nguyên tên trường và cấu trúc như ví dụ. Các kiểu hạt trong cấu hình tham khảo là snow và confetti; none sẽ tắt hiệu ứng.

~~~json
{
  "themeId": "MyTheme",
  "name": "My Theme",
  "name_zh": "我的主题",
  "name_vi": "Chủ đề của tôi",
  "author": "YourName",
  "version": "1.0.0",
  "appearance": "auto",
  "description": "A short theme description.",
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
~~~

## 3. colors.json

Màu có thể là một chuỗi mã hex hoặc mảng hai giá trị theo thứ tự [sáng, tối]. Giữ đủ bốn nhóm global, navbar, tabbar và bubble.

~~~json
{
  "global": {
    "accent": ["#D32F2F", "#E54848"],
    "secondaryAccent": ["#2E7D32", "#43A047"],
    "gold": ["#D4AF37", "#F2D16B"],
    "background": ["#F5F9FD", "#0C182B"],
    "surface": ["#FFFFFF", "#152338"],
    "text_primary": ["#1A222C", "#F4F7FA"],
    "text_secondary": ["#5F6E7D", "#A9B8C8"]
  },
  "navbar": {
    "icon": ["#2E7D32", "#F2D16B"],
    "title": ["#1B2632", "#F8FAFC"]
  },
  "tabbar": {
    "icon_selected": ["#D32F2F", "#EF5350"],
    "icon_normal": ["#2E7D32", "#88C999"],
    "badge_background": ["#D32F2F", "#D32F2F"],
    "badge_text": "#FFFFFF"
  },
  "bubble": {
    "me_text": ["#FFFFFF", "#FFFFFF"],
    "me_link": ["#FFF1C1", "#FFF1C1"],
    "other_text": ["#1C1E21", "#F5F7FA"]
  }
}
~~~

## 4. Chuẩn bị hình ảnh

| Loại tài nguyên | Số lượng | Quy cách tham khảo |
|---|---:|---|
| Ảnh nền trang | 12 | 1179×2556, PNG RGB |
| Ảnh khởi động | 1 | 1179×2556, PNG RGB |
| Bong bóng chat | 8 | 240×180, PNG RGBA |
| Ảnh bìa | 1 | 600×780, PNG RGB |
| Icon | 129 | Dùng kích thước riêng của từng file trong manifest |

Giữ vùng giữa của ảnh nền đơn giản để nội dung chat dễ đọc. Giữ độ trong suốt và viền của bong bóng. Tên file bong bóng và toàn bộ icon được ghi trong manifest.

## 5. Các bước tự làm thủ công

1. Tạo thư mục theme, đặt config.json, colors.json, images/ và icon/ ngay tại thư mục gốc.
2. Dùng manifest để đặt đúng tên file. Chỉ thay các hình bạn muốn chỉnh sửa và giữ đủ những file bắt buộc.
3. Chỉnh thông tin theme, màu sắc, màu chữ bong bóng, capInsets và hiệu ứng hạt.
4. Chạy công cụ kiểm tra, sửa tất cả lỗi thiếu file, thừa file hoặc sai kích thước.
5. Đóng gói thư mục thành ZIP với cấu trúc gốc phẳng.

<a id="ai-theme-generation"></a>
## 6. Dùng AI tạo theme

Gửi cho AI công cụ lập trình ảnh nguồn, thư mục theme và manifest. Dùng prompt sau:

~~~text
Create a ZolaRK Global Theme Engine theme using the supplied assets and
spec/theme_file_manifest.json as the exact source of truth.

Preserve every required path and filename. Do not invent, rename, or omit
assets. Generate or adapt config.json and colors.json using the documented
field names. Prepare light/dark backgrounds, all eight bubbles, and all icons.

Run tools/validate_theme.py on the finished folder. Fix every reported issue,
then run tools/pack_theme.py to create a flat-root ZIP. Show a preview sheet
and summarize the validation result.
~~~

## 7. Kiểm tra, đóng gói và nhập theme

Cài thư viện cần thiết:

~~~bash
python -m pip install Pillow
~~~

Kiểm tra thư mục theme:

~~~bash
python tools/validate_theme.py path/to/theme-folder
~~~

Đóng gói ZIP:

~~~bash
python tools/pack_theme.py path/to/theme-folder --output dist/MyTheme.zip
~~~

Sau đó mở **ZolaRK → Cài đặt → Chủ đề & Giao diện → Nhập chủ đề** và chọn file ZIP.

## 8. Quy tắc đóng gói ZIP

- Đặt config.json, colors.json, cover.png, images/ và icon/ trực tiếp ở thư mục gốc ZIP.
- Dùng dấu gạch chéo xuôi trong đường dẫn.
- Không thêm một thư mục bao bên ngoài; không chứa __MACOSX, .DS_Store, đường dẫn tuyệt đối, đường dẫn đi lên thư mục cha hoặc symbolic link.
- Công cụ kiểm tra sẽ đối chiếu tên file và thông số ảnh chính xác theo manifest.