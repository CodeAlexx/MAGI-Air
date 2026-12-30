@echo off
rem build.cmd : makes MAGI-Air.exe beside this folder. ..\AIR is a link to an AIR checkout.
setlocal
for %%v in (INCLUDE LIB LIBPATH Platform VSCMD_ARG_TGT_ARCH VSCMD_ARG_HOST_ARCH VSCMD_ARG_app_plat VSCMD_VER VSINSTALLDIR VCINSTALLDIR VCToolsInstallDir VCToolsVersion WindowsSdkDir DevEnvDir EXTERNAL_INCLUDE __VSCMD_PREINIT_PATH) do set %%v=
set PATH=C:\Windows\system32;C:\Windows;C:\Windows\System32\WindowsPowerShell\v1.0
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1 || exit /b 1
set AIR_STDLIB=C:\MAGI-Air\AIR\stdlib
set XDG_CACHE_HOME=D:\aircache
cd /d %~dp0
set SOURCE=%1
if "%SOURCE%"=="" set SOURCE=main.ai
set OUT=%2
if "%OUT%"=="" set OUT=..\build\MAGI-Air.exe
if not exist ..\build mkdir ..\build
"C:\AIR-worktrees\_b70-builds\air-main\b\bin\airc.exe" build %SOURCE% -o %OUT% --mode release --provider hash.sha256=portable > ..\build\build.log 2>&1 || (powershell -c "Get-Content '..\build\build.log' -TotalCount 60" & exit /b 1)
echo built %OUT%
