#!/usr/bin/env python3
"""Đóng gói các extension trong extensions/ thành file .xpi.

Chạy: python scripts/pack-extensions.py [output_dir]
"""

import os
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EXTS = os.path.join(ROOT, "extensions")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(EXTS, "built")

FOLDERS = {
    "commandbar": "commandbar@starment.local.xpi",
    "boosts": "boosts@starment.local.xpi",
}

os.makedirs(OUT, exist_ok=True)
for folder, filename in FOLDERS.items():
    source = os.path.join(EXTS, folder)
    target = os.path.join(OUT, filename)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(source):
            for f in files:
                p = os.path.join(root, f)
                z.write(p, os.path.relpath(p, source))
    print("OK:", target)
