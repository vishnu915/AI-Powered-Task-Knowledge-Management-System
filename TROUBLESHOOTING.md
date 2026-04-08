# Troubleshooting Guide

## Common Issues and Solutions

### Backend Issues

#### 1. Database Connection Error

**Error**: `Can't connect to MySQL server`

**Solutions**:
```bash
# Check if MySQL is running
# Windows
net start MySQL80

# Linux/Mac
sudo systemctl status mysql
sudo service mysql status

# Verify credentials in .env file
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/task_knowledge_db

# Test connection
mysql -u root -p
USE task_knowledge_db;
```

#### 2. Module Not Found Error

**Error**: `ModuleNotFoundError: No module named 'fastapi'`

**Solution**:
```bash
# Ensure virtual environment is activated
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### 3. Port Already in Use

**Error**: `Address already in use: 8000`

**Solution**:
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9

# Or use different port
uvicorn app.main:app --reload --port 8001
```

#### 4. Database Tables Not Created

**Error**: `Table 'task_knowledge_db.users' doesn't exist`

**Solution**:
```python
# Tables are created automatically on startup
# If not working, manually create:
from app.core.database import engine, Base
from app.models import user, role, task, document, activity_log, search_log

Base.metadata.create_all(bind=engine)
```

#### 5. JWT Token Error

**Error**: `Invalid authentication credentials`

**Solutions**:
- Check if token is expired (24 hours default)
- Verify SECRET_KEY in .env matches
- Ensure Authorization header format: `Bearer {token}`
- Re-login to get new token

#### 6. AI Model Download Fails

**Error**: `Connection timeout downloading model`

**Solutions**:
```bash
# Manual download
python
>>> from sentence_transformers import SentenceTransformer
>>> model = SentenceTransformer('all-MiniLM-L6-v2')

# Check internet connection
# Check firewall settings
# Ensure sufficient disk space (500MB)
```

#### 7. FAISS Index Error

**Error**: `Index is empty` or `FAISS error`

**Solution**:
```bash
# Delete old index files
rm faiss_index.bin documents.pkl

# Restart backend (will rebuild index)
# Upload documents again if needed
```

#### 8. Permission Denied Error

**Error**: `403 Forbidden`

**Solutions**:
- Check user role (admin vs user)
- Verify token is valid
- Ensure endpoint allows your role
- Check if you're accessing correct endpoint

### Frontend Issues

#### 1. Cannot Connect to Backend

**Error**: `Network Error` or `ERR_CONNECTION_REFUSED`

**Solutions**:
```bash
# Verify backend is running
curl http://localhost:8000

# Check CORS settings in backend/app/main.py
allow_origins=["http://localhost:3000"]

# Clear browser cache
# Try incognito mode
```

#### 2. Module Not Found

**Error**: `Module not found: Can't resolve 'react'`

**Solution**:
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

#### 3. Port 3000 Already in Use

**Error**: `Port 3000 is already in use`

**Solution**:
```bash
# React will prompt to use 3001
# Or kill process on 3000

# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:3000 | xargs kill -9
```

#### 4. Login Not Working

**Symptoms**: Login button does nothing or shows error

**Solutions**:
- Check browser console for errors
- Verify backend is running
- Check API URL in `frontend/src/services/api.js`
- Try default credentials:
  - admin@example.com / admin123
  - user@example.com / user123

#### 5. Token Not Persisting

**Symptoms**: Logged out after refresh

**Solutions**:
- Check browser localStorage
- Verify AuthContext is wrapping App
- Check for JavaScript errors in console
- Clear browser cache and cookies

#### 6. File Upload Not Working

**Symptoms**: Upload button does nothing

**Solutions**:
- Check file type (.txt only)
- Verify you're logged in as admin
- Check browser console for errors
- Verify backend uploads/ directory exists

### Database Issues

#### 1. Cannot Create Database

**Error**: `Access denied for user`

**Solution**:
```sql
-- Login as root
mysql -u root -p

-- Grant privileges
GRANT ALL PRIVILEGES ON task_knowledge_db.* TO 'username'@'localhost';
FLUSH PRIVILEGES;
```

#### 2. Foreign Key Constraint Error

**Error**: `Cannot add or update a child row`

**Solution**:
- Ensure referenced records exist
- Check role_id exists in roles table
- Verify user_id exists when creating tasks
- Check data integrity

#### 3. Slow Queries

**Symptoms**: API responses are slow

