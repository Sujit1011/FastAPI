#!/bin/bash

# FastAPI + React Development Server Startup Script for Mac/Linux
# This script starts both backend and frontend servers in the background

set -e

echo ""
echo "============================================"
echo "FastAPI + React Application Starter"
echo "============================================"
echo ""

# Check if backend directory exists
if [ ! -d "backend" ]; then
    echo "[ERROR] backend directory not found"
    exit 1
fi

# Check if frontend directory exists
if [ ! -d "frontend" ]; then
    echo "[ERROR] frontend directory not found"
    exit 1
fi

# Check if virtual environment exists, if not create it
if [ ! -d "env" ]; then
    echo "[INFO] Creating Python virtual environment..."
    python3 -m venv env
fi

# Activate virtual environment
source env/bin/activate

# Install backend dependencies
echo "[INFO] Setting up backend dependencies..."
cd backend
pip install -q -r requirements.txt
cd ..

# Create logs directory
mkdir -p logs

echo ""
echo "[INFO] Starting services..."
echo ""

# Start backend
echo "[STARTING] FastAPI Backend on http://localhost:8000"
cd backend
python main.py > ../logs/backend.log 2>&1 &
BACKEND_PID=$!
echo "[PID: $BACKEND_PID] Backend started in background"
cd ..

# Wait for backend to start
sleep 2

# Start frontend
echo "[STARTING] React Frontend on http://localhost:5173"
cd frontend
npm install --silent >/dev/null 2>&1
npm run dev > ../logs/frontend.log 2>&1 &
FRONTEND_PID=$!
echo "[PID: $FRONTEND_PID] Frontend started in background"
cd ..

echo ""
echo "============================================"
echo "Application Started Successfully!"
echo "============================================"
echo ""
echo "Backend API:  http://localhost:8000"
echo "API Docs:     http://localhost:8000/docs"
echo "Frontend:     http://localhost:5173"
echo ""
echo "Process IDs:"
echo "  Backend:  $BACKEND_PID"
echo "  Frontend: $FRONTEND_PID"
echo ""
echo "View logs:"
echo "  Backend:  tail -f logs/backend.log"
echo "  Frontend: tail -f logs/frontend.log"
echo ""
echo "To stop all servers, run: ./stop.sh"
echo ""
echo "Press Ctrl+C to stop this script (servers will continue running)"
echo "============================================"
echo ""

# Keep script running and display logs
trap 'echo "Script interrupted. Servers still running (PIDs: $BACKEND_PID, $FRONTEND_PID)"; exit 0' INT

# Display combined logs
tail -f logs/backend.log logs/frontend.log 2>/dev/null &
wait
