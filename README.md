# Starment Browser

Trình duyệt Windows dựa trên mã nguồn Firefox 163.0a1, đổi thương hiệu sang
**Starment Browser** và tuỳ biến giao diện theo phong cách Zen.

Repo này **chỉ chứa phần tùy biến của mình** (branding, script, extension, profile template).
Toàn bộ mã Firefox gốc không nằm ở đây — bạn cần lấy riêng từ mozilla-central.

## Cấu trúc

```
.mozconfig                     Cấu hình build (branding, tên app, tắt updater…)
browser/branding/starment/     Bộ branding: tên, icon, NSIS, tile Windows, prefs
scripts/                       Script tạo icon, verify, rebrand bản có sẵn, build… extensions/                     Extension tự viết + hướng dẫn bundle extension ngoài
profile-template/              user.js + userChrome.css (giao diện Zen) + README-Zen
launchers/                     3 launcher: Zen / Work / Personal (Spaces)
LICENSE                        MPL 2.0 (theo mã nguồn Firefox)
```

- GitHub Actions: https://github.com/Ruynak22/Starment-Browser/actions

### A. Build thật từ source Firefox (cần toolchain Windows)

Yêu cầu: MozillaBuild 4.2.1, Visual Studio 2022 Build Tools (C++ + ATL + Windows SDK),
clang-cl 20 (LLVM), nasm, cargo/cbindgen, Windows App SDK artifact. Máy nên có >= 8 GB RAM.

1. Lấy source Firefox 163.0a1 (mozilla-central) vào một thư mục.
2. Copy nội dung repo này vào thư mục source đó:
   - `.mozconfig` → gốc source
   - `browser/branding/starment/` → `browser/branding/`
   - `scripts/` → giữ nguyên để chạy script
3. Chạy `python scripts/generate-icons.py` nếu muốn tạo lại icon.
4. Vào MozillaBuild shell: `./mach build` rồi `./mach package`.
5. Xem chi tiết trong `scripts/README-build.md`.

### B. Không compile — rebrand bản Firefox Nightly có sẵn

`scripts/rebrand-prebuilt.py` tải Firefox 163.0a1 win64 zip, thay branding trong
`omni.ja`, vá icon/version info bằng `rcedit` (đặt tại `D:\starment-tools\rcedit.exe`),
rồi đóng gói. Script này dùng định dạng `omni.ja` đặc biệt của Mozilla.

## Giao diện Zen & Extension

- `profile-template/user.js` bật tab dọc, compact density, cho phép cài XPI chưa ký.
- `profile-template/chrome/userChrome.css`: sidebar compact tự mở khi hover, nút “Z”,
  active tab phát sáng, toolbar dạng pill, animation (`zenTabIn`, `zenPulse`).
- `launchers/` chứa 3 profile (Spaces) với bảng màu riêng.
- Extension đi kèm: Sidebery, Multi-Account Containers, uBlock Origin, Dark Reader,
  **Starment Command Bar & Little Arc**, **Starment Boosts** (xem `extensions/README.md`).

## Giấy phép & nhãn hiệu

Mã nguồn Firefox dùng **MPL 2.0** — giữ nguyên header/license khi sửa.
**Firefox** và **Mozilla** là nhãn hiệu của Mozilla Foundation. Starment là tên riêng,
không dùng logo Firefox. Khi phát hành công khai, tuân thủ chính sách nhãn hiệu Mozilla
và không gây nhầm lẫn rằng đây là Firefox chính thức.
