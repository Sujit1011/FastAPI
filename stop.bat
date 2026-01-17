@echo off
REM Stop all running FastAPI + React servers on Windows

echo.
echo Stopping FastAPI + React servers...
echo.

REM Kill processes running on ports 8000 (backend) and 5173 (frontend)
taskkill /F /IM python.exe /T 2>nul && (
    echo [INFO] FastAPI backend stopped
) || (
    echo [INFO] FastAPI backend not running
)

taskkill /F /IM node.exe /T 2>nul && (
    echo [INFO] React frontend stopped
) || (
    echo [INFO] React frontend not running
)

echo.
echo All servers stopped.
echo.

pause
