@echo off
title Qoder Machine ID Reset
echo ========================================
echo    Qoder Machine ID Reset Tool
echo ========================================
echo.
echo This tool will reset your Qoder machine ID.
echo Make sure Qoder is closed before proceeding.
echo.
echo If you encounter permission errors:
echo   - Close all Qoder processes completely
echo   - Right-click this file and select "Run as administrator"
echo.
pause
echo.
python "%~dp0reset_qoder_machine_id.py"
echo.
echo If you encountered permission errors:
echo   - Close all Qoder processes completely
echo   - Run this script as administrator (right-click and select 'Run as administrator')
echo   - Try running the reset again
echo.
echo Press any key to exit...
pause >nul