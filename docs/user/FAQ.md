# User FAQ - Frequently Asked Questions

Answers to common user questions.

---

## General Questions

### Q: What is this application?
**A:** A task/item management web app built with FastAPI (backend) and React (frontend). You can create, view, edit, and delete items.

### Q: Do I need internet?
**A:** No! The application runs completely locally on your computer. No data is sent anywhere.

### Q: Can multiple people use it at the same time?
**A:** Yes, on the same computer on the local network. The app runs on localhost, so others on your network can access it.

### Q: Is my data secure?
**A:** Your data is stored locally on your computer in `backend/test.db`. It's not sent to any server. As secure as your computer!

### Q: Can I backup my data?
**A:** Yes! Copy the `backend/test.db` file to backup. Copy it back to restore.

---

## Usage Questions

### Q: How do I create an item?
**A:** 
1. Type title in the input field
2. Optionally add description
3. Click "Add Item"
4. Item appears in list

### Q: How do I mark something done?
**A:** Click the checkbox next to the item. It will show as completed.

### Q: How do I remove an item?
**A:** Click the red "Delete" button next to the item.

### Q: Can I edit an item?
**A:** Currently, you can delete and recreate. Edit feature coming soon!

### Q: What if I accidentally delete something?
**A:** It's permanent in this version. Consider it a reminder to click carefully! 😄

### Q: Can I sort or filter items?
**A:** Not yet, but you can delete completed items to keep the list clean.

---

## Technical Questions

### Q: What ports does it use?
**A:** 
- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8000`

Make sure these ports are available!

### Q: Can I access it from another computer?
**A:** 
- Same network: Replace `localhost` with your computer's IP
- Example: `http://192.168.1.100:5173`
- Different network: Not without setup (requires VPN/tunneling)

### Q: What database does it use?
**A:** SQLite (built-in, no setup needed). Uses file: `backend/test.db`

### Q: Can I use PostgreSQL instead?
**A:** Yes! Requires manual setup. See backend configuration in root README.md

### Q: How much storage does it use?
**A:** Very little! Most databases with 1000s of items use < 1 MB.

---

## Troubleshooting Questions

### Q: App shows "Connection refused"
**A:** Backend isn't running. Make sure both services started (check terminal windows).

### Q: I see "Port 8000 already in use"
**A:** Another app is using port 8000. See [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

### Q: The app loaded but buttons don't work
**A:** Try refreshing the page (Ctrl+R or Cmd+R)

### Q: Items don't appear after I add them
**A:** Make sure you clicked "Add Item". Check browser console for errors (F12).

### Q: App suddenly stopped working
**A:** 
1. Refresh browser page
2. Restart the app (stop and run start script again)
3. Check both terminal windows for errors

### Q: Where is my data stored?
**A:** File: `backend/test.db` in project folder

### Q: Can I move the project folder?
**A:** Yes! Just make sure database file (`test.db`) moves with it.

---

## Performance Questions

### Q: Is the app slow?
**A:** Should be instant! If slow:
1. Check your internet (even though you're offline)
2. Try refreshing browser
3. Restart the app
4. Check your computer resources (RAM/CPU)

### Q: How many items can it store?
**A:** Thousands! SQLite handles millions of records. Your computer's storage is the limit.

### Q: Will it get slower as I add more items?
**A:** No significant slowdown until tens of thousands of items.

---

## Stopping & Restarting

### Q: How do I stop the app?
**A:** 
- Windows: Close both terminal windows or run `stop.bat`
- Mac/Linux: Press Ctrl+C or run `./stop.sh`
- Any: Press Ctrl+C in terminal running `python start.py`

### Q: Will data be lost if I stop the app?
**A:** No! Data is saved in database file. Only the running services stop.

### Q: Can I restart without restarting my computer?
**A:** Yes! Just run the start script again.

---

## Advanced Questions

### Q: Can I access the API directly?
**A:** Yes! Visit `http://localhost:8000/docs` when app is running. You'll see all endpoints.

### Q: What are the API endpoints?
**A:**
- GET `/health` - Check if API is running
- GET `/api/items` - Get all items
- POST `/api/items` - Create item
- PUT `/api/items/{id}` - Update item
- DELETE `/api/items/{id}` - Delete item

### Q: Can I use this with a mobile app?
**A:** Currently just a web app. Could be adapted with more development.

### Q: Can I customize the appearance?
**A:** Not through UI currently. Would require code changes.

---

## Deployment Questions

### Q: Can I put this on the internet?
**A:** Possible but requires setup. Not recommended for beginners without security knowledge.

### Q: Can I use this in production?
**A:** This is a demo/learning project. For production, consider:
- Stronger security
- Authentication/login
- Automated backups
- Better database (PostgreSQL)
- Professional hosting

### Q: How do I host it online?
**A:** See root README.md - Deployment Guide section

---

## Getting More Help

### Where to find answers:
1. This FAQ - Most common questions
2. [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - Common problems
3. [SETUP.md](SETUP.md) - Setup issues
4. [README.md](README.md) - General info
5. Root `README.md` - Technical details

### Still have questions?
1. Check terminal output for error messages
2. Read browser console (F12)
3. Try the troubleshooting section
4. Review project documentation

---

## Fun Questions

### Q: Can I use this for production work?
**A:** It's perfect for learning! For real production, add authentication, better database, etc.

### Q: Can I modify the code?
**A:** Yes! All source code is available. See docs/ai/ for development guide.

### Q: Will my data sync across devices?
**A:** Not currently. Each computer has separate database.

### Q: Can I share my database with others?
**A:** You'd need to share the `test.db` file. They'd need to use same app version.

### Q: Is there a mobile version?
**A:** Not yet! The web app is responsive and works on mobile browsers.

---

## Still Confused?

**The fastest way to get help:**
1. Describe what you did
2. Note what happened
3. Check the error message
4. Look it up in [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

**Common first steps:**
- Refresh browser (Ctrl+R)
- Restart the app
- Check both services are running
- Look at terminal output for errors

---

**Last Updated:** January 18, 2026
**Can't find your answer?** Check the [Troubleshooting Guide](TROUBLESHOOTING.md)!
