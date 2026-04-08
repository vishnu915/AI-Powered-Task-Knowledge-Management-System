# API Quick Reference

Base URL: `http://localhost:8000`

## Authentication

### Login
```http
POST /auth/login
Content-Type: application/json

{
  "email": "admin@example.com",
  "password": "admin123"
}

Response:
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "admin@example.com",
    "full_name": "Admin User",
    "role_id": 1,
    "role_name": "admin",
    "created_at": "2024-01-01T00:00:00"
  }
}
```

### Register
```http
POST /auth/register
Content-Type: application/json

{
  "email": "newuser@example.com",
  "password": "password123",
  "full_name": "New User",
  "role_id": 2
}
```

## Tasks

### List Tasks (with filtering)
```http
GET /tasks
Authorization: Bearer {token}

# Filter by status
GET /tasks?status=completed

# Filter by assigned user
GET /tasks?assigned_to=1

# Combine filters
GET /tasks?status=pending&assigned_to=2

Response:
[
  {
    "id": 1,
    "title": "Complete documentation",
    "description": "Write comprehensive docs",
    "status": "pending",
    "assigned_to": 2,
    "assigned_user_name": "Regular User",
    "created_by": 1,
    "creator_name": "Admin User",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

### Create Task (Admin only)
```http
POST /tasks
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "title": "New Task",
  "description": "Task description",
  "assigned_to": 2
}
```

### Update Task
```http
PUT /tasks/1
Authorization: Bearer {token}
Content-Type: application/json

{
  "status": "completed"
}

# Can also update:
{
  "title": "Updated Title",
  "description": "Updated description",
  "status": "in_progress",
  "assigned_to": 3  # Admin only
}
```

### Delete Task (Admin only)
```http
DELETE /tasks/1
Authorization: Bearer {admin_token}
```

## Documents

### List Documents
```http
GET /documents
Authorization: Bearer {token}

Response:
[
  {
    "id": 1,
    "filename": "machine_learning.txt",
    "uploaded_by": 1,
    "uploader_name": "Admin User",
    "uploaded_at": "2024-01-01T00:00:00",
    "content_preview": "Machine Learning Fundamentals..."
  }
]
```

### Upload Document (Admin only)
```http
POST /documents
Authorization: Bearer {admin_token}
Content-Type: multipart/form-data

file: [binary .txt file]
```

### Get Document Details
```http
GET /documents/1
Authorization: Bearer {token}

Response:
{
  "id": 1,
  "filename": "machine_learning.txt",
  "uploaded_by": 1,
  "uploader_name": "Admin User",
  "uploaded_at": "2024-01-01T00:00:00",
  "content_preview": "[full content]"
}
```

### Delete Document (Admin only)
```http
DELETE /documents/1
Authorization: Bearer {admin_token}
```

## Search

### Semantic Search
```http
POST /search
Authorization: Bearer {token}
Content-Type: application/json

{
  "query": "machine learning algorithms",
  "top_k": 5
}

Response:
[
  {
    "document_id": 1,
    "filename": "machine_learning.txt",
    "content": "Machine learning is a subset of artificial intelligence...",
    "score": 0.892
  },
  {
    "document_id": 3,
    "filename": "python_programming.txt",
    "content": "TensorFlow and PyTorch are popular ML frameworks...",
    "score": 0.756
  }
]
```

## Analytics

### Get Analytics
```http
GET /analytics
Authorization: Bearer {token}

Response:
{
  "tasks": {
    "total": 10,
    "completed": 6,
    "pending": 3,
    "in_progress": 1,
    "completion_rate": 60.0
  },
  "my_tasks": {  # Only for regular users
    "total": 5,
    "completed": 3
  },
  "top_searches": [
    {
      "query": "machine learning",
      "count": 15
    },
    {
      "query": "python frameworks",
      "count": 8
    }
  ],
  "recent_activity": [
    {
      "id": 1,
      "user": "Admin User",
      "action": "document_uploaded",
      "details": "Uploaded: machine_learning.txt",
      "timestamp": "2024-01-01T00:00:00"
    }
  ]
}
```

## Status Codes

- `200 OK` - Success
- `201 Created` - Resource created
- `400 Bad Request` - Invalid input
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - Insufficient permissions
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

## Error Response Format

```json
{
  "detail": "Error message describing what went wrong"
}
```

## Authentication Header

All protected endpoints require:
```
Authorization: Bearer {your_jwt_token}
```

## Task Status Values

- `pending` - Task not started
- `in_progress` - Task being worked on
- `completed` - Task finished

## Role IDs

- `1` - Admin
- `2` - User

## Default Accounts

### Admin
- Email: `admin@example.com`
- Password: `admin123`
- Can: Create/delete tasks, upload/delete documents, view all data

### User
- Email: `user@example.com`
- Password: `user123`
- Can: View assigned tasks, update task status, search documents

## Testing with cURL

### Login
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@example.com","password":"admin123"}'
```

### Create Task
```bash
curl -X POST http://localhost:8000/tasks \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Task","description":"Description","assigned_to":2}'
```

### Search
```bash
curl -X POST http://localhost:8000/search \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"query":"machine learning","top_k":5}'
```

### Upload Document
```bash
curl -X POST http://localhost:8000/documents \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "file=@document.txt"
```

## Interactive API Documentation

Visit `http://localhost:8000/docs` for interactive Swagger UI documentation where you can:
- View all endpoints
- See request/response schemas
- Test APIs directly in browser
- Authenticate and try requests

## Rate Limiting

Currently no rate limiting implemented. For production, consider adding rate limiting middleware.

## CORS

Frontend origin `http://localhost:3000` is whitelisted. Update `backend/app/main.py` for additional origins.

## Notes

- All timestamps are in UTC
- File uploads limited to .txt files
- Maximum file size: No explicit limit (consider adding for production)
- JWT tokens expire after 24 hours (configurable in .env)
- Search returns top 5 results by default (configurable via top_k parameter)
