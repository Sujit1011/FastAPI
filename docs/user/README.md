# User Guide - FastAPI + React Application

Welcome! This guide will help you understand and use the FastAPI + React application.

---

## 🎯 Quick Navigation

- **Just want to run it?** → [QUICK_START.md](QUICK_START.md)
- **Setting up for the first time?** → [SETUP.md](SETUP.md)
- **Having problems?** → [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- **Have questions?** → [FAQ.md](FAQ.md)

---

## 📖 What is This?

This is a full-stack web application with:
- **Backend**: FastAPI (Python) REST API
- **Frontend**: React (TypeScript) Web UI
- **Database**: SQLite (local storage)

It provides a simple but complete task/item management system.

---

## ✨ Features

✅ **Create Items** - Add new tasks or items
✅ **View Items** - See all your items in one place
✅ **Mark Complete** - Toggle items as done
✅ **Delete Items** - Remove items you don't need
✅ **Edit Items** - Update titles and descriptions
✅ **Responsive Design** - Works on different screen sizes

---

## 🚀 Getting Started (5 Minutes)

### Step 1: Prerequisites
- Windows, Mac, or Linux computer
- Python 3.8+ (for backend)
- Node.js 16+ (for frontend)
- A modern web browser

### Step 2: Run the Application
Choose one based on your OS:

**Windows:**
```bash
start.bat
```

**Mac/Linux:**
```bash
./start.sh
```

**Any OS:**
```bash
python start.py
```

### Step 3: Open Your Browser
Navigate to: **http://localhost:5173**

### Step 4: Start Using!
- Type an item title
- Click "Add Item"
- See it appear in the list

---

## 🖥️ User Interface

### Main Screen
```
┌─────────────────────────────────┐
│  FastAPI + React App            │
├─────────────────────────────────┤
│ [Item Title Input Field       ] │
│ [Item Description Area        ] │
│ [ Add Item Button ]             │
├─────────────────────────────────┤
│ ☐ Item 1  [Delete]              │
│ ☑ Item 2  [Delete]              │
│ ☐ Item 3  [Delete]              │
└─────────────────────────────────┘
```

### Features Explained
- **Input Field**: Enter item title
- **Checkbox**: Mark item as complete/incomplete
- **Description**: Add optional details
- **Delete Button**: Remove item
- **Completed Items**: Show strikethrough styling

---

## 🔌 What APIs are Being Used?

The frontend communicates with a backend API:

| Action | What Happens |
|--------|--------------|
| Add Item | Sends data to backend, stores in database |
| View Items | Fetches list from backend |
| Mark Complete | Updates status in backend |
| Delete Item | Removes from backend database |

You don't need to worry about this - it happens automatically!

---

## 📊 Data Stored

Each item contains:
- **Title** - The item name (required)
- **Description** - Optional details
- **Completed** - Whether it's done (Yes/No)
- **Created Date** - When it was created
- **Updated Date** - When it was last changed

---

## 🌐 URLs to Know

| URL | Purpose |
|-----|---------|
| http://localhost:5173 | Your app (frontend) |
| http://localhost:8000 | Backend API |
| http://localhost:8000/docs | API documentation (technical) |

---

## 💾 Where is My Data Stored?

- **Local Computer**: `backend/test.db`
- **Format**: SQLite database
- **Scope**: Only on this computer (not cloud)
- **Persistence**: Data stays after restart

---

## ⚙️ System Requirements

### Minimum
- **CPU**: Any modern processor
- **RAM**: 512 MB
- **Storage**: 100 MB
- **Internet**: Not required (runs locally)

### Recommended
- **CPU**: Multi-core processor
- **RAM**: 2+ GB
- **Storage**: 500 MB
- **OS**: Windows 10+, macOS 10.14+, Ubuntu 20.04+

---

## 🔐 Security & Privacy

✅ **Local-Only**: No data sent to internet
✅ **Private**: Only on your computer
✅ **Offline**: Works without internet
✅ **No Tracking**: No analytics or tracking
✅ **No Accounts**: No login required

---

## 🆘 Need Help?

| Issue | Solution |
|-------|----------|
| App won't start | See [QUICK_START.md](QUICK_START.md) |
| Port already in use | See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) |
| Can't connect | Check backend is running |
| Data disappeared | Check `backend/test.db` exists |
| Need more info | See [FAQ.md](FAQ.md) |

---

## 📚 More Information

- [QUICK_START.md](QUICK_START.md) - Get running in 5 minutes
- [SETUP.md](SETUP.md) - Detailed setup instructions
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - Fix common problems
- [FAQ.md](FAQ.md) - Answers to common questions

---

## 🎓 Learning More

After you're comfortable with the app, check out:
- **Backend API Docs**: http://localhost:8000/docs (when running)
- **Project GitHub**: Check the root README.md
- **Development Guide**: See docs/ai/ folder for technical details

---

**Happy using! 🎉**

Last Updated: January 18, 2026
