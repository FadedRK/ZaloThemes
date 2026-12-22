[English](DIY_GUIDE.en.md) | **Tiếng Việt** | [简体中文](DIY_GUIDE.zh-CN.md)

# Hướng dẫn DIY chủ đề toàn cục cho ZolaRK

Tài liệu giúp bạn tự thiết kế chủ đề Sáng/Tối cho **ZolaRK Global Theme Engine**. Xem [Bảng tra cứu tài nguyên theo nhóm](../spec/ASSET_REFERENCE.md) để tìm nhanh tên file, hoặc dùng [theme_file_manifest.json](../spec/theme_file_manifest.json) và [zalo_alias_map.json](../spec/zalo_alias_map.json) cho công cụ tự động / AI.

---

## 1. Cơ chế & Quy tắc của Engine

- **Thứ tự ưu tiên ghi đè**: `Tùy chỉnh riêng nền chat / bong bóng` > `Gói chủ đề toàn cục đang bật` > `Zalo gốc`.
- **Hỗ trợ cả theme gọn nhẹ và theme đầy đủ**: Thư mục gốc chỉ bắt buộc có `config.json` (khuyên kèm `colors.json`). Mọi ảnh nền, bong bóng hoặc icon bỏ trống sẽ tự động dùng lại giao diện Zalo gốc.
- **Giữ nguyên màu gốc cho toàn bộ icon (`AlwaysOriginal`)**: Engine tự động chặn Zalo tô đơn sắc lên icon chủ đề, nên bạn có thể dùng trực tiếp icon trang bị game, nhân vật hoặc tranh vẽ đầy đủ màu sắc mà không bị biến thành khối màu phẳng.
- **Tự động chuyển Sáng / Tối**: Thêm `_dark` trước `@3x` (ví dụ `images/chat_bg_dark@3x.jpg`). Ảnh nền và icon tự lùi về bản sáng nếu thiếu `_dark`, riêng **bong bóng chat ở chế độ Tối bắt buộc phải có file `_dark`**.
- **Định dạng & giới hạn dung lượng**: Hỗ trợ `.png`, `.jpg` / `.jpeg` và `.pdf` (khuyên dùng `@3x`). Nên dùng `.jpg` cho ảnh nền/poster để tổng dung lượng giải nén luôn nhỏ hơn giới hạn **64 MB** của engine; bong bóng và icon phải dùng **PNG RGBA** nền trong suốt.

---

## 2. Cấu trúc thư mục (Gốc phẳng trong ZIP)

```text
MyTheme/
├── config.json         # Bắt buộc: thông tin theme, capInsets bong bóng & hiệu ứng hạt
├── colors.json         # Khuyên dùng: bảng màu [sáng, tối]
├── cover.png           # Khuyên dùng: ảnh bìa 600×780 (PNG hoặc JPG)
├── images/             # Tùy chọn: ảnh khởi động, nền Sáng/Tối & 8 bong bóng chat
└── icon/               # Tùy chọn: một vài icon hoặc đủ 129 icon PNG RGBA
```

> **Không** thêm `tabbar_bg` hoặc `navbar_bg` để giữ nguyên thanh đáy Liquid Glass và thanh tiêu đề trong suốt của ZolaRK.

---

## 3. Cấu hình `config.json` & `colors.json`

### `config.json`

Các giá trị `particle.type` được engine hỗ trợ thực tế: `"none"`, `"snow"`, `"confetti"` (`density`: `0.2–2.0`, `speed`: `0.3–2.0`, `opacity`: `0.15–1.0`).

```json
{
  "themeId": "MyCustomTheme",
  "name": "My Theme",
  "name_zh": "我的主题",
  "name_vi": "Chủ đề của tôi",
  "author": "YourName",
  "version": "1.0.0",
  "appearance": "auto",
  "description": "Chủ đề toàn cục hai chế độ Sáng/Tối cho ZolaRK.",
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
```

- Với theme gọn nhẹ chỉ có 1 ảnh nền `images/chat_bg@3x.jpg` (hoặc `home_bg`), bật `"useGlobalFallback": true` để các tab khác tự dùng chung ảnh nền đó.

### `colors.json`

Mỗi màu có thể là một chuỗi hex đơn (`"#FFFFFF"`) hoặc mảng `[sáng, tối]`:

