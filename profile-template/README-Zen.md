# Starment Browser — giao diện Zen-style + Extension/Spaces

## Chạy

- `Chay Starment (Zen).cmd` — profile mặc định (accent tím).
- `Starment - Work.cmd` — Space **Công việc**, accent xanh dương.
- `Starment - Personal.cmd` — Space **Cá nhân**, accent hồng.

Mỗi launcher dùng một profile riêng (`Profile`, `Profile-Work`, `Profile-Personal`)
nên lịch sử, cookie, extension và bảng màu tách biệt.

## Tính năng đã thêm

### 1. All-in-One Sidebar
Tab dọc compact bên trái (tự mở khi rê chuột). Toàn bộ điều hướng, URL bar,
bookmark và danh sách tab nằm ở cạnh trái. Ẩn/hiện nhanh bằng **F11** (fullscreen)
hoặc dùng phím tắt của Sidebery (xem bên dưới).

### 2. Spaces & Profiles
Ba launcher tương ứng ba profile riêng. Mỗi space có accent color riêng.
Extension **Multi-Account Containers** (Firefox) được cài sẵn để tách tài khoản
(Công việc/Cá nhân) ngay trong cùng một cửa sổ.

### 3. Cấu trúc tab 3 tầng
Extension **Sidebery** (cài sẵn) cung cấp:
- **Favorites**: shortcut cố định ở đầu sidebar.
- **Pinned Tabs**: tab ghim theo nhóm/thư mục.
- **Today Tabs**: tab thường tự dọn sau **12 giờ** (extension `Command Bar`
  ghi thời mở tab và đóng tab cũ không pinned mỗi 30 phút).

Vào `about:addons` → Sidebery → *Preferences* để bật Panels/Shortcuts và gán phím tắt.

### 4. Command Bar & Little Arc
- **Ctrl+K** — mở Command Bar nổi: gõ để lọc tab theo tên/URL, ↑↓ chọn, Enter
  chuyển tab; nếu không trùng thì mở tìm kiếm web.
- **Ctrl+Shift+L** — mở cửa sổ **Little Arc** (popup nhỏ) xem nhanh trang hiện tại.
- Chuột phải vào bất kỳ liên kết → **“Little Arc: quick view link”** để xem link trong popup nhỏ.

### 5. Boosts (tuỳ biến trang web)
Trên mỗi trang, bấm biểu tượng **Starment Boosts** trên toolbar:
đặt **màu nền**, **màu chữ**, **font**, và **CSS selector cần ẩn**
(ví dụ `.ads, #cookie-banner`). Apply là áp ngay cho domain đó; Reset để xoá.

### 6. Extension khác cài sẵn
uBlock Origin (chặn quảng cáo), Dark Reader (chế độ tối site), Sidebery,
Multi-Account Containers, Command Bar, Boosts.

Cài thêm: kéo `.xpi` vào browser hoặc `about:addons` → *Install Add-on From File…*.
Nightly cho phép XPI chưa ký.

## Settings giao diện / animation

Sửa `Profile\chrome\userChrome.css` (hoặc bản trong Profile-Work/Personal):

- `--zen-accent`, `--zen-accent-2`: màu chính và màu nhấn.
- `--zen-radius`: bo góc.
- `--zen-speed`: tốc độ animation (mặc định `180ms`).
- `#sidebar-container { width: 52px }`: độ rộng compact; `250px` trong `:hover` là độ rộng khi mở.
- Khối `@media (prefers-reduced-motion)` chứa animation `zenTabIn` / `zenPulse` — xoá để tắt.

Sau khi sửa, restart browser bằng launcher tương ứng.
