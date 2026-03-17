# Birth & Death Database - Quick Start Script for PowerShell

Write-Host ""
Write-Host "========================================"
Write-Host "Birth & Death Database Django Project"
Write-Host "========================================"
Write-Host ""

# Check if .venv exists
if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment..."
    python -m venv .venv
}

# Activate virtual environment
Write-Host "Activating virtual environment..."
& .\.venv\Scripts\Activate.ps1

# Check if packages are installed
$djangoInstalled = pip show django 2>$null
if (-not $djangoInstalled) {
    Write-Host "Installing dependencies..."
    pip install -r requirements.txt
}

# Start the server
Write-Host ""
Write-Host "========================================"
Write-Host "Starting Django development server..."
Write-Host "========================================"
Write-Host ""
Write-Host "Dashboard: http://127.0.0.1:8000/"
Write-Host "Admin:     http://127.0.0.1:8000/admin/"
Write-Host ""
Write-Host "Admin Credentials:"
Write-Host "Username: admin"
Write-Host "Password: admin123"
Write-Host ""
Write-Host "Press CTRL+C to stop the server"
Write-Host "========================================"
Write-Host ""

python manage.py runserver

Read-Host "Press Enter to exit"

