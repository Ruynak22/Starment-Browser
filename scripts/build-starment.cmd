@echo off
setlocal EnableExtensions
cd /d "%~dp0.."
set "MOZCONFIG=%CD%\.mozconfig"
set "PIP_CONSTRAINT=%~dp0pip-constraint.txt"

if not exist "C:\mozilla-build\msys2\msys2_shell.cmd" (
  echo [Starment] Khong tim thay MozillaBuild tai C:\mozilla-build
  echo [Starment] Hay cai dat MozillaBuild 4.x truoc, xem README-Starment.md.
  exit /b 1
)

echo [Starment] Dang build Starment Browser...
"C:\mozilla-build\msys2\msys2_shell.cmd" -defterm -here -no-start -mingw64 -c "cd \"$(cygpath -u '%CD%')\" && ./mach build"
if errorlevel 1 (
  echo [Starment] Build that ba.
  exit /b 1
)

echo [Starment] Build thanh cong. Chay package-starment.cmd de tao bo cai dat.
