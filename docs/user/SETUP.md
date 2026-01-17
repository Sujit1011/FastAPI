# Setup Guide - Detailed Instructions

Complete setup instructions for all platforms.

---

## Prerequisites

### Required Software

**Python 3.8 or Higher**
```bash
# Check if installed
python --version

# If not installed
# Download from: https://www.python.org/downloads/
```

**Node.js 16 or Higher**
```bash
# Check if installed
node --version
npm --version

# If not installed
# Download from: https://nodejs.org/
```

**Git (Optional)**
```bash
git --version
```

**A Modern Web Browser**
- Chrome, Firefox, Safari, or Edge
- Latest version recommended

---

## Installation Steps

### Step 1: Get the Project

**Option A: Download ZIP**
1. Go to project repository
2. Click "Download ZIP"
3. Extract to desired location

**Option B: Clone with Git**
```bash
git clone <repository-url>
cd FastAPI
```

**Option C: Manual Setup**
1. Create folder: `FastAPI`
2. Copy all project files
3. Navigate to folder

---

### Step 2: Verify Project Structure

Check that you have:
```
FastAPI/
├── backend/
├── frontend/
├── env/             (if exists)
├── start.bat
├── start.sh
├── start.py
├── README.md
└── docs/
```

If not all present, re-download.

---

### Step 3: Run on Your OS

### Windows Setup

```batch
# Open Command Prompt or PowerShell
# Navigate to project folder
cd C:\path\to\FastAPI

# Run start script
start.bat
```

**What happens:**
- Creates virtual environment (first run)
- Installs dependencies
- Opens two terminal windows
- Backend starts on port 8000
- Frontend starts on port 5173

### Mac Setup

```bash
# Open Terminal
# Navigate to project folder
cd /path/to/FastAPI

# Make script executable
chmod +x start.sh

# Run start script
./start.sh
```

**What happens:**
- Creates virtual environment (first run)
- Installs dependencies
- Both services start in background
- Logs appear in terminal

### Linux Setup

```bash
# Open Terminal
# Navigate to project folder
cd /path/to/FastAPI

# Make scripts executable
chmod +x start.sh
chmod +x stop.sh

# Run start script
./start.sh
```

**What happens:**
- Same as Mac
- Tested on Ubuntu, Debian, Fedora

### Alternative: Python Script (All Platforms)

```bash
# Windows, Mac, or Linux
python start.py
```

**What happens:**
- Cross-platform startup
- Creates venv automatically
- Installs dependencies
- Starts both services
- Shows real-time logs

---

## First Run Setup

### What Happens Automatically

1. **Virtual Environment Created**
   - Folder: `env/` or `.venv`
   - Isolated Python environment

2. **Dependencies Installed**
   - Backend: From `backend/requirements.txt`
   - Frontend: From `frontend/package.json`
   - Takes 2-5 minutes on first run

3. **Database Created**
   - File: `backend/test.db`
   - SQLite database
   - Automatically initialized

4. **Services Started**
   - Backend: Port 8000
   - Frontend: Port 5173
   - Ready for use

---

## Verify Installation

### Check Backend

```bash
# Should respond with JSON
curl http://localhost:8000/health

# Or visit in browser
http://localhost:8000/docs
```

### Check Frontend

```bash
# Visit in browser
http://localhost:5173
```

### Check Database

```bash
# Should exist
ls backend/test.db      # Mac/Linux
dir backend\test.db     # Windows
```

---

## Configuration

### Backend Configuration

File: `backend/.env`

```env
DATABASE_URL=sqlite:///./test.db
DEBUG=True
```

**Change database to PostgreSQL:**
```env
DATABASE_URL=postgresql://user:password@localhost:5432/dbname
```

Then:
```bash
pip install psycopg2
```

### Frontend Configuration

File: `frontend/.env` (if needed)

```env
VITE_API_URL=http://localhost:8000
```

---

## Troubleshooting Setup

### "Port already in use"

**Windows:**
```bash
netstat -ano | findstr :8000
netstat -ano | findstr :5173
taskkill /PID <PID> /F
```

**Mac/Linux:**
```bash
lsof -i :8000
lsof -i :5173
kill -9 <PID>
```

### "Python/Node not found"

**Install Python:**
1. Visit https://python.org
2. Download latest stable
3. Run installer
4. Add to PATH

**Install Node.js:**
1. Visit https://nodejs.org
2. Download LTS version
3. Run installer
4. Restart terminal

### "Permission denied"

**Mac/Linux:**
```bash
chmod +x start.sh
chmod +x stop.sh
chmod +x start.py
```

### "Virtual environment issues"

**Recreate venv:**
```bash
# Remove old environment
rm -rf env              # Mac/Linux
rmdir /s env            # Windows

# Create new one
python -m venv env

# Activate
env\Scripts\activate.bat    # Windows
source env/bin/activate     # Mac/Linux

# Install dependencies
pip install -r backend/requirements.txt
```

### "Dependencies won't install"

```bash
# Update pip first
python -m pip install --upgrade pip

# Try again
pip install -r backend/requirements.txt
```

---

## Manual Start (Advanced)

If scripts don't work:

**Terminal 1 - Backend:**
```bash
cd backend
python -m venv env              # Create venv (first time only)
env\Scripts\activate.bat        # Windows
source env/bin/activate         # Mac/Linux
pip install -r requirements.txt
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm install                     # First time only
npm run dev
```

---

## Next Steps After Setup

1. ✅ App is running
2. 📖 Read [User Guide](README.md)
3. 🎯 Try creating items
4. ❓ Check [FAQ](FAQ.md) for questions
5. 🐛 See [Troubleshooting](TROUBLESHOOTING.md) if issues

---

## Getting Help

- **App won't start?** → [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- **Questions?** → [FAQ.md](FAQ.md)
- **Technical details?** → See root README.md
- **Development?** → See docs/ai/README.md

---

**Setup complete! Enjoy the app! 🎉**

Last Updated: January 18, 2026
