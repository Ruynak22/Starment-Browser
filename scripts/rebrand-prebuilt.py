#!/usr/bin/env python3
"""Rebrand bản Firefox Windows có sẵn thành Starment Browser.

Không cần biên dịch: thay file branding trong omni.ja, vá resource của exe
bằng rcedit, rồi đóng gói zip. Chạy: python starment/rebrand-prebuilt.py
"""

import os
import shutil
import struct
import subprocess
import sys
import zlib
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
BRAND = os.path.join(SRC, "browser", "branding", "starment")
TOOLS = r"D:\starment-tools"
ZIP_SRC = os.path.join(TOOLS, "firefox-163.0a1.en-US.win64.zip")
BUILD = r"D:\starment-build"
OUT = r"D:\Starment Browser"
RCEDIT = os.path.join(TOOLS, "rcedit.exe")

# (tên file cần thay trong omni.ja, file nguồn trong branding)
REPLACEMENTS = {
    "brand.ftl": os.path.join(BRAND, "locales", "en-US", "brand.ftl"),
    "brand.properties": os.path.join(BRAND, "locales", "en-US", "brand.properties"),
    "about-logo.png": os.path.join(BRAND, "content", "about-logo.png"),
    "about-logo@2x.png": os.path.join(BRAND, "content", "about-logo@2x.png"),
    "about-logo-private.png": os.path.join(BRAND, "content", "about-logo-private.png"),
    "about-logo-private@2x.png": os.path.join(BRAND, "content", "about-logo-private@2x.png"),
    "about-logo.svg": os.path.join(BRAND, "content", "about-logo.svg"),
    "about-wordmark.svg": os.path.join(BRAND, "content", "about-wordmark.svg"),
    "firefox-wordmark.svg": os.path.join(BRAND, "content", "firefox-wordmark.svg"),
    "aboutDialog.css": os.path.join(BRAND, "content", "aboutDialog.css"),
}

# Mọi file icon16/32/48/64/128 trong omni.ja đều thay bằng icon Starment.
ICON_SIZES = {16, 32, 48, 64, 128}


def log(msg):
    print(msg, flush=True)


def extract():
    if not os.path.isfile(ZIP_SRC):
        sys.exit(f"Khong tim thay {ZIP_SRC}")
    if os.path.isfile(os.path.join(BUILD, "firefox", "firefox.exe")):
        log("Da co thu muc giai nen, bo qua buoc giai nen.")
        return os.path.join(BUILD, "firefox")
    if os.path.isdir(BUILD):
        shutil.rmtree(BUILD)
    os.makedirs(BUILD, exist_ok=True)
    log("Dang giai nen Firefox...")
    with zipfile.ZipFile(ZIP_SRC) as z:
        z.extractall(BUILD)
    # nightly zip chua mot thu muc "firefox" ben trong
    app = os.path.join(BUILD, "firefox")
    if not os.path.isdir(app):
        cands = [os.path.join(BUILD, d) for d in os.listdir(BUILD) if os.path.isdir(os.path.join(BUILD, d))]
        if len(cands) == 1:
            app = cands[0]
        else:
            sys.exit("Khong xac dinh duoc thu muc app trong zip")
    return app


def read_omnijar(path):
    """Đọc omni.ja của Mozilla (central directory nằm ngay sau 4 byte đầu)."""
    with open(path, "rb") as f:
        data = f.read()
    eocd = data.rfind(b"PK\x05\x06")
    if eocd < 0:
        raise ValueError("Khong tim thay EOCD trong omni.ja")
    cd_size, cd_offset = struct.unpack_from("<II", data, eocd + 12)
    pos = cd_offset
    out = []
    while pos + 46 <= eocd and data[pos:pos + 4] == b"PK\x01\x02":
        method = struct.unpack_from("<H", data, pos + 10)[0]
        comp_size, uncomp_size = struct.unpack_from("<II", data, pos + 20)
        name_len, extra_len, comment_len = struct.unpack_from("<HHH", data, pos + 28)
        local_off = struct.unpack_from("<I", data, pos + 42)[0]
        name = data[pos + 46:pos + 46 + name_len].decode("utf-8", "replace")
        if data[local_off:local_off + 4] != b"PK\x03\x04":
            raise ValueError(f"Local header hong tai {local_off} cho {name}")
        lname_len, lextra_len = struct.unpack_from("<HH", data, local_off + 26)
        start = local_off + 30 + lname_len + lextra_len
        blob = data[start:start + comp_size]
        if method == 8:
            blob = zlib.decompress(blob, -15)
        elif method != 0:
            raise ValueError(f"Phuong phap nen khong ho tro: {method} ({name})")
        out.append((name, blob, method))
        pos += 46 + name_len + extra_len + comment_len
    return out


