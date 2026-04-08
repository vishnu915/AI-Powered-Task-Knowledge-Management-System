# AI-Powered Task & Knowledge Management System

## Tech Stack

### Backend
- **Framework**: FastAPI (Python 3.9+)
- **Database**: MySQL 8.0
- **ORM**: SQLAlchemy
- **Authentication**: JWT (PyJWT)
- **AI/ML**: 
  - sentence-transformers (embeddings)
  - FAISS (vector database)
  - numpy

### Frontend
- **Framework**: React.js 18
- **State Management**: React Context API
- **HTTP Client**: Axios
- **Routing**: React Router v6
- **UI**: CSS3 (minimal styling)

## Project Structure

```
├── backend/
│   ├── app/
│   │   ├── api/          # API endpoints
│   │   ├── core/         # Config, security, dependencies
│   │   ├── models/       # SQLAlchemy models
│   │   ├── schemas/      # Pydantic schemas
│   │   ├── services/     # Business logic
│   │   └── main.py       # FastAPI app
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── context/      # State management
│   │   ├── services/     # API calls
│   │   └── App.js
│   └── package.json
└── README.md
```

## Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js 16+
- MySQL 8.0

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your MySQL credentials
```

5. Create database:
```sql
CREATE DATABASE task_knowledge_db;
```

6. Run the application:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend will be available at `http://localhost:8000`
API documentation at `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start development server:
```bash
npm start
```

The frontend will be available at `http://localhost:3000`

## Default Credentials

### Admin Account
- Email: admin@example.com
- Password: admin123

### User Account
- Email: user@example.com
- Password: user123

## API Endpoints

### Authentication
- `POST /auth/login` - User login
- `POST /auth/register` - User registration

### Tasks
- `GET /tasks` - List tasks (supports filtering: ?status=completed&assigned_to=1)
- `POST /tasks` - Create task (Admin only)
- `PUT /tasks/{id}` - Update task
- `DELETE /tasks/{id}` - Delete task (Admin only)

### Documents
- `GET /documents` - List documents
- `POST /documents` - Upload document (Admin only)
- `GET /documents/{id}` - Get document details
- `DELETE /documents/{id}` - Delete document (Admin only)

### Search
- `POST /search` - Semantic search across documents

### Analytics
- `GET /analytics` - System analytics (tasks, searches, activity)

## Features Implemented

### 1. Authentication & RBAC
- JWT-based authentication
- Role-based access control (Admin, User)
- Protected routes based on roles

### 2. Database Design
- Proper relational schema with foreign keys
- Tables: users, roles, tasks, documents, activity_logs, search_logs

### 3. Document Management
- Upload .txt files
- Store metadata
- Automatic text extraction and embedding generation

### 4. AI-Powered Semantic Search
- Text-to-embedding conversion using sentence-transformers
- FAISS vector database for similarity search
- Retrieves relevant document chunks based on query meaning

### 5. Task Management
- Admin can create and assign tasks
- Users can view and update task status
- Status workflow: Pending → In Progress → Completed

### 6. Dynamic Filtering
- Filter tasks by status, assigned user, date range
- Flexible query parameters

### 7. Activity Logging
- Tracks all key actions (login, task updates, uploads, searches)
- Stored in activity_logs table

### 8. Analytics Dashboard
- Total tasks breakdown
- Completion statistics
- Most searched queries
- User activity metrics

## Architecture Highlights

### Backend Architecture
- **Layered Architecture**: API → Service → Repository pattern
- **Dependency Injection**: FastAPI's dependency system
- **Error Handling**: Centralized exception handling
- **Security**: Password hashing, JWT tokens, role validation

### AI Implementation
- **Embedding Model**: all-MiniLM-L6-v2 (sentence-transformers)
- **Vector Store**: FAISS for efficient similarity search
- **Chunking**: Documents split into manageable chunks
- **Semantic Search**: Query embedding compared with document embeddings

### Frontend Architecture
- **Component-based**: Reusable React components
- **Context API**: Global state management (auth, user)
- **Protected Routes**: Role-based route protection
- **API Service Layer**: Centralized API calls with interceptors

## Testing

### Test Admin Flow
1. Login as admin
2. Upload documents (.txt files)
3. Create tasks and assign to users
4. View analytics

### Test User Flow
1. Login as user
2. View assigned tasks
3. Search documents using AI
4. Update task status
5. View search results

## Notes

- First run will download the sentence-transformer model (~80MB)
- FAISS index is rebuilt on application startup
- Activity logs are automatically created for tracked actions
- Document embeddings are generated asynchronously on upload

## 📚 Complete Documentation

This project includes comprehensive documentation:

- **[QUICKSTART.md](QUICKSTART.md)** - Get running in 5 minutes
- **[INDEX.md](INDEX.md)** - Complete documentation index
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed installation guide
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Executive summary
- **[FEATURES.md](FEATURES.md)** - Complete feature checklist
- **[TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md)** - Architecture deep dive
- **[API_REFERENCE.md](API_REFERENCE.md)** - API documentation
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - File organization
- **[TESTING_GUIDE.md](TESTING_GUIDE.md)** - Testing procedures
- **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** - Common issues & solutions
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Production deployment guide

## 🎯 Quick Links

- **First time?** Start with [QUICKSTART.md](QUICKSTART.md)
- **Need help?** Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- **Want details?** Read [INDEX.md](INDEX.md)
- **API testing?** Visit http://localhost:8000/docs
