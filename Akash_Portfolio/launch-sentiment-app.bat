@echo off
title Sentiment Analysis App Launcher
echo ============================================
echo   Launching Sentiment Analysis App...
echo ============================================
echo.

cd /d "%~dp0sentiment-analysis-app-main\sentiment-analysis-app-main"

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

:: Install dependencies if needed
echo Installing dependencies...
pip install -r requirements.txt --quiet

echo.
echo ============================================
echo   App starting at http://localhost:8501
echo   Opening in your browser...
echo ============================================
echo.

:: Launch Streamlit app
python -m streamlit run app.py
