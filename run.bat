@echo off
REM AI Cooking Assistant Backend - Startup Script for Windows
REM This script sets up and runs the backend API

echo.
echo ============================================================
echo  AI Cooking Assistant Backend - Windows Startup
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv\" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)

REM Check if dependencies are installed
pip show flask >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing dependencies from requirements.txt...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies
        pause
        exit /b 1
    )
)

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo [INFO] Creating .env file from template...
    copy .env.example .env
)

REM Start the Flask server
echo.
echo ============================================================
echo  Starting AI Cooking Assistant Backend
echo ============================================================
echo.
echo Server will be available at: http://localhost:5000
echo Health check endpoint: http://localhost:5000/api/v1/health
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
