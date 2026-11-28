#!/usr/bin/env python3
"""Tạo bộ icon/logo cho Starment Browser bằng Python thuần (không cần Pillow).

Chạy: python starment/generate-icons.py
"""

import math
import os
import struct
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRANDING = os.path.join(ROOT, "browser", "branding", "starment")

NAVY = (11, 26, 56)
INDIGO = (36, 33, 138)
VIOLET = (114, 46, 214)
CYAN = (86, 224, 232)
WHITE = (255, 255, 255)


def clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def smoothstep(edge0, edge1, x):
    t = clamp((x - edge0) / (edge1 - edge0))
    return t * t * (3 - 2 * t)


def star_points(cx, cy, outer, inner, rotation=-math.pi / 2, points=5):
    pts = []
    for i in range(points * 2):
        r = outer if i % 2 == 0 else inner
        a = rotation + i * math.pi / points
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    return pts


def inside_polygon(x, y, pts):
    inside = False
    j = len(pts) - 1
    for i in range(len(pts)):
        xi, yi = pts[i]
        xj, yj = pts[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def rounded_rect_coverage(u, v, radius=0.22, feather=0.006):
    dx = max(abs(u - 0.5) - (0.5 - radius), 0.0)
    dy = max(abs(v - 0.5) - (0.5 - radius), 0.0)
    dist = math.hypot(dx, dy) - radius
    return 1.0 - smoothstep(-feather, feather, dist)


def render_icon(size, private=False):
    """Trả về bytearray RGBA của icon vuông, có khử răng cưa 3x3."""
    buf = bytearray(size * size * 4)
    # Khử răng cưa 3x3 ở icon nhỏ; ảnh lớn dùng 1x cho nhanh mà vẫn mượt.
    ss = 3 if size <= 64 else (2 if size <= 128 else 1)
    inv = 1.0 / (size * ss)
    star = star_points(0.5, 0.49, 0.33, 0.145)
    sparkle = (0.76, 0.23)

    for y in range(size):
        for x in range(size):
            acc = [0.0, 0.0, 0.0, 0.0]
            for sy in range(ss):
                for sx in range(ss):
                    u = (x * ss + sx + 0.5) * inv
                    v = (y * ss + sy + 0.5) * inv
                    cover = rounded_rect_coverage(u, v)
                    if cover <= 0:
                        continue
                    if private:
                        bg = lerp((16, 8, 38), (62, 20, 110), clamp(u * 0.4 + v * 0.6))
                    else:
                        t = clamp(u * 0.35 + v * 0.65)
                        if t < 0.55:
                            bg = lerp(NAVY, INDIGO, t / 0.55)
                        else:
                            bg = lerp(INDIGO, VIOLET, (t - 0.55) / 0.45)

                    if inside_polygon(u, v, star):
                        fg = WHITE
                    else:
                        # Vầng sáng nhẹ quanh ngôi sao
                        d = math.hypot(u - 0.5, v - 0.49)
                        glow = 1.0 - smoothstep(0.16, 0.42, d)
                        fg = tuple(
                            min(255, int(bg[i] + (CYAN[i] - bg[i]) * glow * 0.22))
                            for i in range(3)
                        )
                        if math.hypot(u - sparkle[0], v - sparkle[1]) < 0.045:
                            fg = CYAN

                    for c in range(3):
                        acc[c] += fg[c] * cover
                    acc[3] += cover

            i = (y * size + x) * 4
            n = acc[3] / (ss * ss)
            if n > 0:
                for c in range(3):
                    buf[i + c] = min(255, round(acc[c] / acc[3]))
                buf[i + 3] = round(n * 255)
    return buf


def png_chunk(tag, data):
    body = tag + data
    return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)


def png_bytes(size, rgba):
    raw = bytearray()
    stride = size * 4
    for y in range(size):
        raw.append(0)
        raw.extend(rgba[y * stride:(y + 1) * stride])
    ihdr = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", ihdr)
        + png_chunk(b"IDAT", zlib.compress(bytes(raw), 9))
        + png_chunk(b"IEND", b"")
    )


def write_png(path, size, rgba):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(png_bytes(size, rgba))


def write_ico(path, sizes, private=False):
    """Gộp nhiều PNG thành ICO (định dạng PNG-in-ICO, hỗ trợ Vista+)."""
    images = []
    for s in sizes:
        images.append((s, png_bytes(s, render_icon(s, private))))
    out = bytearray(struct.pack("<HHH", 0, 1, len(images)))
    offset = 6 + 16 * len(images)
    for s, data in images:
        out.extend(
            struct.pack(
                "<BBBBHHII",
                0 if s == 256 else s,
                0 if s == 256 else s,
                0,
                0,
                1,
                32,
                len(data),
                offset,
            )
        )
        offset += len(data)
    for _, data in images:
        out.extend(data)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(out)


