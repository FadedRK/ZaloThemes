# ZolaRK Theme Asset Quick Reference

> Complete grouped filename guide for manual DIY creators and AI theme generators.  
> Machine-readable specs: [theme_file_manifest.json](theme_file_manifest.json) · [zalo_alias_map.json](zalo_alias_map.json)

## Key Engine Rules

- **Lightweight themes supported**: Only `config.json` (and `colors.json` if customizing palette) are required at the ZIP root; any omitted background, bubble, or icon cleanly falls back to native Zalo.
- **Supported image formats**: `.png`, `.jpg` / `.jpeg`, and `.pdf` (`@3x` recommended). Use `.jpg` for HD photographic backgrounds to stay well below the **64 MB uncompressed ZIP limit**, and transparent **RGBA `.png`** for all bubbles and icons.
- **Full-color icon protection**: Theme icons automatically render as `AlwaysOriginal` with anti-tinting guards, so painted artwork or game equipment PNGs keep their original colors instead of turning into monochrome silhouettes.
- **Light & Dark pairing**: Append `_dark` before `@3x` (e.g. `images/chat_bg_dark@3x.jpg`). Icons and page backgrounds fall back to the light file if `_dark` is omitted, while **chat bubbles require an explicit `_dark` asset** in Dark Mode.
- **Override priority**: `Per-slot Custom Chat Background / Bubble` > `Active Global Theme Pack` > `Native Zalo`.

---

## 1. Root Files

| File | Required | Recommended Spec | Notes |
| --- | --- | --- | --- |
| `config.json` | Yes | UTF-8 JSON | Theme metadata, `bubble.capInsets`, `pageBackgrounds`, `particle` (`none` / `snow` / `confetti`) |
| `colors.json` | Recommended | UTF-8 JSON | Dual-mode `[light, dark]` hex palette (`global`, `navbar`, `tabbar`, `bubble`) |
| `cover.png` | Recommended | `600×780` PNG/JPG | Preview card displayed inside ZolaRK Theme Manager |

## 2. Launch Splash & Page Backgrounds (`images/`)

| File (Light) | Dark Variant | Recommended Size | Target Screen |
| --- | --- | --- | --- |
| `images/launch_logo@3x.png` *(or `.jpg`)* | — | `1179×2556` | Full-screen launch splash |
| `images/home_bg@3x.png` *(or `.jpg`)* | `images/home_bg_dark@3x.png` | `1179×2556` | Messages tab |
| `images/contacts_bg@3x.png` *(or `.jpg`)* | `images/contacts_bg_dark@3x.png` | `1179×2556` | Contacts tab |
| `images/discover_bg@3x.png` *(or `.jpg`)* | `images/discover_bg_dark@3x.png` | `1179×2556` | Discovery tab |
| `images/timeline_bg@3x.png` *(or `.jpg`)* | `images/timeline_bg_dark@3x.png` | `1179×2556` | Diary / Timeline tab |
| `images/me_bg@3x.png` *(or `.jpg`)* | `images/me_bg_dark@3x.png` | `1179×2556` | Me / Profile tab |
| `images/chat_bg@3x.png` *(or `.jpg`)* | `images/chat_bg_dark@3x.png` | `1179×2556` | Chat conversation background |
| `images/settings_bg@3x.png` *(optional)* | `images/settings_bg_dark@3x.png` | `1179×2556` | Settings pages |
| `images/profile_header_bg@3x.png` *(optional)* | `images/profile_header_bg_dark@3x.png` | `1179×720` | Profile cover header |

> **Tip**: Do not include `tabbar_bg` or `navbar_bg` so ZolaRK's Liquid Glass bottom bar and transparent navigation bar remain intact.

## 3. Chat Bubbles (`images/`, 9-Slice RGBA PNG)

| File (Light) | Dark Variant | Recommended Size | Center Luminance Rule (`0.0`–`1.0`) |
| --- | --- | --- | --- |
| `images/bubble_me@3x.png` | `images/bubble_me_dark@3x.png` | `240×180` *(or `198×144`)* | Light: `< 0.56` for white text; Dark: **must be `< 0.68`** (rec. `< 0.56`) |
| `images/bubble_me_hl@3x.png` | `images/bubble_me_hl_dark@3x.png` | `240×180` *(or `198×144`)* | Pressed / highlighted sender bubble |
| `images/bubble_other@3x.png` | `images/bubble_other_dark@3x.png` | `240×180` *(or `198×144`)* | Light: **must be `>= 0.45`** (rec. `>= 0.56` for black text); Dark: **must be `< 0.58`** (rec. `< 0.45` for white text) |
| `images/bubble_other_hl@3x.png` | `images/bubble_other_hl_dark@3x.png` | `240×180` *(or `198×144`)* | Pressed / highlighted receiver bubble |

