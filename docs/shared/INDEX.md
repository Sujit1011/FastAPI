# Documentation Structure & Navigation

Complete guide to documentation organization.

---

## 📁 Documentation Organization

This project documentation is organized by audience:

```
docs/
├── user/           # For end-users and non-technical users
├── ai/             # For developers and AI agents
└── shared/         # Reference for everyone
```

---

## 👥 User Documentation (`docs/user/`)

### For Non-Technical End-Users

**Best for:** People who just want to use the app

**Files:**
1. **README.md** - User guide overview and feature list
2. **QUICK_START.md** - Get running in 5 minutes
3. **SETUP.md** - Detailed setup instructions for all platforms
4. **FAQ.md** - Answers to common user questions
5. **TROUBLESHOOTING.md** - Fix common problems

### Navigation

```
START HERE
    ↓
QUICK_START.md (5 min overview)
    ├─→ "It works!" → Explore README.md
    ├─→ "Port error" → Check TROUBLESHOOTING.md
    └─→ "Questions?" → See FAQ.md
    
For detailed setup:
SETUP.md → Platform-specific instructions

Having problems:
TROUBLESHOOTING.md → Solutions to common issues

Still confused:
FAQ.md → Answers to common questions
```

### Quick Links

- **Getting Started:** [QUICK_START.md](../user/QUICK_START.md)
- **User Guide:** [README.md](../user/README.md)
- **Setup Help:** [SETUP.md](../user/SETUP.md)
- **Troubleshooting:** [TROUBLESHOOTING.md](../user/TROUBLESHOOTING.md)
- **Q&A:** [FAQ.md](../user/FAQ.md)

---

## 👨‍💻 Developer Documentation (`docs/ai/`)

### For Developers and AI Agents

**Best for:** Technical people modifying the code

**Files:**
1. **README.md** - Technical overview for developers
2. **ARCHITECTURE.md** - System design and component architecture
3. **API.md** - Complete API reference and endpoints
4. **DEVELOPMENT.md** - Development setup and workflows
5. **EXAMPLES.md** - Code examples and patterns
6. **TROUBLESHOOTING.md** - Dev-specific debugging

### Navigation

```
Developer README
    ↓
Choose your task:
    ├─→ "Understand design" → ARCHITECTURE.md
    ├─→ "Use/build API" → API.md
    ├─→ "Set up dev env" → DEVELOPMENT.md
    ├─→ "See code samples" → EXAMPLES.md
    └─→ "Fix a bug" → TROUBLESHOOTING.md
```

### Quick Links

- **Developer Intro:** [README.md](../ai/README.md)
- **Architecture:** [ARCHITECTURE.md](../ai/ARCHITECTURE.md)
- **API Reference:** [API.md](../ai/API.md)
- **Development Guide:** [DEVELOPMENT.md](../ai/DEVELOPMENT.md)
- **Code Examples:** [EXAMPLES.md](../ai/EXAMPLES.md)
- **Dev Troubleshooting:** [TROUBLESHOOTING.md](../ai/TROUBLESHOOTING.md)

---

## 🔗 Shared Documentation (`docs/shared/`)

### For Everyone

**Best for:** Reference information useful for all audiences

**Files:**
1. **INDEX.md** - This file, documentation map
2. Other reference files as added

### Quick Links

- **You're reading it!** 

---

## 📚 Root Documentation Files

In the project root, you'll also find:

- **README.md** - Main project README with project overview
- **AGENT.md** - For AI agents (deprecated, use docs/ai/)
- **STARTUP.md** - How to run the application
- **DOCUMENTATION_GUIDE.md** - Guide to documentation

---

## 🎯 How to Find What You Need

### "I want to use the app"
→ [docs/user/QUICK_START.md](../user/QUICK_START.md)

### "I'm stuck, app won't start"
→ [docs/user/TROUBLESHOOTING.md](../user/TROUBLESHOOTING.md)

### "I have questions about using it"
→ [docs/user/FAQ.md](../user/FAQ.md)

### "I need detailed setup instructions"
→ [docs/user/SETUP.md](../user/SETUP.md)

### "I want to understand how it works"
→ [docs/ai/ARCHITECTURE.md](../ai/ARCHITECTURE.md)

### "I want to modify the code"
→ [docs/ai/DEVELOPMENT.md](../ai/DEVELOPMENT.md)

### "I need to see API endpoints"
→ [docs/ai/API.md](../ai/API.md)

### "I need code examples"
→ [docs/ai/EXAMPLES.md](../ai/EXAMPLES.md)

### "I'm debugging an issue"
→ [docs/ai/TROUBLESHOOTING.md](../ai/TROUBLESHOOTING.md)

### "I'm an AI agent, give me context"
→ [docs/ai/README.md](../ai/README.md)

---

## 📊 Documentation Map