def write_bmp(path, width, height, color_fn):
    """BMP 24-bit, không nén."""
    row_size = ((width * 3 + 3) // 4) * 4
    pixel_data = bytearray()
    for y in range(height):
        for x in range(width):
            r, g, b = color_fn(x / max(width - 1, 1), y / max(height - 1, 1))
            pixel_data.extend((b, g, r))
        pixel_data.extend(b"\x00" * (row_size - width * 3))
    header = bytearray(b"BM")
    header.extend(struct.pack("<IHHI", 54 + len(pixel_data), 0, 0, 54))
    header.extend(struct.pack("<IiiHHIIiiII", 40, width, height, 1, 24, 0, len(pixel_data), 2835, 2835, 0, 0))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(header + pixel_data)


def wordmark_svg(text="Starment"):
    star = "M50 6 60.5 35.5 92 35.5 66.5 54.5 76 85 50 66 24 85 33.5 54.5 8 35.5 39.5 35.5Z"
    return f'''<!-- This Source Code Form is subject to the terms of the Mozilla Public
   - License, v. 2.0. If a copy of the MPL was not distributed with this
   - file, You can obtain one at http://mozilla.org/MPL/2.0/. -->
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 100" role="img" aria-label="{text} Browser">
  <defs>
    <linearGradient id="s" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1a38"/>
      <stop offset="0.55" stop-color="#24218a"/>
      <stop offset="1" stop-color="#722ed6"/>
    </linearGradient>
  </defs>
  <path fill="url(#s)" d="{star}" transform="translate(0,0) scale(0.9)"/>
  <text x="100" y="72" fill="context-fill" font-family="sans-serif" font-size="68" font-weight="700">{text}</text>
</svg>
'''


def write_text(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def main():
    content_dir = os.path.join(BRANDING, "content")
    msix_dir = os.path.join(BRANDING, "msix", "Assets")

    # Icon app: mọi kích thước Firefox dùng
    for s in (16, 22, 24, 32, 48, 64, 128, 256):
        write_png(os.path.join(BRANDING, f"default{s}.png"), s, render_icon(s))

    write_ico(os.path.join(BRANDING, "firefox.ico"), (16, 22, 24, 32, 48, 64, 128, 256))
    write_ico(os.path.join(BRANDING, "firefox64.ico"), (64,))
    write_ico(os.path.join(BRANDING, "newtab.ico"), (16, 32, 48))
    write_ico(os.path.join(BRANDING, "newwindow.ico"), (16, 32, 48))
    write_ico(os.path.join(BRANDING, "pbmode.ico"), (16, 32, 48, 64), private=True)
    write_ico(os.path.join(BRANDING, "document.ico"), (16, 32, 48))
    write_ico(os.path.join(BRANDING, "document_pdf.ico"), (16, 32, 48))

    # Tile Windows 8.1 / Start
    for s in (70, 150):
        write_png(os.path.join(BRANDING, f"VisualElements_{s}.png"), s, render_icon(s))
        write_png(
            os.path.join(BRANDING, f"PrivateBrowsing_{s}.png"),
            s,
            render_icon(s, private=True),
        )

    # About dialog
    write_png(os.path.join(content_dir, "about.png"), 128, render_icon(128))
    write_png(os.path.join(content_dir, "about-logo.png"), 100, render_icon(100))
    write_png(os.path.join(content_dir, "about-logo@2x.png"), 200, render_icon(200))
    write_png(os.path.join(content_dir, "about-logo-private.png"), 100, render_icon(100, True))
    write_png(os.path.join(content_dir, "about-logo-private@2x.png"), 200, render_icon(200, True))
    write_text(os.path.join(content_dir, "about-wordmark.svg"), wordmark_svg())
    write_text(os.path.join(content_dir, "firefox-wordmark.svg"), wordmark_svg())

    # MSIX tiles
    msix_assets = {
        "Document44x44.png": 44,
        "LargeTile.scale-200.png": 360,
        "MedTile.scale-200.png": 360,
        "SmallTile.scale-200.png": 200,
        "Square150x150Logo.scale-200.png": 300,
        "Square44x44Logo.scale-200.png": 88,
        "Square44x44Logo.targetsize-256.png": 256,
        "StoreLogo.scale-200.png": 100,
        "Wide310x150Logo.scale-200.png": 620,
    }
    for name, size in msix_assets.items():
        # Wide310x150 là ảnh ngang; dùng icon vuông làm nền là đủ để build.
        write_png(os.path.join(msix_dir, name), size, render_icon(size))

    # Wizard bitmap (NSIS)
    def header(x, y):
        base = lerp(NAVY, VIOLET, clamp(x * 0.4 + y * 0.6))
        if 0.12 < x < 0.26 and math.hypot(x - 0.19, y - 0.5) < 0.1:
            return WHITE
        return base

    def watermark(x, y):
        return lerp((240, 242, 250), (200, 205, 225), clamp(x))

    write_bmp(os.path.join(BRANDING, "wizHeader.bmp"), 500, 60, header)
    write_bmp(os.path.join(BRANDING, "wizHeaderRTL.bmp"), 500, 60, lambda x, y: header(1 - x, y))
    write_bmp(os.path.join(BRANDING, "wizWatermark.bmp"), 200, 200, watermark)

    # Ảnh nền installer
    write_png(os.path.join(BRANDING, "background.png"), 256, render_icon(256))
    print("Done. Starment icons written to:", BRANDING)


if __name__ == "__main__":
    main()