def patch_omni_ja(app):
    candidates = [
        os.path.join(app, "browser", "omni.ja"),
        os.path.join(app, "omni.ja"),
    ]
    for path in candidates:
        if not os.path.isfile(path):
            continue
        log(f"Cap nhat branding trong {os.path.basename(os.path.dirname(path))}/omni.ja...")
        tmp = path + ".new"
        entries = read_omnijar(path)
        changed = 0
        with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
            for name, data, method in entries:
                base = os.path.basename(name)
                new_src = REPLACEMENTS.get(base)
                if new_src and os.path.isfile(new_src):
                    with open(new_src, "rb") as f:
                        data = f.read()
                    changed += 1
                elif base.startswith("icon") and base.endswith(".png"):
                    digits = "".join(c for c in base[4:-4] if c.isdigit())
                    if digits.isdigit() and int(digits) in ICON_SIZES:
                        src = os.path.join(BRAND, f"default{digits}.png")
                        if os.path.isfile(src):
                            with open(src, "rb") as f:
                                data = f.read()
                            changed += 1
                elif base == "firefox-branding.js":
                    src = os.path.join(BRAND, "pref", "firefox-branding.js")
                    if os.path.isfile(src):
                        with open(src, "rb") as f:
                            data = f.read()
                        changed += 1
                zout.writestr(name, data, compress_type=zipfile.ZIP_DEFLATED)
        os.replace(tmp, path)
        log(f"  -> da thay {changed} file trong {len(entries)} entries")


def patch_text_files(app):
    ini = os.path.join(app, "application.ini")
    if os.path.isfile(ini):
        with open(ini, "r", encoding="utf-8", errors="replace") as f:
            text = f.read()
        text = text.replace("Name=Firefox", "Name=Starment")
        text = text.replace("Vendor=Mozilla", "Vendor=Starment")
        text = text.replace("ID={ec8030f7-c20a-464f-9b0e-13a3a9e97384}",
                            "ID={7c4e6d92-2b1a-4f0e-9c63-1d8a5b0e7f44}")
        with open(ini, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        log("Da cap nhat application.ini")

    # VisualElements manifest + tile
    for fn in ("firefox.VisualElementsManifest.xml", "private_browsing.VisualElementsManifest.xml"):
        src = os.path.join(BRAND, fn)
        if os.path.isfile(src):
            dst = os.path.join(app, fn)
            shutil.copy2(src, dst)
    ve = os.path.join(app, "browser", "VisualElements")
    os.makedirs(ve, exist_ok=True)
    for size in (70, 150):
        for prefix in ("VisualElements", "PrivateBrowsing"):
            src = os.path.join(BRAND, f"{prefix}_{size}.png")
            if os.path.isfile(src):
                shutil.copy2(src, os.path.join(ve, f"{prefix}_{size}.png"))
    log("Da cap nhat VisualElements")


def patch_exe(app):
    src_exe = os.path.join(app, "firefox.exe")
    if not os.path.isfile(src_exe):
        sys.exit("Khong tim thay firefox.exe")
    exe = os.path.join(app, "Starment Browser.exe")
    shutil.copy2(src_exe, exe)
    shutil.copy2(src_exe, os.path.join(app, "starment.exe"))

    ico = os.path.join(BRAND, "firefox.ico")
    def rc(*args):
        subprocess.run([RCEDIT, exe] + list(args), check=True, stdout=subprocess.DEVNULL)

    rc("--set-icon", ico)
    for key, value in (
        ("FileDescription", "Starment Browser"),
        ("ProductName", "Starment Browser"),
        ("CompanyName", "Starment"),
        ("FileVersion", "163.0"),
        ("ProductVersion", "163.0"),
        ("OriginalFilename", "Starment Browser.exe"),
        ("InternalName", "StarmentBrowser"),
        ("LegalCopyright", "Copyright (c) 2026 Starment"),
    ):
        rc("--set-version-string", key, value)
    log("Da dat icon va thong tin phien ban cho Starment Browser.exe")


def package(app):
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    final = os.path.join(OUT, "Starment Browser")
    shutil.copytree(app, final)
    zip_path = os.path.join(OUT, "Starment Browser 163.0a1 Win64.zip")
    log("Dang dong goi zip...")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for root, _, files in os.walk(final):
            for f in files:
                p = os.path.join(root, f)
                z.write(p, os.path.relpath(p, OUT))
    log(f"XONG: {final}")
    log(f"XONG: {zip_path}")


def main():
    app = extract()
    patch_omni_ja(app)
    patch_text_files(app)
    patch_exe(app)
    package(app)


if __name__ == "__main__":
    main()