**Solutions**:
```sql
-- Check indexes
SHOW INDEX FROM tasks;

-- Add indexes if missing
CREATE INDEX idx_status ON tasks(status);
CREATE INDEX idx_assigned_to ON tasks(assigned_to);

-- Analyze query performance
EXPLAIN SELECT * FROM tasks WHERE status = 'pending';
```

### Installation Issues

#### 1. Python Version Too Old

**Error**: `Python 3.9+ required`

**Solution**:
```bash
# Download Python 3.9+ from python.org
# Or use pyenv

# Verify version
python --version
python3 --version
```

#### 2. MySQL Not Installed

**Solution**:
```bash
# Windows: Download from mysql.com
# Mac: brew install mysql
# Linux: sudo apt-get install mysql-server

# Start MySQL
# Windows: Services → MySQL → Start
# Mac: brew services start mysql
# Linux: sudo systemctl start mysql
```

#### 3. Node.js Not Installed

**Solution**:
```bash
# Download from nodejs.org
# Or use nvm

# Verify installation
node --version
npm --version
```

### Runtime Issues

#### 1. High Memory Usage

**Symptoms**: System slows down

**Solutions**:
- AI model uses ~500MB RAM (normal)
- Close other applications
- Increase system RAM
- Consider using smaller model

#### 2. Search Returns No Results

**Symptoms**: Search always returns empty

**Solutions**:
- Verify documents are uploaded
- Check FAISS index exists
- Restart backend to rebuild index
- Check search query is not empty

#### 3. Tasks Not Showing

**Symptoms**: Task list is empty

**Solutions**:
- Create tasks as admin first
- Check if filtered (remove filters)
- Verify database has tasks
- Check user permissions

### Development Issues

#### 1. Hot Reload Not Working

**Backend**:
```bash
# Ensure --reload flag is used
uvicorn app.main:app --reload
```

**Frontend**:
```bash
# React hot reload should work by default
# If not, restart: npm start
```

#### 2. Environment Variables Not Loading

**Solution**:
```bash
# Verify .env file exists in backend/
# Check file name is exactly ".env"
# Restart backend after changes
# Don't commit .env to git
```

#### 3. CORS Errors

**Error**: `Access-Control-Allow-Origin`

**Solution**:
```python
# In backend/app/main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Add your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Debugging Tips

### Backend Debugging

1. **Check Logs**:
```bash
# Backend logs show in terminal
# Look for error messages and stack traces
```

2. **Use API Documentation**:
```
http://localhost:8000/docs
# Test endpoints directly
```

3. **Database Inspection**:
```sql
mysql -u root -p task_knowledge_db

-- Check data
SELECT * FROM users;
SELECT * FROM tasks;
SELECT * FROM documents;
```

4. **Python Debugger**:
```python
# Add breakpoints
import pdb; pdb.set_trace()
```

### Frontend Debugging

1. **Browser Console**:
- F12 → Console tab
- Check for JavaScript errors
- View network requests

2. **Network Tab**:
- F12 → Network tab
- Check API calls
- Verify request/response

3. **React DevTools**:
- Install React DevTools extension
- Inspect component state
- Check context values

### Common Error Messages

| Error | Meaning | Solution |
|-------|---------|----------|
| 401 Unauthorized | Invalid/missing token | Re-login |
| 403 Forbidden | Insufficient permissions | Check role |
| 404 Not Found | Resource doesn't exist | Verify ID |
| 422 Unprocessable Entity | Invalid input | Check request body |
| 500 Internal Server Error | Backend error | Check logs |

## Getting Help

1. **Check Documentation**:
   - README.md
   - SETUP_GUIDE.md
   - TECHNICAL_DOCUMENTATION.md

2. **Review Code**:
   - Check similar working examples
   - Review error messages carefully

3. **Test Incrementally**:
   - Test each component separately
   - Verify backend before frontend
   - Check database before API

4. **Clean Start**:
```bash
# Backend
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Frontend
rm -rf node_modules package-lock.json
npm install

# Database
DROP DATABASE task_knowledge_db;
CREATE DATABASE task_knowledge_db;
```

## Prevention Tips

1. **Always activate virtual environment** before running backend
2. **Keep dependencies updated** but test after updates
3. **Backup database** before major changes
4. **Use version control** (git) to track changes
5. **Test in development** before deploying
6. **Monitor logs** for early warning signs
7. **Document custom changes** for future reference

## Still Having Issues?

1. Check if issue is reproducible
2. Note exact error message
3. Check which component fails (frontend/backend/database)
4. Review recent changes
5. Try with default configuration
6. Check system requirements are met
