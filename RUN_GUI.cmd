@echo off
REM Windows GUI launcher - double-click to run the interface

echo 🚀 Random ATS - Starting GUI
echo ============================

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ ERROR: Python is required but not installed.
    echo Please run INSTALL.cmd first!
    echo.
    pause
    exit /b 1
)

REM Check if the GUI file exists
if not exist "simple_gui.py" (
    echo ❌ ERROR: simple_gui.py not found!
    echo Please run INSTALL.cmd first!
    echo.
    pause
    exit /b 1
)

echo ✅ Starting Random ATS interface...
echo.

REM Run the GUI in background
echo ✅ Launching Random ATS interface in background...
start "" python simple_gui.py

echo.
echo Random ATS GUI launched! Check your system tray or taskbar.
echo The application is now running in the background.
pause