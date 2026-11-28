@echo off
setlocal EnableExtensions
cd /d "%~dp0.."
set "MOZCONFIG=%CD%\.mozconfig"
set "PIP_CONSTRAINT=%~dp0pip-constraint.txt"

if not exist "C:\mozilla-build\msys2\msys2_shell.cmd" (
  echo [Starment] Khong tim thay MozillaBuild tai C:\mozilla-build
  exit /b 1
)

echo [Starment] Dang dong goi Starment Browser (installer + zip)...
"C:\mozilla-build\msys2\msys2_shell.cmd" -defterm -here -no-start -mingw64 -c "cd \"$(cygpath -u '%CD%')\" && ./mach package"
if errorlevel 1 (
  echo [Starment] Dong goi that ba.
  exit /b 1
)

echo [Starment] Xong. Ket qua nam trong thu muc obj-*/dist/
