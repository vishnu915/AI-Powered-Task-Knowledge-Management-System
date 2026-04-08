# Detailed Setup Guide

## System Requirements

- Python 3.9 or higher
- Node.js 16 or higher
- MySQL 8.0 or higher
- 2GB RAM minimum (for AI model)
- 500MB free disk space

## Step-by-Step Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <project-directory>
```

### 2. MySQL Database Setup

#### Option A: Using MySQL Command Line

```bash
mysql -u root -p
```

Then run:
```sql
CREATE DATABASE task_knowledge_db;
CREATE USER 'taskuser'@'localhost' IDENTIFIED BY 'taskpass123';
GRANT ALL PRIVILEGES ON task_knowledge_db.* TO 'taskuser'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

#### Option B: Using MySQL Workbench

1. Open MySQL Workbench
2. Connect to your MySQL server
3. Execute the SQL commands above

### 3. Backend Setup

```bash
cd backend
```

#### Create Virtual Environment

Windows:
```cmd
python -m venv venv
venv\Scripts\activate
```

Linux/Mac:
```bash
python3 -m venv venv
source venv/bin/activate
```

#### Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI and Uvicorn (web framework)
- SQLAlchemy and PyMySQL (database)
- sentence-transformers (AI embeddings)
- FAISS (vector search)
- JWT and security libraries

#### Configure Environment

```bash
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac
```

Edit `.env` file:
```
DATABASE_URL=mysql+pymysql://taskuser:taskpass123@localhost:3306/task_knowledge_db
SECRET_KEY=your-super-secret-key-change-this
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

#### Run Backend

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend will:
- Create all database tables automatically
- Create default admin and user accounts
- Download the AI model (first run only, ~80MB)
- Start the API server on http://localhost:8000

### 4. Frontend Setup

Open a new terminal:

```bash
cd frontend
```

#### Install Dependencies

```bash
npm install
```

This installs:
- React 18
- React Router
- Axios
- Other dependencies

#### Start Frontend

```bash
npm start
```

The frontend will open automatically at http://localhost:3000

## Verification

### 1. Check Backend

Visit http://localhost:8000/docs to see the API documentation

### 2. Check Frontend

Visit http://localhost:3000 and login with:
- Admin: admin@example.com / admin123
- User: user@example.com / user123

### 3. Test Features

1. Login as admin
2. Upload a .txt document
3. Create a task
4. Login as user
5. Search documents
6. Update task status
7. View analytics

## Troubleshooting

### Backend Issues

#### Port 8000 already in use
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

#### Database connection error
- Verify MySQL is running
- Check DATABASE_URL in .env
- Ensure database exists
- Verify user permissions

#### AI model download fails
- Check internet connection
- Ensure sufficient disk space
- Try manual download:
```python
from sentence_transformers import SentenceTransformer
model = SentenceTransformer('all-MiniLM-L6-v2')
```

### Frontend Issues

#### Port 3000 already in use
The app will prompt to use another port (3001)

#### API connection error
- Verify backend is running on port 8000
- Check CORS settings in backend/app/main.py
- Clear browser cache

#### Module not found
```bash
rm -rf node_modules package-lock.json
npm install
```

## Production Deployment

### Backend

1. Set strong SECRET_KEY in .env
2. Use production database
3. Set DEBUG=False
4. Use gunicorn instead of uvicorn:
```bash
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Frontend

```bash
npm run build
```

Serve the `build` folder with nginx or any static server

### Database

1. Regular backups
2. Use connection pooling
3. Enable SSL connections
4. Optimize indexes

## Architecture Overview

### Backend Structure
```
backend/
├── app/
│   ├── api/           # API endpoints (routes)
│   ├── core/          # Configuration, security, database
│   ├── models/        # SQLAlchemy ORM models
│   ├── schemas/       # Pydantic validation schemas
│   ├── services/      # Business logic
│   └── main.py        # Application entry point
```

### Frontend Structure
```
frontend/
├── src/
│   ├── components/    # React components
│   ├── context/       # State management
│   ├── services/      # API integration
│   └── App.js         # Main application
```

### Database Schema

```
roles (id, name)
  ↓
users (id, email, hashed_password, role_id, ...)
  ↓
tasks (id, title, description, status, assigned_to, created_by, ...)
documents (id, filename, content, uploaded_by, ...)
activity_logs (id, user_id, action, details, ...)
search_logs (id, user_id, query, ...)
```

## Key Features Explained

### 1. JWT Authentication
- Token-based authentication
- Secure password hashing with bcrypt
- Role-based access control

### 2. AI Semantic Search
- Uses sentence-transformers for embeddings
- FAISS for efficient similarity search
- Converts text to 384-dimensional vectors
- Finds semantically similar content

### 3. Activity Logging
- Tracks all important actions
- Stored in database
- Displayed in analytics

### 4. Dynamic Filtering
- Query parameters for flexible filtering
- Example: /tasks?status=completed&assigned_to=1

## API Examples

### Login
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@example.com","password":"admin123"}'
```

### Create Task (Admin)
```bash
curl -X POST http://localhost:8000/tasks \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Task","description":"Description","assigned_to":2}'
```

### Search Documents
```bash
curl -X POST http://localhost:8000/search \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"query":"machine learning","top_k":5}'
```

## Support

For issues or questions:
1. Check this guide
2. Review API documentation at /docs
3. Check application logs
4. Verify all services are running
