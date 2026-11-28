#!/usr/bin/env python3
"""Kiểm tra nhanh bộ branding Starment trước khi build.

Chạy: python starment/verify.py
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "browser", "branding", "starment")

REQUIRED = [
    "configure.sh",
    "moz.build",
    "branding.nsi",
    "default16.png",
    "default32.png",
    "default48.png",
    "default64.png",
    "default128.png",
    "default256.png",
    "firefox.ico",
    "firefox64.ico",
    "newtab.ico",
    "newwindow.ico",
    "pbmode.ico",
    "document.ico",
    "document_pdf.ico",
    "VisualElements_70.png",
    "VisualElements_150.png",
    "PrivateBrowsing_70.png",
    "PrivateBrowsing_150.png",
    "firefox.VisualElementsManifest.xml",
    "private_browsing.VisualElementsManifest.xml",
    "wizHeader.bmp",
    "wizHeaderRTL.bmp",
    "wizWatermark.bmp",
    "content/about-logo.png",
    "content/about-logo@2x.png",
    "content/about-logo.svg",
    "content/about-logo-private.png",
    "content/about-wordmark.svg",
    "content/firefox-wordmark.svg",
    "content/jar.mn",
    "content/moz.build",
    "locales/en-US/brand.ftl",
    "locales/en-US/brand.properties",
    "locales/jar.mn",
    "pref/firefox-branding.js",
]

errors = []
for rel in REQUIRED:
    p = os.path.join(B, *rel.split("/"))
    if not os.path.isfile(p):
        errors.append(f"Thiếu file: {rel}")

checks = {
    "configure.sh": "MOZ_APP_DISPLAYNAME=Starment Browser",
    "locales/en-US/brand.properties": "brandFullName=Starment Browser",
    "locales/en-US/brand.ftl": "-brand-full-name = Starment Browser",
    "branding.nsi": '!define BrandFullName         "Starment Browser"',
}
for rel, needle in checks.items():
    p = os.path.join(B, *rel.split("/"))
    if os.path.isfile(p):
        with open(p, encoding="utf-8") as f:
            if needle not in f.read():
                errors.append(f"Sai nội dung: {rel} (cần chứa: {needle})")

mozconfig = os.path.join(ROOT, ".mozconfig")
if os.path.isfile(mozconfig):
    with open(mozconfig, encoding="utf-8") as f:
        cfg = f.read()
    if "MOZ_BRANDING_DIRECTORY=browser/branding/starment" not in cfg:
        errors.append(".mozconfig chưa trỏ tới branding starment")

if errors:
    print("KIEM TRA THAT BAI:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print("OK: bo branding Starment da san sang de build.")
