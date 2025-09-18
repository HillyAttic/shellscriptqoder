@echo off
title Qoder Fresh Installation Reset Tool

echo ====================================================
echo Qoder Fresh Installation Reset Tool
echo ====================================================
echo.
echo This script will perform the following actions:
echo 1. Reset local machine ID files
echo 2. Clear DNS cache
echo 3. Reset network connections
echo 4. Clear temporary files
echo.
echo WARNING: This will completely reset your Qoder installation
echo and remove all local configuration data.
echo.
echo If you encounter permission errors:
echo   - Close all Qoder processes completely
echo   - Right-click this file and select "Run as administrator"
echo.

set /p confirm=Continue with fresh installation reset? (yes/no): 
if /i not "%confirm%"=="yes" (
    echo Operation cancelled.
    pause
    exit /b
)

echo.
echo Step 1: Running Qoder machine ID reset...
echo ====================================================
python "%~dp0reset_qoder_machine_id.py"

echo.
echo Step 2: Clearing DNS cache...
echo ====================================================
ipconfig /flushdns

echo.
echo Step 3: Resetting network connections...
echo ====================================================
netsh winsock reset
netsh int ip reset

echo.
echo Step 4: Clearing temporary files...
echo ====================================================
del /q /f /s "%temp%\*" >nul 2>&1
del /q /f /s "%tmp%\*" >nul 2>&1

echo.
echo Step 5: Clearing browser cache and cookies (Chrome)...
echo ====================================================
taskkill /f /im chrome.exe >nul 2>&1
del /q /f /s "%localappdata%\Google\Chrome\User Data\Default\Cache\*" >nul 2>&1
del /q /f /s "%localappdata%\Google\Chrome\User Data\Default\Cookies*" >nul 2>&1

echo.
echo Fresh installation reset completed!
echo.
echo Please restart your computer to complete the process.
echo After restarting:
echo 1. Uninstall Qoder completely
echo 2. Reinstall Qoder as a fresh installation
echo 3. Run Qoder with a clean configuration
echo.
echo If you encountered permission errors during the reset:
echo   - Close all Qoder processes completely
echo   - Run this script as administrator (right-click and select 'Run as administrator')
echo   - Try running the reset again
echo.
pause