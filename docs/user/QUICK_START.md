# Quick Start - 5 Minute Setup

Get the app running in just 5 minutes!

---

## ⚡ Super Quick (60 Seconds)

### Windows
```bash
start.bat
```

### Mac/Linux
```bash
./start.sh
```

### Any OS
```bash
python start.py
```

Then open: **http://localhost:5173**

---

## 📋 Step-by-Step Setup (5 Minutes)

### Prerequisites Check
- ✅ Do you have Python? → Type `python --version`
- ✅ Do you have Node.js? → Type `node --version`
- ✅ Do you have a web browser? → You're reading this!

If any are missing, install from:
- Python: https://python.org
- Node.js: https://nodejs.org

---

### Step 1: Choose Your Platform

**Windows Users**
1. Open Command Prompt or PowerShell
2. Navigate to project: `cd "path\to\FastAPI"`
3. Run: `start.bat`
4. Two terminal windows will open

**Mac/Linux Users**
1. Open Terminal
2. Navigate to project: `cd /path/to/FastAPI`
3. Run: `chmod +x start.sh && ./start.sh`
4. Both services start in background

**Any OS (Recommended)**
1. Open Terminal/Command Prompt
2. Navigate to project folder
3. Run: `python start.py`
4. Press Ctrl+C to stop

---

### Step 2: Wait for Startup

You'll see messages like:
```
INFO: Uvicorn running on http://0.0.0.0:8000
VITE v5.4.21 ready in 326 ms
➜ Local: http://localhost:5173/
```

Wait 10-15 seconds for full startup.

---

### Step 3: Open Browser

Navigate to: **http://localhost:5173**

You should see the app!

---

### Step 4: Try Creating an Item

1. Type in the title box: "My First Item"
2. Click "Add Item"
3. See it appear in the list!
4. Try marking it complete (checkbox)
5. Try deleting it

---

## 🎉 You're Done!

The app is running and working!

---

## 🛑 Stopping the App

### Windows
- Close both terminal windows, or
- Run `stop.bat`

### Mac/Linux
- Press Ctrl+C in terminal, or
- Run `./stop.sh`

### Any OS
- Press Ctrl+C in terminal

---

## 🔧 Troubleshooting

### "Port already in use"
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux
lsof -i :8000
kill -9 <PID>
```

### "Python not found"
→ Install Python: https://python.org

### "npm not found"
→ Install Node.js: https://nodejs.org

### "Can't connect to localhost"
→ Make sure you ran the start script
→ Check no firewall is blocking it

---

## ✅ Verify It's Working

Check these URLs:
- http://localhost:5173 - Frontend ✅
- http://localhost:8000 - Backend ✅
- http://localhost:8000/docs - API docs ✅

All should show content or API documentation.

---

## 📚 Next Steps

Now that it's running:
- Explore the [User Guide](README.md)
- Check [FAQ.md](FAQ.md) for common questions
- See [SETUP.md](SETUP.md) for detailed setup
- See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) if issues

---

**That's it! You're ready to go! 🚀**

Last Updated: January 18, 2026