```json
{
  "global": {
    "accent": ["#1A56B8", "#38C8FF"],
    "secondaryAccent": ["#C89428", "#F2C957"],
    "gold": ["#C89428", "#F2C957"],
    "background": ["#F5F7FC", "#0D1322"],
    "surface": ["#FFFFFF", "#161E32"],
    "text_primary": ["#1A222C", "#F4F7FA"],
    "text_secondary": ["#5F6E7D", "#A0AEC0"]
  },
  "navbar": {
    "icon": ["#1A56B8", "#F2C957"],
    "title": ["#1B2632", "#F8FAFC"]
  },
  "tabbar": {
    "icon_selected": ["#1A56B8", "#38C8FF"],
    "icon_normal": ["#5B6880", "#9AA5B4"],
    "badge_background": ["#D9381E", "#E5482E"],
    "badge_text": "#FFFFFF"
  },
  "bubble": {
    "me_text": ["#FFFFFF", "#FFFFFF"],
    "me_link": ["#FFE896", "#8CF2FF"],
    "other_text": ["#1C1E21", "#F5F7FA"]
  }
}
```

---

## 4. Quy cách ảnh & Quy tắc tương phản bong bóng

| Nhóm tài nguyên | Số lượng cốt lõi | Quy cách khuyên dùng | Ghi chú |
| --- | ---: | --- | --- |
| Ảnh bìa (`cover.png`) | 1 | `600×780`, PNG/JPG | Hiển thị trong trình quản lý chủ đề |
| Ảnh khởi động (`images/launch_logo@3x.*`) | 1 | `1179×2556`, PNG/JPG | Màn hình mở app toàn màn hình |
| Ảnh nền trang (`images/*_bg@3x.*`) | 12 *(+4 tùy chọn)* | `1179×2556`, PNG/JPG | 6 trang chính (`home`, `contacts`, `discover`, `timeline`, `me`, `chat`) × Sáng/Tối; tùy chọn `settings_bg` & `profile_header_bg` (`1179×720`) |
| Bong bóng chat (`images/bubble_*@3x.png`) | 8 | `240×180` hoặc `198×144`, PNG RGBA | `bubble_me` / `bubble_other` × Thường/`_hl` × Sáng/`_dark` |
| Icon chức năng (`icon/*@3x.png`) | 129 *(+1 tùy chọn)* | `48` / `72` / `84` / `96` / `144` px PNG RGBA | Hỗ trợ đầy đủ màu sắc; xem [ASSET_REFERENCE.md](../spec/ASSET_REFERENCE.md) |

### Quy tắc dễ đọc & Độ sáng trung tâm bong bóng

- **Ảnh nền**: Giữ vùng giữa dịu mắt (bản Sáng độ sáng mục tiêu `~0.76–0.85` để chữ đen rõ nét; bản Tối `~0.14–0.24` để chữ trắng nổi bật).
- **Bong bóng chat**: Engine tự đo độ sáng vùng trung tâm `40%×40%` (`0.0–1.0`) và tự bỏ qua bong bóng nếu làm chữ khó đọc:
  - `bubble_other` (Sáng): **bắt buộc `>= 0.45`** (khuyên `>= 0.56`, khớp chữ đen mặc định).
  - `bubble_other_dark` (Tối): **bắt buộc `< 0.58`** (khuyên `< 0.45`, khớp chữ trắng).
  - `bubble_me_dark` (Tối): **bắt buộc `< 0.68`** (khuyên `< 0.56`, khớp chữ trắng).

---

## 5. Quy trình tự làm thủ công gọn nhẹ

1. Sao chép `config.json` và `colors.json` từ `templates/christmas/` hoặc `templates/newyear_2027/` sang thư mục mới `MyTheme/`.
2. Sửa `themeId`, `name`, `name_zh`, `name_vi`, `author` và `particle.type`.
3. Chỉ cần thêm các tài nguyên bạn muốn đổi (ví dụ `images/chat_bg@3x.jpg`, `images/chat_bg_dark@3x.jpg` và 10 icon thanh đáy `icon/tab_*@3x.png` theo [ASSET_REFERENCE.md](../spec/ASSET_REFERENCE.md)).
4. Kiểm tra (chế độ mặc định cho phép thiếu icon, chỉ báo tỷ lệ phủ):
   ```bash
   python tools/validate_theme.py MyTheme
   ```
5. Đóng gói thành ZIP gốc phẳng:
   ```bash
   python tools/pack_theme.py MyTheme --output dist/MyTheme.zip
   ```

---

<a id="ai-theme-generation"></a>
## 6. Tạo chủ đề nhanh bằng AI

### Mẫu Prompt A — Tự vẽ bằng code (Python / Pillow)

