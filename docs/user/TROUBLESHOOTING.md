# Troubleshooting Guide - Fix Common Problems

Solutions to common issues users encounter.

---

## Quick Troubleshooting Checklist

Before diving into solutions, try these:
- [ ] Refresh browser (Ctrl+R or Cmd+R)
- [ ] Check both terminal windows are running
- [ ] Restart the app (stop and run start script again)
- [ ] Close and reopen browser
- [ ] Check your internet connection (for dependencies)

---

## Startup Issues

### "Port 8000 already in use"

**Problem:** Backend won't start - another app using the port

**Solution:**

**Windows:**
```bash
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

Then restart app.

**Mac/Linux:**
```bash
lsof -i :8000
kill -9 <PID>
```

Then restart app.

---

### "Port 5173 already in use"

**Problem:** Frontend won't start

**Solution:**

**Windows:**
```bash
netstat -ano | findstr :5173
taskkill /PID <PID> /F
```

**Mac/Linux:**
```bash
lsof -i :5173
kill -9 <PID>
```

---

### "Python not found"

**Problem:** `python` command not recognized

**Solution:**
1. Download from https://python.org
2. Run installer
3. **CHECK**: "Add Python to PATH" during install
4. Restart terminal/command prompt
5. Try `python --version`

---

### "npm not found"

**Problem:** `npm` command not recognized

**Solution:**
1. Download Node.js from https://nodejs.org
2. Choose LTS version
3. Run installer
4. Restart terminal/command prompt
5. Try `npm --version`

---

### "Permission denied: start.sh"

**Problem:** Mac/Linux won't run start.sh

**Solution:**
```bash
chmod +x start.sh
chmod +x stop.sh
./start.sh
```

---

## Connection Issues

### "Cannot GET / http://localhost:5173"

**Problem:** Frontend won't load - 404 error

**Solution:**
1. Check terminal shows "VITE ready"
2. Wait 10-15 seconds after starting
3. Hard refresh: Ctrl+Shift+R (Chrome) or Cmd+Shift+R (Mac)
4. Check terminal for errors
5. Restart app

---

### "Connection refused" 

**Problem:** Can't connect to backend or frontend

**Solution:**
1. Make sure start script finished running
2. Check both terminal windows show no errors
3. Wait 5 seconds after "ready" message
4. Check ports: 8000 (backend), 5173 (frontend)
5. Try: http://localhost:8000/health

---

### "API calls fail" (network errors)

**Problem:** Buttons don't work, network errors in console

**Solution:**
1. Refresh page (Ctrl+R)
2. Check browser console (F12 → Console tab)
3. Verify backend is running (look for blue terminal window)
4. Restart both services
5. Try different browser

---

## Data Issues

### "Where is my data?"

**Location:** `backend/test.db`

**Check if file exists:**
```bash
# Mac/Linux
ls -la backend/test.db

# Windows
dir backend\test.db
```

---

### "Data disappeared!"

**Possible causes:**
1. Folder moved without `test.db`
2. File deleted accidentally
3. Ran in different project folder
4. Windows automatic backup deleted it

**Recovery:**
1. Check file still exists: `backend/test.db`
2. Stop app
3. Look for backups of the file
4. If gone: Unfortunately permanent, restart fresh

---

### "Can't add items"

**Problem:** Add button doesn't work

**Solution:**
1. Refresh browser (Ctrl+R)
2. Check browser console (F12) for errors
3. Make sure backend terminal shows "ready"
4. Try simpler item (shorter title)
5. Restart app

---

## Performance Issues

### "App is slow"

**Checklist:**
- [ ] Computer has enough RAM (>512MB free)
- [ ] Disk not full (>500MB free)
- [ ] Close other apps using CPU
- [ ] Check network isn't congested
- [ ] Clear browser cache

**Try:**
```bash
# Close app
# Wait 5 seconds
# Start app again
```

---

### "Lots of items making it slow"

**Solution:**
1. Delete old completed items
2. Clear browser cache
3. Restart browser
4. Restart app

---

## Display Issues

### "Buttons don't show" or "Layout looks broken"

**Solution:**
1. Hard refresh: Ctrl+Shift+R (Windows) or Cmd+Shift+R (Mac)
2. Clear browser cache
3. Try different browser
4. Close and reopen

---

### "Text is too small or too large"

**Solution:**
1. Use browser zoom: Ctrl+Plus / Ctrl+Minus (Windows) or Cmd+Plus / Cmd+Minus (Mac)
2. Zoom reset: Ctrl+0 or Cmd+0
3. Try different browser

---

## Terminal/Log Issues

### "Lots of errors in terminal"

**Check these:**
1. Read the error message carefully
2. Google the error text
3. See if port is already used
4. Check Python/Node version

---

### "Uvicorn won't start"

**Possible fixes:**
1. Check port 8000 not in use
2. Update uvicorn: `pip install --upgrade uvicorn`
3. Check Python version: `python --version` (need 3.8+)

---

### "Vite gives error"

**Possible fixes:**
1. Check Node version: `node --version` (need 16+)
2. Clear cache: `rm -rf frontend/node_modules/.vite`
3. Reinstall: `cd frontend && npm install`

---

## Installation Issues

### "Dependencies won't install"

**Try:**
```bash
# Update pip first
python -m pip install --upgrade pip

# Clear cache
pip cache purge

# Try again
pip install -r backend/requirements.txt
```

---

### "npm install fails"

**Try:**
```bash
# Clear npm cache
npm cache clean --force

# Try again
npm install
```

---

## Database Issues

### "Database file is corrupted"

**Solution:**
1. Stop app
2. Backup current `test.db`
3. Delete `test.db`
4. Restart app (creates new database)

---

### "Can't connect to database"

**Check:**
1. File exists: `backend/test.db`
2. File not locked by another app
3. Permissions allow read/write
4. Disk has free space

---

## Nothing Works?

**Step-by-step debug:**

1. **Verify prerequisites:**
   ```bash
   python --version      # Need 3.8+
   node --version        # Need 16+
   npm --version
   ```

2. **Manual start:**
   ```bash
   cd backend
   python -m venv env
   env\Scripts\activate.bat    # or: source env/bin/activate
   pip install -r requirements.txt
   python main.py
   ```

3. **In new terminal:**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

4. **Check browser:**
   - Frontend: http://localhost:5173
   - Backend: http://localhost:8000/docs
   - Health: http://localhost:8000/health

5. **Check console:**
   - Open browser DevTools (F12)
   - Check Network tab
   - Look for red errors

---

## Still Stuck?

**Information to collect:**
1. What's the error message? (Copy exact text)
2. What did you do when it happened?
3. What OS (Windows/Mac/Linux)?
4. Python version: `python --version`
5. Node version: `node --version`

**Then:**
1. Check browser console (F12)
2. Check terminal output
3. Search for error text online
4. Ask in project discussions

---

## Getting Help

**Resources:**
- FAQ.md - Answers to common questions
- SETUP.md - Setup instructions
- QUICK_START.md - Quick reference
- Root README.md - Technical details

---

**Last Updated:** January 18, 2026
**Can't find your issue?** Try the FAQ section or check terminal output carefully!
