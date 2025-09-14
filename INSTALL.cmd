@echo off
REM Windows executable installer - double-click to run

echo 🚀 Random ATS - One-Click Installer
echo ==================================

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ ERROR: Python is required but not installed.
    echo.
    echo Please install Python first:
    echo 1. Go to python.org
    echo 2. Download Python 3.7+ for Windows
    echo 3. IMPORTANT: Check "Add Python to PATH" during installation
    echo 4. Run this installer again
    echo.
    pause
    exit /b 1
)

echo ✅ Python found
python --version
echo.
echo Starting installation...
echo.

REM Run the installer
python EASY_INSTALL.py

echo.
echo Installation completed!
echo.
pause