```text
Hãy tạo trọn bộ gói chủ đề Sáng/Tối cho ZolaRK Global Theme Engine theo phong cách "<CHỦ ĐỀ CỦA BẠN, ví dụ: Tết Cổ Truyền / Cyber Neon>".

Yêu cầu:
1. Tuân thủ chính xác spec/theme_file_manifest.json và spec/zalo_alias_map.json (đủ 153 file cốt lõi: config.json, colors.json, cover.png, launch_logo, 6 nền Sáng + 6 nền Tối, 8 bong bóng PNG RGBA và toàn bộ 129 icon PNG RGBA).
2. Vùng giữa ảnh nền Sáng có độ sáng 0.76–0.85 (chữ đen rõ nét), ảnh nền Tối có độ sáng 0.14–0.24 (chữ trắng rõ nét).
3. Vẽ bong bóng và icon ở độ phân giải gấp 3x–4x rồi thu nhỏ LANCZOS. Đảm bảo độ sáng tâm bong bóng đạt ngưỡng engine (bubble_other Sáng >= 0.56, bubble_other_dark < 0.45, bubble_me Tối < 0.56). Các icon *_active có viền/hào quang nổi bật rõ ràng.
4. Chỉ dùng particle.type thuộc "snow", "confetti" hoặc "none". Không tạo tabbar_bg hay navbar_bg.
5. Chạy `python tools/validate_theme.py <thư_mục> --strict`, sửa hết lỗi rồi đóng gói bằng `python tools/pack_theme.py <thư_mục> --strict --output dist/<TenTheme>.zip`, kèm ảnh preview tổng hợp.
```

### Mẫu Prompt B — Ghép poster & icon game / tranh vẽ có sẵn

```text
Hãy đóng gói bộ chủ đề ZolaRK phủ 100% tài nguyên (Sáng & Tối) từ thư mục poster HD và các icon trang bị/kỹ năng PNG tôi cung cấp.

Yêu cầu:
1. Tuyệt đối không vẽ hình khối hay chữ thay thế — mọi ảnh nền phải cắt từ poster thật tôi gửi, và đủ 129 icon trong spec/theme_file_manifest.json + spec/zalo_alias_map.json phải dùng đúng ảnh PNG thật.
2. Cắt thông minh poster về 1179×2556 (lưu .jpg chất lượng 88 để gói gọn dưới giới hạn 64 MB): giữ launch_logo sắc nét; phủ lớp sương mờ dịu ở dải giữa cho nền Sáng (độ sáng 0.78–0.85) và phủ tối viền cho nền Tối (độ sáng 0.15–0.22).
3. Đóng khung toàn bộ icon giữ nguyên màu gốc đầy đủ (ZolaRK tự bảo vệ AlwaysOriginal), sắc nét trên cả nền Sáng lẫn nền Tối, có viền phát sáng cho tất cả trạng thái *_active.
4. Tạo 8 bong bóng HUD PNG RGBA (capInsets [18, 22, 18, 22]) đạt chuẩn tương phản của engine.
5. Chạy `python tools/validate_theme.py <thư_mục> --strict` và `python tools/pack_theme.py <thư_mục> --strict --output dist/<TenTheme>.zip`, xuất thêm ảnh preview QA có chữ mẫu Sáng/Tối, bong bóng và toàn bộ lưới icon.
```

---

## 7. Kiểm tra, đóng gói và nhập vào ZolaRK

```bash
python -m pip install Pillow

# Chế độ mặc định (hỗ trợ cả theme gọn nhẹ và theme đầy đủ)
python tools/validate_theme.py path/to/MyTheme

# Chế độ nghiêm ngặt (bắt buộc đủ 100% 153 file cốt lõi)
python tools/validate_theme.py path/to/MyTheme --strict

# Đóng gói ZIP gốc phẳng (thêm --strict nếu cần kiểm tra đủ 100%)
python tools/pack_theme.py path/to/MyTheme --output dist/MyTheme.zip
```

**Quy tắc đóng gói ZIP**:
- `config.json`, `colors.json`, `cover.png`, `images/` và `icon/` nằm trực tiếp ở thư mục gốc ZIP (không lồng thêm thư mục cha).
- Dùng dấu `/` trong đường dẫn; không chứa `__MACOSX`, `.DS_Store`, `Thumbs.db`, symlink hoặc đường dẫn `..`; tổng dung lượng giải nén nhỏ hơn **64 MB**.
- Nhập trên iOS tại **Cài đặt ZolaRK → Giao diện & Chủ đề → Chủ đề toàn cục → Nhập chủ đề**.
