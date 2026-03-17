@echo off
REM Birth & Death Database - Quick Start Script for Windows

echo.
echo ========================================
echo Birth & Death Database Django Project
echo ========================================
echo.

REM Check if .venv exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Check if packages are installed
pip show django >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Start the server
echo.
echo ========================================
echo Starting Django development server...
echo ========================================
echo.
echo Dashboard: http://127.0.0.1:8000/
echo Admin:     http://127.0.0.1:8000/admin/
echo.
echo Admin Credentials:
echo Username: admin
echo Password: admin123
echo.
echo Press CTRL+C to stop the server
echo ========================================
echo.

python manage.py runserver

pause