> `bubble.capInsets` defaults to `[18, 22, 18, 22]` (in points, auto-clamped to 48% of width/height). Keep corners/decorations inside the cap inset zone so stretching stays crisp.

---

## 4. Functional Icons (`icon/`, 129 Core + 1 Optional RGBA PNG)

### 4.1 Bottom Tab Bar / Thanh điều hướng dưới / 底部导航栏 (14)

| Filename | Rec. `@3x` px | Purpose |
| --- | ---: | --- |
| `icon/tab_chat@3x.png` | `72×72` | Messages tab (normal) |
| `icon/tab_chat_active@3x.png` | `72×72` | Messages tab (selected) |
| `icon/tab_contacts@3x.png` | `72×72` | Contacts tab (normal) |
| `icon/tab_contacts_active@3x.png` | `72×72` | Contacts tab (selected) |
| `icon/tab_discover@3x.png` | `72×72` | Discovery tab (normal) |
| `icon/tab_discover_active@3x.png` | `72×72` | Discovery tab (selected) |
| `icon/tab_timeline@3x.png` | `72×72` | Diary / Timeline tab (normal) |
| `icon/tab_timeline_active@3x.png` | `72×72` | Diary / Timeline tab (selected) |
| `icon/tab_me@3x.png` | `72×72` | Me / Profile tab (normal) |
| `icon/tab_me_active@3x.png` | `72×72` | Me / Profile tab (selected) |
| `icon/tab_more@3x.png` | `72×72` | More tab (optional layout) |
| `icon/tab_more_active@3x.png` | `72×72` | More tab (selected) |
| `icon/tab_group@3x.png` | `72×72` | Group tab (optional layout) |
| `icon/tab_group_active@3x.png` | `72×72` | Group tab (selected) |

### 4.2 Top Navigation Bar & '+' Quick Menu / Thanh tiêu đề & Menu '+' / 顶栏与右上角「+」菜单 (15)

| Filename | Rec. `@3x` px | Purpose |
| --- | ---: | --- |
| `icon/nav_back@3x.png` | `72×72` | Back button |
| `icon/nav_close@3x.png` | `72×72` | Close / dismiss button |
| `icon/nav_search@3x.png` | `72×72` | Search icon |
| `icon/nav_add@3x.png` | `48×48` | Top-right '+' button |
| `icon/nav_qr@3x.png` | `72×72` | QR scanner button |
| `icon/nav_settings@3x.png` | `72×72` | Settings gear button |
| `icon/nav_more@3x.png` | `72×72` | More ('...') button |
| `icon/nav_notify@3x.png` | `72×72` | Notifications bell |
| `icon/nav_post_feed@3x.png` | `72×72` | Post to Diary / Timeline button |
| `icon/nav_group_manager@3x.png` | `72×72` | Group manager icon |
| `icon/nav_shadow@3x.png` | `72×72` | Navigation bar shadow (optional) |
| `icon/menu_create_group@3x.png` | `72×72` | '+' Menu: Create group |
| `icon/menu_calendar@3x.png` | `72×72` | '+' Menu: Zalo Calendar |
| `icon/menu_group_call@3x.png` | `72×72` | '+' Menu: Group video call |
| `icon/menu_devices@3x.png` | `72×72` | '+' Menu: Logged-in devices |

### 4.3 Chat Header & Input Bar / Thanh tiêu đề & Nhập liệu chat / 聊天顶栏与输入栏 (11)

| Filename | Rec. `@3x` px | Purpose |
| --- | ---: | --- |
| `icon/chat_header_call@3x.png` | `72×72` | Voice call button |
| `icon/chat_header_video@3x.png` | `72×72` | Video call button |
| `icon/chat_header_menu@3x.png` | `72×72` | Chat options / right drawer menu |
| `icon/chat_info_classify@3x.png` | `72×72` | Chat info: Label & classify |
| `icon/input_send@3x.png` | `84×84` | Send message button |
| `icon/input_voice@3x.png` | `84×84` | Voice message mic button |
| `icon/input_photo@3x.png` | `84×84` | Photo gallery picker button |
| `icon/input_more@3x.png` | `84×84` | More ('+') attachment drawer toggle |
| `icon/input_sticker@3x.png` | `84×84` | Emoji & Sticker panel button |
| `icon/input_gif@3x.png` | `72×72` | GIF picker button |
| `icon/input_keyboard@3x.png` | `84×84` | Switch back to keyboard button |

