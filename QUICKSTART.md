# Quick Start Guide - 5 Minutes to Running

This guide gets you up and running in the fastest way possible.

## Prerequisites Check (1 minute)

Run this command:
```bash
python check_requirements.py
```

If anything is missing, install it first. Otherwise, continue!

## Setup (3 minutes)

### Step 1: Database (30 seconds)
```bash
# Open MySQL command line
mysql -u root -p

# Run these commands
CREATE DATABASE task_knowledge_db;
EXIT;
```

### Step 2: Backend (1 minute)
```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies (this takes ~1 minute)
pip install -r requirements.txt

# Create .env file
copy .env.example .env    # Windows
cp .env.example .env      # Linux/Mac

# Edit .env and update DATABASE_URL if needed
```

### Step 3: Frontend (1 minute)
```bash
# Open new terminal
cd frontend

# Install dependencies (this takes ~1 minute)
npm install
```

## Run (1 minute)

### Terminal 1 - Backend
```bash
cd backend
venv\Scripts\activate    # Windows
source venv/bin/activate # Linux/Mac
uvicorn app.main:app --reload
```

Wait for: "Application startup complete"

### Terminal 2 - Frontend
```bash
cd frontend
npm start
```

Browser opens automatically at http://localhost:3000

## Login & Test (30 seconds)

1. **Login as Admin**
   - Email: `admin@example.com`
   - Password: `admin123`

2. **Upload a Document**
   - Go to Documents
   - Upload `sample_documents/machine_learning.txt`

3. **Try AI Search**
   - Go to Search
   - Search for: "machine learning"
   - See AI-powered results!

4. **Create a Task**
   - Go to Tasks
   - Click "Create Task"
   - Assign to user ID: 2

5. **View Analytics**
   - Go to Analytics
   - See statistics

## Done! 🎉

You now have a fully functional AI-powered task management system running!

## What's Next?

- **Explore Features**: Try all the menu items
- **Login as User**: user@example.com / user123
- **Read Docs**: Check [INDEX.md](INDEX.md) for all documentation
- **API Docs**: Visit http://localhost:8000/docs

## Troubleshooting

### Backend won't start
```bash
# Check if MySQL is running
# Check .env file has correct DATABASE_URL
# Check if port 8000 is free
```

### Frontend won't start
```bash
# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

### Can't login
- Use exact credentials: admin@example.com / admin123
- Check backend is running
- Check browser console for errors

### Search returns nothing
- Upload documents first
- Wait for backend to process (check terminal)
- Try again

## Quick Commands Reference

```bash
# Start backend (Windows)
cd backend && venv\Scripts\activate && uvicorn app.main:app --reload

# Start backend (Linux/Mac)
cd backend && source venv/bin/activate && uvicorn app.main:app --reload

# Start frontend
cd frontend && npm start

# Check backend health
curl http://localhost:8000

# Check API docs
# Open: http://localhost:8000/docs
```

## Default Accounts

| Role  | Email                | Password  | Can Do                           |
|-------|---------------------|-----------|----------------------------------|
| Admin | admin@example.com   | admin123  | Everything                       |
| User  | user@example.com    | user123   | View tasks, search, update status|

## Key URLs

| Service          | URL                          |
|------------------|------------------------------|
| Frontend         | http://localhost:3000        |
| Backend API      | http://localhost:8000        |
| API Docs         | http://localhost:8000/docs   |

## Sample Test Flow

1. **Admin Flow** (2 minutes)
   - Login as admin
   - Upload all 3 sample documents
   - Create 2-3 tasks
   - Assign to user (ID: 2)
   - View analytics

2. **User Flow** (2 minutes)
   - Logout
   - Login as user
   - View assigned tasks
   - Update task status
   - Search documents
   - View analytics

3. **AI Search Test** (1 minute)
   - Search: "machine learning algorithms"
   - Search: "python web frameworks"
   - Search: "database relationships"
   - Notice semantic understanding!

## Performance Notes

- First startup: ~10 seconds (downloads AI model)
- Subsequent startups: ~2 seconds
- Search queries: <100ms
- API responses: <200ms

## What You Just Built

✅ Full-stack web application
✅ JWT authentication
✅ Role-based access control
✅ MySQL database with relationships
✅ AI-powered semantic search
✅ Task management system
✅ Document management
✅ Activity logging
✅ Analytics dashboard

## Need More Help?

- **Full Setup**: [SETUP_GUIDE.md](SETUP_GUIDE.md)
- **Troubleshooting**: [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- **All Docs**: [INDEX.md](INDEX.md)
- **Features**: [FEATURES.md](FEATURES.md)
- **API Reference**: [API_REFERENCE.md](API_REFERENCE.md)

---

**Congratulations!** You've successfully set up and tested an AI-powered task management system in under 5 minutes! 🚀