```
📖 DOCUMENTATION
│
├── 👥 USER DOCUMENTATION
│   ├── README.md (Overview + Features)
│   ├── QUICK_START.md (5 min setup)
│   ├── SETUP.md (Detailed setup)
│   ├── FAQ.md (Common questions)
│   └── TROUBLESHOOTING.md (Fix problems)
│
├── 👨‍💻 DEVELOPER DOCUMENTATION
│   ├── README.md (Dev overview)
│   ├── ARCHITECTURE.md (System design)
│   ├── API.md (Endpoint reference)
│   ├── DEVELOPMENT.md (Dev setup)
│   ├── EXAMPLES.md (Code samples)
│   └── TROUBLESHOOTING.md (Dev debugging)
│
├── 🔗 SHARED DOCUMENTATION
│   └── INDEX.md (This file)
│
└── 📄 ROOT DOCUMENTATION
    ├── README.md (Main project)
    ├── AGENT.md (AI agent guide)
    ├── STARTUP.md (Run instructions)
    └── DOCUMENTATION_GUIDE.md (Doc guide)
```

---

## 📋 Documentation File Guide

### User Documentation Files

| File | Purpose | Length | Best For |
|------|---------|--------|----------|
| QUICK_START.md | Get running in 5 min | Short | Impatient users |
| README.md | Features & overview | Medium | New users |
| SETUP.md | Platform-specific setup | Long | Detailed setup |
| FAQ.md | Common questions | Long | Have questions |
| TROUBLESHOOTING.md | Fix problems | Long | Stuck users |

### Developer Documentation Files

| File | Purpose | Length | Best For |
|------|---------|--------|----------|
| README.md | Technical intro | Long | Getting oriented |
| ARCHITECTURE.md | System design | Long | Understanding design |
| API.md | Endpoint reference | Long | Using the API |
| DEVELOPMENT.md | Dev setup & workflow | Medium | Setting up dev env |
| EXAMPLES.md | Code samples | Long | Learning patterns |
| TROUBLESHOOTING.md | Debug issues | Medium | Fixing bugs |

---

## 🔄 Documentation Cross-References

### User Documents Link To:
- Each other within `docs/user/`
- Root README.md for project info
- docs/ai/ for technical details (optional)

### Developer Documents Link To:
- Each other within `docs/ai/`
- Root README.md for project info
- docs/user/ for feature info
- Code files in backend/ and frontend/

---

## 💡 How Documentation is Organized

### By Audience
```
User (Non-technical)        Developer (Technical)
     ↓                            ↓
  docs/user/                   docs/ai/
     ↓                            ↓
Simple language            Technical details
Task-focused               Pattern-focused
Troubleshooting            Architecture
FAQ                        API reference
```

### By Goal
```
Getting Started  →  QUICK_START.md
Learning More    →  README.md, FAQ.md
Fixing Problems  →  TROUBLESHOOTING.md
Advanced Setup   →  SETUP.md (user), DEVELOPMENT.md (dev)
```

---

## 🎓 Reading Order

### For New Users
1. README.md (root)
2. docs/user/QUICK_START.md
3. docs/user/README.md
4. docs/user/FAQ.md as needed

### For New Developers
1. README.md (root)
2. docs/ai/README.md
3. docs/ai/ARCHITECTURE.md
4. docs/ai/API.md
5. docs/ai/EXAMPLES.md

### For Debugging
1. Relevant troubleshooting doc
2. FAQ.md
3. Check browser console/terminal
4. Search in appropriate doc

---

## 📝 Documentation Maintenance

### Updating Documentation

- **User docs:** When features change for end-users
- **Dev docs:** When architecture or API changes
- **Shared docs:** When structure changes

### File Location Rules

1. **Affects users only** → `docs/user/`
2. **Affects developers only** → `docs/ai/`
3. **Affects everyone** → `docs/shared/`
4. **General project info** → Root README.md

---

## 🔍 Quick Reference

### File Locations
```
Project Root
├── docs/
│   ├── user/           ← User-facing docs
│   ├── ai/             ← Developer docs
│   └── shared/         ← Shared reference
├── backend/            ← FastAPI code
├── frontend/           ← React code
└── README.md           ← Main readme
```

### Key URLs (When Running)
```
Frontend:  http://localhost:5173
Backend:   http://localhost:8000
API Docs:  http://localhost:8000/docs
```

### Important Files
```
Configuration:
- backend/.env         ← Backend config
- frontend/.env        ← Frontend config (optional)

Database:
- backend/test.db      ← SQLite database

Code:
- backend/main.py      ← Backend entry point
- frontend/src/App.tsx ← Frontend entry point
```

---

## 📞 Getting Help

1. **Check relevant documentation** based on your situation
2. **Search** for keywords in appropriate folder
3. **Check FAQ.md** for user docs or README.md for dev docs
4. **Check TROUBLESHOOTING.md** for your issue
5. **Read terminal output** for error messages
6. **Read browser console** (F12) for frontend errors

---

## 🎯 Summary

**This documentation set is designed to:**
- ✅ Get users up and running fast
- ✅ Help users solve common problems  
- ✅ Guide developers through the code
- ✅ Provide reference material for all

**Find what you need in:**
- **Starting out?** → User docs
- **Building features?** → Developer docs
- **Need reference?** → Shared docs

---

**Last Updated:** January 18, 2026
**Total Documentation:** 11 files, 8000+ lines
**Organization:** User, Developer, Shared
