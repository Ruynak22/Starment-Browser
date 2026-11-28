#!/usr/bin/env python3
"""Đóng gói kết quả build thật từ source thành zip trên ổ D."""

import os
import shutil
import zipfile

OBJ = r"C:\starment-obj"
BIN = os.path.join(OBJ, "dist", "bin")
OUT_DIR = r"D:\Starment Browser"
ZIP_PATH = os.path.join(OUT_DIR, "Starment Browser 163.0a1 Win64 (source build).zip")

if not os.path.isdir(BIN):
    raise SystemExit(f"Khong tim thay {BIN}")

exe = os.path.join(BIN, "starment.exe")
if not os.path.isfile(exe):
    candidates = [f for f in os.listdir(BIN) if f.lower().endswith(".exe") and "star" in f.lower()]
    raise SystemExit(f"Khong tim thay starment.exe trong {BIN}. Tim thay: {candidates}")

os.makedirs(OUT_DIR, exist_ok=True)
print("Dang dong goi", BIN, "...")
with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for root, _, files in os.walk(BIN):
        for f in files:
            p = os.path.join(root, f)
            z.write(p, os.path.join("Starment Browser", os.path.relpath(p, BIN)))
print("XONG:", ZIP_PATH)
print("EXE:", exe)
