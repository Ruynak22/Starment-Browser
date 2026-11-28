# Starment Browser

Trình duyệt Windows dựa trên mã nguồn Firefox 163.0a1, đã được đổi thương hiệu sang **Starment Browser**.

## Bản chạy đã xuất (không cần biên dịch)

Do máy không có Visual Studio Build Tools và bạn không muốn cài, mình đã dùng bản Firefox Nightly 163.0a1
(cùng phiên bản source) và áp bộ branding Starment vào:

- `D:\Starment Browser\Starment Browser\Starment Browser.exe` — chạy trực tiếp
- `D:\Starment Browser\Starment Browser 163.0a1 Win64.zip` (145 MB) — bản đóng gói, giải nén là dùng
- Script tạo lại: `starment/rebrand-prebuilt.py` (dùng `rcedit` + Python, không cần admin/VS)

Đã kiểm tra: zip hợp lệ, exe chạy được, giao diện (about:support) hiện tên **Starment**, icon/version info
của exe đã đổi. Lưu ý vài chuỗi được biên dịch sẵn trong binary (ví dụ `firefox.exe --version` vẫn in
"Mozilla Firefox 163.0a1") chỉ có thể đổi được nếu build thật từ source bằng VS Build Tools.

## Những gì đã được chuẩn bị

| Đường dẫn | Nội dung |
|---|---|
| `browser/branding/starment/` | Bộ branding mới: tên sản phẩm, icon, installer NSIS, tile Windows, prefs, màu About… |
| `.mozconfig` (gốc source) | Cấu hình build dùng branding Starment, tên tiến trình `starment`, tắt updater/maintenance service |
| `starment/generate-icons.py` | Script tạo toàn bộ icon/logo bằng Python thuần (không cần Pillow) |
| `starment/build-starment.cmd` | Build từ cmd.exe (tự mở MozillaBuild) |
| `starment/package-starment.cmd` | Tạo installer/zip sau khi build |
| `starment/pip-constraint.txt` | Khóa `pyyaml==6.0.3` để tránh lỗi virtualenv của mach |
| `starment/verify.py` | Kiểm tra branding trước khi build |

Các tên trong ứng dụng (`brandShortName`, `brandFullName`, Fluent `-brand-*`, NSIS `BrandFullName`, VisualElements…) đã được đổi sang Starment. Update được trỏ tới `starment.local` và tắt tự động để không gọi máy chủ của Mozilla.

## Yêu cầu trước khi build

1. **MozillaBuild 4.x** → cài vào `C:\mozilla-build` (mặc định).
2. **Visual Studio 2022 Community** → chọn workload *Desktop development with C++*, kèm **Windows 11 SDK (10.0.22621 trở lên)** và *C++ ATL*.
3. **Ổ cứng**: tối thiểu ~25–35 GB trống (source đã chiếm ~7 GB; bản build chiếm thêm 15–25 GB).
4. **RAM**: 16 GB trở lên (khuyến nghị 32 GB).
5. **Thời gian**: 1–4 giờ tùy máy. Lần build đầu chậm nhất.

> Máy hiện tại: chưa có `C:\mozilla-build`, Python 3.13, ổ D còn ~23,5 GB. Cần cài MozillaBuild và nên giải phóng thêm dung lượng trước khi build.

## Build

1. Mở `starment\build-starment.cmd` (hoặc chạy từ cmd.exe).
2. Script sẽ mở MSYS2, vào thư mục source và chạy `./mach build`.
3. Sau khi build xong, chạy `starment\package-starment.cmd` để tạo bộ cài đặt.
4. Kết quả: `obj-x86_64-pc-windows-msvc\dist\install\Starment Browser Setup.exe` và file `.zip` trong `dist/`.

Nếu build tay trong MozillaBuild shell:

```bash
cd /d/...   # hoặc: cd "$(cygpath -u 'D:\firefox-main\firefox-main')"
./mach build
./mach package
```

Tuỳ chỉnh số luồng biên dịch bằng cách sửa `-j4` trong `.mozconfig` thành số nhân CPU của bạn.

> Nếu `mach` báo lỗi xung đột `pyyaml 6.0.3 / 6.0.4` khi tạo virtualenv, đặt biến môi trường
> `PIP_CONSTRAINT=D:\firefox-main\firefox-main\starment\pip-constraint.txt` rồi chạy lại.
> Hai file `.cmd` ở trên đã tự thiết lập biến này. Trước đó mình đã kiểm tra: với biến này,
> `mach` tạo virtualenv thành công và chỉ dừng lại ở bước kiểm tra MozillaBuild.

## Tuỳ chỉnh nhanh

- **Tên hiển thị**: `browser/branding/starment/configure.sh` → `MOZ_APP_DISPLAYNAME`.
- **Tên trong UI**: `browser/branding/starment/locales/en-US/brand.ftl` và `brand.properties`.
- **Màu chủ đề**: `content/aboutDialog.css`, `branding.nsi`, `*.VisualElementsManifest.xml`.
- **Logo**: sửa hàm `render_icon()` trong `generate-icons.py`, rồi chạy lại `python starment/generate-icons.py`.
- **URL cập nhật/hỗ trợ**: `pref/firefox-branding.js`, `branding.nsi`.
- **Tên thư mục profile**: `MOZ_APP_REMOTINGNAME` trong `.mozconfig`.

Sau khi đổi branding, chạy lại `./mach build` (mach sẽ tự phát hiện thay đổi).

## Lưu ý quan trọng

- Mã nguồn Firefox dùng **MPL 2.0**: bạn được phép sửa và phân phối, nhưng phải giữ thông báo bản quyền/giấy phép trong các file nguồn.
- **Firefox**, **Mozilla** và logo liên quan là nhãn hiệu của Mozilla Foundation. Bộ branding này dùng tên riêng *Starment* và không sử dụng logo Firefox. Nếu phát hành công khai, hãy đảm bảo tuân thủ chính sách nhãn hiệu của Mozilla và không gây nhầm lẫn rằng sản phẩm là Firefox chính thức.
- Build này dùng channel `unofficial`; không có cập nhật tự động và không có chữ ký số. Muốn phát hành, hãy thiết lập máy chủ cập nhật và ký số installer.
- Một số chuỗi trong source vẫn có thể chứa chữ "Firefox" ở nội bộ (mã nguồn, tên file template, telemetry). Để rebrand sâu hơn, cần rà soát thêm `browser/`, `toolkit/` và `browser/installer/windows/nsis/`.
