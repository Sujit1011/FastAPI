#!/bin/bash

# Stop all running FastAPI + React servers
# Works on Mac/Linux

echo ""
echo "Stopping FastAPI + React servers..."
echo ""

# Kill processes running on ports 8000 (backend) and 5173 (frontend)
pkill -f "python.*main.py" 2>/dev/null && echo "[INFO] FastAPI backend stopped" || echo "[INFO] FastAPI backend not running"
pkill -f "npm run dev" 2>/dev/null && echo "[INFO] React frontend stopped" || echo "[INFO] React frontend not running"

echo ""
echo "All servers stopped."
echo ""
