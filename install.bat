@echo off
title AI Legal Consultation System - One Click Installer
color 0A

echo ========================================
echo    AI Legal Consultation System
echo    UBND Phùòng Thù Ðùc - Quân 9
echo    One Click Installation
echo ========================================
echo.

echo [1/5] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python not found. Installing Python...
    start https://www.python.org/downloads/
    echo Please install Python and run this script again.
    pause
    exit
)
echo Python found.

echo.
echo [2/5] Installing dependencies...
pip install -r requirements-production.txt

echo.
echo [3/5] Creating directories...
if not exist "storage" mkdir storage
if not exist "logs" mkdir logs
if not exist "static" mkdir static

echo.
echo [4/5] Starting production server...
echo Server will start at: http://localhost:8000
echo Press Ctrl+C to stop the server.
echo.

python production_api.py

pause
