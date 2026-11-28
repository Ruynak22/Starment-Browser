#!/usr/bin/env bash
# Chạy bên trong MozillaBuild shell.
set -euo pipefail

SRC="$(cygpath -u 'D:\firefox-main\firefox-main')"
cd "$SRC"
export PIP_CONSTRAINT="$SRC/starment/pip-constraint.txt"
export MOZCONFIG="$SRC/.mozconfig"

echo "=== [Starment] configure/build ==="
./mach build

echo "=== [Starment] package ==="
./mach package

echo "=== [Starment] done ==="
