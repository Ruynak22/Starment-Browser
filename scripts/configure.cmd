@echo off
setlocal EnableExtensions
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat"
set "MOZILLABUILD=C:\mozilla-build"
set "PATH=D:\make;D:\LLVM\bin;D:\nasm\nasm-2.16.03;C:\mozilla-build\bin;C:\mozilla-build\python3;C:\mozilla-build\python3\Scripts;C:\mozilla-build\msys2\mingw64\bin;%PATH%"
set "CC=clang-cl"
set "CXX=clang-cl"
set "MOZ_WINDOWS_RS_DIR=D:\rust-crates\windows-0.62.2"
set "PIP_CONSTRAINT=D:\firefox-main\firefox-main\starment\pip-constraint.txt"
set "MOZCONFIG=D:\firefox-main\firefox-main\.mozconfig"
cd /d "D:\firefox-main\firefox-main"
python mach configure
