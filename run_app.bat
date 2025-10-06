@echo off
title SmartDoc AI Pro - Professional Document Analysis Platform

echo ========================================
echo    SmartDoc AI Pro - Starting...
echo ========================================
echo.

echo [1/3] Installing dependencies...
pip install -r requirements.txt
echo.

echo [2/3] Checking system requirements...
python --version
echo.

echo [3/3] Launching SmartDoc AI Pro...
echo.
echo Opening in your default browser...
echo URL: http://localhost:8501
echo.
echo Press Ctrl+C to stop the application
echo ========================================

streamlit run main.py --server.port 8501 --server.headless false

echo.
echo Application stopped.
pause