### 4.4 Chat '+' Attachment Drawer / Bảng tiện ích '+' trong chat / 聊天「+」扩展工具面板 (13)

| Filename | Rec. `@3x` px | Purpose |
| --- | ---: | --- |
| `icon/attach_location@3x.png` | `144×144` | Share location |
| `icon/attach_document@3x.png` | `144×144` | Send file / document |
| `icon/attach_camera@3x.png` | `96×96` | Open camera |
| `icon/attach_media_store@3x.png` | `72×72` | Media store |
| `icon/attach_trending@3x.png` | `72×72` | Trending / hot |
| `icon/attach_reminder@3x.png` | `144×144` | Create reminder |
| `icon/attach_quick_message@3x.png` | `144×144` | Quick message template |
| `icon/attach_contact@3x.png` | `144×144` | Share contact card |
| `icon/attach_gif@3x.png` | `144×144` | Send GIF |
| `icon/attach_doodle@3x.png` | `144×144` | Doodle / drawing |
| `icon/attach_typo@3x.png` | `144×144` | Styled text / Typo |
| `icon/attach_poll@3x.png` | `144×144` | Create poll |
| `icon/attach_my_documents@3x.png` | `144×144` | My Documents / My Cloud |

### 4.5 Message Long-Press Menu / Menu nhấn giữ tin nhắn / 消息长按操作菜单 (17)

| Filename | Rec. `@3x` px | Purpose |
| --- | ---: | --- |
| `icon/msg_action_reply@3x.png` | `96×96` | Reply / quote |
| `icon/msg_action_forward@3x.png` | `96×96` | Forward / share |
| `icon/msg_action_copy@3x.png` | `96×96` | Copy text |
| `icon/msg_action_pin@3x.png` | `96×96` | Pin / unpin message |
| `icon/msg_action_recall@3x.png` | `96×96` | Recall / unsend |
| `icon/msg_action_delete@3x.png` | `96×96` | Delete message |
| `icon/msg_action_multiselect@3x.png` | `96×96` | Multi-select messages |
| `icon/msg_action_download@3x.png` | `96×96` | Save / download media |
| `icon/msg_action_info@3x.png` | `96×96` | Message details / info |
| `icon/msg_action_edit@3x.png` | `96×96` | Edit text |
| `icon/msg_action_quick_reply@3x.png` | `96×96` | Create quick reply |
| `icon/msg_action_reminder@3x.png` | `96×96` | Set reminder from message |
| `icon/msg_action_translate@3x.png` | `96×96` | Translate message |
| `icon/msg_action_speak@3x.png` | `96×96` | Read aloud / speaker |
| `icon/msg_action_resend@3x.png` | `96×96` | Resend failed message |
| `icon/action_edit@3x.png` | `72×72` | Inline edit action |
| `icon/action_translate@3x.png` | `72×72` | Inline translate action |

### 4.6 Message Status, Reactions, Media & Diary / Trạng thái tin nhắn, Media & Nhật ký / 消息状态、媒体与动态 (12)

| Filename | Rec. `@3x` px | Purpose |
| --- | ---: | --- |
| `icon/msg_status_sending@3x.png` | `48×48` | Status: Sending |
| `icon/msg_status_sent@3x.png` | `48×48` | Status: Sent |
| `icon/msg_status_received@3x.png` | `48×48` | Status: Delivered / Received |
| `icon/msg_status_seen@3x.png` | `48×48` | Status: Seen |
| `icon/msg_status_failed@3x.png` | `48×48` | Status: Send failed |
| `icon/msg_react_heart@3x.png` | `48×48` | Default heart reaction |
| `icon/media_play@3x.png` | `96×96` | Audio / video play button |
| `icon/media_pause@3x.png` | `96×96` | Audio / video pause button |
| `icon/timeline_like@3x.png` | `72×72` | Diary post like |
| `icon/timeline_comment@3x.png` | `72×72` | Diary post comment |
| `icon/contacts_add_friend@3x.png` | `72×72` | Contacts: Add friend |
| `icon/contacts_group@3x.png` | `96×96` | Contacts: Groups |

### 4.7 Inbox Badges, Swipe Actions & Common Controls / Danh sách chat & Điều khiển chung / 会话列表操作与通用控件 (13)

