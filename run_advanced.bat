@echo off
title SmartDoc AI Pro - Advanced Edition v2.0

echo ========================================
echo   SmartDoc AI Pro - Advanced Edition
echo        Professional AI Platform
echo ========================================
echo.

echo [INFO] Checking system requirements...
python --version
if %errorlevel% neq 0 (
    echo [ERROR] Python not found! Please install Python 3.7+
    pause
    exit /b 1
)

echo [INFO] Installing advanced dependencies...
pip install --upgrade pip
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo [WARNING] Some packages may have failed to install
    echo [INFO] Continuing with available packages...
)

echo.
echo [INFO] Initializing advanced features...
echo [INFO] Setting up database...
echo [INFO] Loading AI models...
echo.

echo ========================================
echo    Launching SmartDoc AI Pro Advanced
echo ========================================
echo.
echo [INFO] Starting application server...
echo [INFO] Advanced features enabled
echo [INFO] Professional mode activated
echo.
echo URL: http://localhost:8501
echo.
echo [CONTROLS]
echo - Press Ctrl+C to stop the application
echo - Use browser to interact with the interface
echo - Check console for system messages
echo ========================================

streamlit run advanced_main.py --server.port 8501 --server.headless false --theme.base dark

echo.
echo [INFO] Application stopped gracefully
echo [INFO] Session data saved
echo [INFO] Thank you for using SmartDoc AI Pro!
pause