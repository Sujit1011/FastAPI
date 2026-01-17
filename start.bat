@echo off
REM FastAPI + React Development Server Startup Script for Windows
REM This script starts both backend and frontend servers in separate terminal windows

setlocal enabledelayedexpansion

echo.
echo ============================================
echo FastAPI + React Application Starter
echo ============================================
echo.

REM Check if backend directory exists
if not exist "backend" (
    echo [ERROR] backend directory not found
    pause
    exit /b 1
)

REM Check if frontend directory exists
if not exist "frontend" (
    echo [ERROR] frontend directory not found
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "env" (
    echo [INFO] Creating Python virtual environment...
    python -m venv env
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment and install backend dependencies
echo [INFO] Setting up backend dependencies...
call env\Scripts\activate.bat
cd backend
pip install -q -r requirements.txt 2>nul
cd ..

echo.
echo [INFO] Starting services...
echo.

REM Start backend in a new terminal window
echo [STARTING] FastAPI Backend on http://localhost:8000
start "FastAPI Backend" cmd /k "cd backend && call ..\env\Scripts\activate.bat && python main.py"

REM Wait a moment for backend to start
timeout /t 2 /nobreak

REM Start frontend in a new terminal window
echo [STARTING] React Frontend on http://localhost:5173
start "React Frontend" cmd /k "cd frontend && npm install --silent && npm run dev"

echo.
echo ============================================
echo Application Started Successfully!
echo ============================================
echo.
echo Backend API:  http://localhost:8000
echo API Docs:     http://localhost:8000/docs
echo Frontend:     http://localhost:5173
echo.
echo Two terminal windows have been opened:
echo   1. Backend (FastAPI) - Terminal 1
echo   2. Frontend (React)  - Terminal 2
echo.
echo Close each terminal window to stop that service.
echo Press any key to close this window...
echo ============================================
echo.

pause
