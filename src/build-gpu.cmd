@echo off
rem build-gpu.cmd SOURCE NAME : makes engine\NAME.exe, a program that uses the graphics card, for Intel cards.
setlocal
for %%v in (INCLUDE LIB LIBPATH Platform VSCMD_ARG_TGT_ARCH VSCMD_ARG_HOST_ARCH VSCMD_ARG_app_plat VSCMD_VER VSINSTALLDIR VCINSTALLDIR VCToolsInstallDir VCToolsVersion WindowsSdkDir DevEnvDir EXTERNAL_INCLUDE __VSCMD_PREINIT_PATH) do set %%v=
set PATH=C:\Windows\system32;C:\Windows;C:\Windows\System32\WindowsPowerShell\v1.0
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1 || exit /b 1
call "C:\Program Files (x86)\Intel\oneAPI\2026.0\oneapi-vars.bat" >nul 2>&1
set AIR_STDLIB=C:\MAGI-Air\AIR\stdlib
set AIR_GPU_INTEL_LIB=D:\AIR-builds\magi2\b-eight\air_gpu_intel.lib
set AIR_GPU_INTEL_INCLUDE=C:\MAGI-Air\AIR\providers\intel\generated
set XDG_CACHE_HOME=D:\aircache
cd /d %~dp0
"D:\AIR-builds\airc-magi2\b\bin\airc.exe" build %1 -o ..\engine\%2.exe --mode release --provider hash.sha256=portable --gpu-vendor intel > ..\build\%2.log 2>&1 || (powershell -c "Get-Content '..\build\%2.log' -TotalCount 40" & exit /b 1)
copy /y D:\AIR-builds\magi2\b-eight\air_gpu_intel.dll ..\engine\ >nul
echo built %2
