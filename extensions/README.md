# Extensions cho Starment Browser

## Extension tự viết (source trong repo)

### commandbar/
**Starment Command Bar & Little Arc** — ID `commandbar@starment.local`

- `Ctrl+K`: command bar nổi, lọc tab theo tên/URL, ↑↓ chọn, Enter chuyển tab hoặc tìm web.
- `Ctrl+Shift+L`: mở cửa sổ popup **Little Arc** xem nhanh trang hiện tại.
- Chuột phải vào link → “Little Arc: quick view link”.
- Tự đóng tab thường (không pinned) sau **12 giờ** — tính năng “Today Tabs”.

Đóng gói: nén toàn bộ thư mục thành `commandbar@starment.local.xpi` (tên file phải trùng ID).

### boosts/
**Starment Boosts** — ID `boosts@starment.local`

Popup trên toolbar cho phép đặt màu nền, màu chữ, font và CSS selector cần ẩn theo từng domain.
Lưu vào `browser.storage.local`, content script chèn `<style>` tương ứng.

Đóng gói: nén thành `boosts@starment.local.xpi`.

## Extension ngoài cần bundle

Download XPI từ AMO và **đổi tên file trùng add-on ID** (bắt buộc để Firefox sideload):

| Extension | Tên file |
|---|---|
| uBlock Origin | `uBlock0@raymondhill.net.xpi` |
| Dark Reader | `addon@darkreader.org.xpi` |
| Sidebery | `{3c078156-979c-498b-8990-85f7987dd929}.xpi` |
| Multi-Account Containers | `@testpilot-containers.xpi` |

Đặt tất cả vào `<install-dir>/distribution/extensions/`. Firefox sẽ tự cài ở lần chạy đầu.
Nếu profile cũ đã có cờ `extensions.installedDistroAddon.<id>`, xoá cờ đó trong `prefs.js`
để cài lại các XPI mới.
