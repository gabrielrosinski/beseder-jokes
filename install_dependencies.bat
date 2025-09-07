@echo off
echo ================================================
echo Beseder Article Scraper - Dependency Installer
echo ================================================
echo.

REM Check if Python is in PATH
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python not found in PATH. Trying py command...
    py --version >nul 2>&1
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Python is not installed or not in PATH
        echo.
        echo Please:
        echo 1. Download Python from https://python.org/downloads/
        echo 2. During installation, check "Add Python to PATH"
        echo 3. Run this script again
        echo.
        pause
        exit /b 1
    ) else (
        echo Using 'py' command for Python
        py install_dependencies.py
    )
) else (
    echo Using 'python' command
    python install_dependencies.py
)

pause