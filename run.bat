@echo off
REM AutoVAPT Windows Runner

echo AutoVAPT Runner
echo ============

REM Check for Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Python 3 not found. Please install Python 3.
    pause
    exit /b
)

REM Setup venv if not exists
if not exist venv (
    echo [*] Creating virtual environment...
    python -m venv venv
)

REM Activate venv
call venv\Scripts\activate.bat

REM Install dependencies
echo [*] Installing dependencies...
pip install -r requirements.txt

REM Run AutoVAPT
echo [*] Running AutoVAPT...
python main.py

echo [+] Done!
pause
