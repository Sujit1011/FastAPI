# Running the FastAPI + React Application

This directory contains multiple scripts to easily start and stop the full-stack application.

## Quick Start

Choose the method that best suits your environment:

### 🪟 Windows Users

**Option 1: Using Batch Script (Recommended)**
```bash
start.bat
```
This opens two separate terminal windows:
- Terminal 1: FastAPI Backend (http://localhost:8000)
- Terminal 2: React Frontend (http://localhost:5173)

To stop: Close both terminal windows or run:
```bash
stop.bat
```

**Option 2: Using Python Script (Cross-platform)**
```bash
python start.py
```
Press Ctrl+C to stop all services.

---

### 🍎 Mac/Linux Users

**Option 1: Using Shell Script (Recommended)**
```bash
chmod +x start.sh stop.sh
./start.sh
```
This starts both services in the background with logging.

To stop:
```bash
./stop.sh
```

**Option 2: Using Python Script (Cross-platform)**
```bash
python3 start.py
```
Press Ctrl+C to stop all services.

---

## Available Scripts

### `start.bat` (Windows)
- Opens backend in a new terminal window
- Opens frontend in a new terminal window
- Automatically installs dependencies
- Shows useful URLs and information

**Usage:**
```bash
start.bat
```

---

### `start.sh` (Mac/Linux)
- Starts both services in the background
- Creates a logs directory with separate log files
- Displays combined logs in real-time
- Handles graceful shutdown

**Usage:**
```bash
chmod +x start.sh
./start.sh
```

**View Logs:**
```bash
tail -f logs/backend.log
tail -f logs/frontend.log
```

---

### `start.py` (Cross-platform)
- Works on Windows, Mac, and Linux
- Pure Python implementation
- Creates logs in `logs/` directory
- Monitors process health
- Proper signal handling

**Usage:**
```bash
python start.py      # Windows
python3 start.py     # Mac/Linux
```

**Features:**
- Automatic virtual environment setup
- Dependency installation
- Real-time process monitoring
- Graceful shutdown with Ctrl+C
- Detailed logging

---

### `stop.bat` (Windows)
- Terminates Python processes (backend)
- Terminates Node.js processes (frontend)
- Safe cleanup

**Usage:**
```bash
stop.bat
```

---

### `stop.sh` (Mac/Linux)
- Kills FastAPI backend process
- Kills React frontend process
- Safe cleanup

**Usage:**
```bash
chmod +x stop.sh
./stop.sh
```

---

## URLs & Endpoints

Once started, access the application at:

| Service | URL | Purpose |
|---------|-----|---------|
| Frontend | http://localhost:5173 | React Web Application |
| Backend | http://localhost:8000 | FastAPI Server |
| API Docs | http://localhost:8000/docs | Swagger UI (Interactive) |
| ReDoc | http://localhost:8000/redoc | Alternative API Documentation |

---

## Troubleshooting

### Ports Already in Use

**Windows:**
```bash
REM Find process on port 8000
netstat -ano | findstr :8000

REM Kill the process
taskkill /PID <PID> /F

REM Find process on port 5173
netstat -ano | findstr :5173

REM Kill the process
taskkill /PID <PID> /F
```

**Mac/Linux:**
```bash
# Find processes
lsof -i :8000
lsof -i :5173

# Kill by port
kill -9 $(lsof -t -i:8000)
kill -9 $(lsof -t -i:5173)
```

### Virtual Environment Issues (Python)

**Windows:**
```bash
python -m venv env
env\Scripts\activate.bat
pip install -r backend/requirements.txt
```

**Mac/Linux:**
```bash
python3 -m venv env
source env/bin/activate
pip install -r backend/requirements.txt
```

### Node.js Dependencies Issues

```bash
cd frontend
npm install
cd ..
```

### Backend Won't Start

```bash
cd backend
python main.py
```
Check for error messages. Ensure Python 3.8+ is installed.

### Frontend Won't Start

```bash
cd frontend
npm install
npm run dev
```
Check for error messages. Ensure Node.js 16+ is installed.

---

## Manual Start (Advanced)

If you prefer to start services manually:

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm install
npm run dev
```

---

## Environment Variables

Backend configuration is in `backend/.env`:
```env
DATABASE_URL=sqlite:///./test.db
DEBUG=True
```

To use PostgreSQL, update the `DATABASE_URL`:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/dbname
```

---

## Production Deployment

For production deployment, do NOT use these scripts. Instead:

**Backend:**
```bash
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker backend.main:app
```

**Frontend:**
```bash
cd frontend
npm run build
# Serve the dist/ folder with nginx or similar
```

---

## Getting Help

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Vite Documentation](https://vitejs.dev/)

For issues with the application itself, check [README.md](./README.md) or [SETUP_COMPLETE.md](./SETUP_COMPLETE.md).
