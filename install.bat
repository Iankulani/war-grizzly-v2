@echo off
REM WAR-GRIZZLY-V1 - Windows Batch Installation Script
REM Author: Ian Carter Kulani
REM Version: 1.0.0

setlocal enabledelayedexpansion

title WAR-GRIZZLY-V1 Installation

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║     WAR-GRIZZLY-V1 - Installation Script                     ║
echo ║     Author: Ian Carter Kulani                                ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

REM Set script directory
set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

REM Check Python
echo [INFO] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [OK] Python %PYTHON_VERSION% found

REM Check pip
echo [INFO] Checking pip...
python -m pip --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] pip not found. Installing...
    python -m ensurepip --upgrade
)

REM Create virtual environment
echo [INFO] Creating virtual environment...
if exist "%SCRIPT_DIR%venv" (
    echo [WARNING] Virtual environment exists, recreating...
    rmdir /s /q "%SCRIPT_DIR%venv"
)
python -m venv "%SCRIPT_DIR%venv"

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call "%SCRIPT_DIR%venv\Scripts\activate.bat"

REM Upgrade pip
echo [INFO] Upgrading pip...
python -m pip install --upgrade pip setuptools wheel

REM Install dependencies
echo [INFO] Installing Python dependencies...
if exist "%SCRIPT_DIR%requirements.txt" (
    pip install -r "%SCRIPT_DIR%requirements.txt"
) else (
    echo [WARNING] requirements.txt not found, installing core packages...
    pip install requests flask flask-cors jinja2 werkzeug paramiko cryptography psutil pyyaml python-dotenv
)

REM Create directories
echo [INFO] Creating application directories...
if not exist "%SCRIPT_DIR%.war_grizzly_v1" mkdir "%SCRIPT_DIR%.war_grizzly_v1"
if not exist "%SCRIPT_DIR%.war_grizzly_v1\phishing_pages" mkdir "%SCRIPT_DIR%.war_grizzly_v1\phishing_pages"
if not exist "%SCRIPT_DIR%.war_grizzly_v1\captured_credentials" mkdir "%SCRIPT_DIR%.war_grizzly_v1\captured_credentials"
if not exist "%SCRIPT_DIR%.war_grizzly_v1\ssh_keys" mkdir "%SCRIPT_DIR%.war_grizzly_v1\ssh_keys"
if not exist "%SCRIPT_DIR%.war_grizzly_v1\traffic_logs" mkdir "%SCRIPT_DIR%.war_grizzly_v1\traffic_logs"
if not exist "%SCRIPT_DIR%.war_grizzly_v1\temp" mkdir "%SCRIPT_DIR%.war_grizzly_v1\temp"
if not exist "%SCRIPT_DIR%.war_grizzly_v1\web_templates" mkdir "%SCRIPT_DIR%.war_grizzly_v1\web_templates"
if not exist "%SCRIPT_DIR%.war_grizzly_v1\sessions" mkdir "%SCRIPT_DIR%.war_grizzly_v1\sessions"
if not exist "%SCRIPT_DIR%.war_grizzly_v1\threat_logs" mkdir "%SCRIPT_DIR%.war_grizzly_v1\threat_logs"
if not exist "%SCRIPT_DIR%.war_grizzly_v1\network_maps" mkdir "%SCRIPT_DIR%.war_grizzly_v1\network_maps"
if not exist "%SCRIPT_DIR%.war_grizzly_v1\reports" mkdir "%SCRIPT_DIR%.war_grizzly_v1\reports"
if not exist "%SCRIPT_DIR%war_grizzly_reports\scans" mkdir "%SCRIPT_DIR%war_grizzly_reports\scans"

REM Create config
echo [INFO] Creating default configuration...
if not exist "%SCRIPT_DIR%.env" (
    (
        echo # WAR-GRIZZLY-V1 Configuration
        echo VERSION=1.0.0
        echo DEBUG=false
        echo LOG_LEVEL=INFO
        echo DATABASE_PATH=.war_grizzly_v1/war_grizzly_v1.db
        echo WEB_HOST=127.0.0.1
        echo WEB_PORT=8080
    ) > "%SCRIPT_DIR%.env"
)

REM Run check
echo [INFO] Running requirements check...
if exist "%SCRIPT_DIR%requirements-check.py" (
    python "%SCRIPT_DIR%requirements-check.py"
)

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║     Installation Complete!                                   ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.
echo To use WAR-GRIZZLY-V1:
echo   1. Activate virtual environment: venv\Scripts\activate.bat
echo   2. Run: python war_grizzly_v1.py
echo.
echo ⚠️  FOR AUTHORIZED SECURITY TESTING ONLY
echo.

pause