| Filename | Rec. `@3x` px | Purpose |
| --- | ---: | --- |
| `icon/home_icon_pin@3x.png` | `48×48` | Pinned conversation badge |
| `icon/home_icon_mute@3x.png` | `48×48` | Muted conversation badge |
| `icon/inbox_action_unread@3x.png` | `72×72` | Mark unread / read |
| `icon/inbox_action_pin@3x.png` | `72×72` | Pin / unpin conversation |
| `icon/inbox_action_mute@3x.png` | `72×72` | Mute / unmute notifications |
| `icon/inbox_action_multiselect@3x.png` | `72×72` | Select multiple conversations |
| `icon/inbox_action_delete@3x.png` | `72×72` | Delete conversation |
| `icon/cell_arrow@3x.png` | `48×48` | List disclosure chevron right |
| `icon/icon_chevron_down@3x.png` | `48×48` | Dropdown chevron down |
| `icon/icon_arrow_down@3x.png` | `72×72` | Scroll-to-bottom arrow |
| `icon/icon_open_external@3x.png` | `48×48` | Open external link |
| `icon/checkbox_on@3x.png` | `48×48` | Checkbox selected |
| `icon/checkbox_off@3x.png` | `48×48` | Checkbox unselected |

### 4.8 Me Tab & Settings Page / Trang Cá nhân & Cài đặt / 「我」页面与设置页 (23)

| Filename | Rec. `@3x` px | Purpose |
| --- | ---: | --- |
| `icon/me_cloud@3x.png` | `72×72` | zCloud / Cloud storage |
| `icon/me_my_documents@3x.png` | `72×72` | My Documents |
| `icon/me_zstyle@3x.png` | `72×72` | zStyle profile decoration |
| `icon/me_qr_wallet@3x.png` | `72×72` | QR Wallet |
| `icon/me_security@3x.png` | `72×72` | Account & Security |
| `icon/me_privacy@3x.png` | `72×72` | Privacy |
| `icon/me_business@3x.png` | `72×72` | Business tools |
| `icon/me_switch_profile@3x.png` | `72×72` | Switch account / profile |
| `icon/settings_account@3x.png` | `72×72` | Settings: Account |
| `icon/settings_appearance@3x.png` | `72×72` | Settings: Appearance / Wallpaper |
| `icon/settings_notifications@3x.png` | `72×72` | Settings: Notifications |
| `icon/settings_messages@3x.png` | `72×72` | Settings: Messages |
| `icon/settings_calls@3x.png` | `72×72` | Settings: Calls |
| `icon/settings_contacts@3x.png` | `72×72` | Settings: Contacts |
| `icon/settings_timeline@3x.png` | `72×72` | Settings: Diary / Timeline |
| `icon/settings_utilities@3x.png` | `72×72` | Settings: Utilities |
| `icon/settings_block@3x.png` | `72×72` | Settings: Blocked list |
| `icon/settings_hide@3x.png` | `72×72` | Settings: Hidden chats / posts |
| `icon/settings_about@3x.png` | `72×72` | Settings: About Zalo |
| `icon/settings_help@3x.png` | `72×72` | Settings: Help / FAQ |
| `icon/settings_mail@3x.png` | `72×72` | Settings: Contact / Mail |
| `icon/settings_warning@3x.png` | `72×72` | Settings: Warning / Alert |
| `icon/settings_logout@3x.png` | `72×72` | Settings: Log out |

### 4.9 ZolaRK Exclusive Plugin Buttons / Nút tính năng riêng của ZolaRK / ZolaRK 专属功能按钮 (12)

| Filename | Rec. `@3x` px | Purpose |
| --- | ---: | --- |
| `icon/zolark_clown@3x.png` | `96×96` | Fake / Clown edit message action |
| `icon/zolark_ai_reply@3x.png` | `96×96` | AI Reply context action |
| `icon/zolark_repeat@3x.png` | `96×96` | +1 Repeat message action |
| `icon/zolark_scheduled_recall@3x.png` | `96×96` | Scheduled recall action |
| `icon/zolark_save_voice@3x.png` | `96×96` | Save voice note action |
| `icon/zolark_local_pin@3x.png` | `72×72` | Local pin message action |
| `icon/zolark_chat_lock@3x.png` | `72×72` | Chat Lock nav button (unlocked) |
| `icon/zolark_chat_lock_active@3x.png` | `72×72` | Chat Lock nav button (locked) |
| `icon/zolark_stego_shield@3x.png` | `72×72` | Stego encrypted chat button (off) |
| `icon/zolark_stego_shield_active@3x.png` | `72×72` | Stego encrypted chat button (active) |
| `icon/zolark_voice_pack@3x.png` | `144×144` | Voice Pack drawer tile |
| `icon/zolark_live_photo@3x.png` | `144×144` | Live Photo drawer tile |
