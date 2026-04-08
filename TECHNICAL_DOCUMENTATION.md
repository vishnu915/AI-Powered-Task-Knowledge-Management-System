# Technical Documentation

## Architecture Overview

This system follows a modern three-tier architecture with clear separation of concerns.

### Backend Architecture (FastAPI)

#### Layered Design

1. **API Layer** (`app/api/`)
   - Handles HTTP requests/responses
   - Input validation using Pydantic
   - Route definitions and endpoint logic
   - Authentication and authorization checks

2. **Service Layer** (`app/services/`)
   - Business logic implementation
   - AI/ML operations (embeddings, search)
   - Activity logging
   - Reusable service functions

3. **Data Layer** (`app/models/`)
   - SQLAlchemy ORM models
   - Database schema definitions
   - Relationships and constraints

4. **Core Layer** (`app/core/`)
   - Configuration management
   - Security utilities (JWT, password hashing)
   - Database connection handling
   - Dependency injection

#### Key Design Patterns

**Dependency Injection**
```python
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    # Authentication logic
```

**Repository Pattern**
- SQLAlchemy ORM acts as repository
- Clean separation between data access and business logic

**Service Pattern**
- Business logic encapsulated in service modules
- Reusable across multiple endpoints

### Frontend Architecture (React)

#### Component Structure

1. **Context API for State Management**
   - AuthContext: User authentication state
   - Global state accessible throughout app
   - Avoids prop drilling

2. **Service Layer**
   - Centralized API calls
   - Axios interceptors for authentication
   - Error handling

3. **Component Organization**
   - Functional components with hooks
   - Separation of concerns (UI vs logic)
   - Reusable styling

#### Routing Strategy
- React Router v6 for navigation
- Protected routes with authentication checks
- Role-based route access

## Database Design

### Schema Details

#### Users Table
```sql
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    role_id INT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(id)
);
```

#### Tasks Table
```sql
CREATE TABLE tasks (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    status ENUM('pending', 'in_progress', 'completed') DEFAULT 'pending',
    assigned_to INT NOT NULL,
    created_by INT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (assigned_to) REFERENCES users(id),
    FOREIGN KEY (created_by) REFERENCES users(id)
);
```

#### Documents Table
```sql
CREATE TABLE documents (
    id INT PRIMARY KEY AUTO_INCREMENT,
    filename VARCHAR(255) NOT NULL,
    file_path VARCHAR(500) NOT NULL,
    content TEXT,
    uploaded_by INT NOT NULL,
    uploaded_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (uploaded_by) REFERENCES users(id)
);
```

### Relationships

- **One-to-Many**: Role → Users
- **One-to-Many**: User → Tasks (as creator)
- **One-to-Many**: User → Tasks (as assignee)
- **One-to-Many**: User → Documents
- **One-to-Many**: User → Activity Logs
- **One-to-Many**: User → Search Logs

### Indexing Strategy

- Primary keys: Clustered indexes
- Foreign keys: Non-clustered indexes
- Email field: Unique index for fast lookup
- created_at fields: Indexes for time-based queries

## AI Implementation

### Embedding Generation

**Model**: `all-MiniLM-L6-v2` from sentence-transformers
- Lightweight (80MB)
- Fast inference
- 384-dimensional embeddings
- Good balance of speed and accuracy

**Process**:
1. Document uploaded → Extract text
2. Text → Embedding vector (384 dimensions)
3. Store in FAISS index

### Vector Search with FAISS

**Index Type**: IndexFlatL2
- Exact search (not approximate)
- L2 (Euclidean) distance metric
- Suitable for small to medium datasets

**Search Process**:
1. User query → Generate embedding
2. FAISS finds k-nearest neighbors
3. Return documents with similarity scores
4. Score = 1 / (1 + distance)

**Advantages**:
- Fast similarity search
- No external API dependencies
- Works offline
- Scalable to millions of vectors

### Why This Approach?

1. **Self-contained**: No reliance on external APIs
2. **Fast**: In-memory vector operations
3. **Semantic**: Understands meaning, not just keywords
4. **Scalable**: Can handle large document collections
5. **Cost-effective**: No per-query API costs

## Security Implementation

### Authentication Flow

1. User submits credentials
2. Backend validates against database
3. Generate JWT token with user ID
4. Return token to client
5. Client stores token (localStorage)
6. Include token in Authorization header for subsequent requests

### JWT Structure
```json
{
  "sub": 1,  // user_id
  "exp": 1234567890  // expiration timestamp
}
```

### Password Security
- Bcrypt hashing with salt
- Never store plain text passwords
- Configurable work factor

### Role-Based Access Control (RBAC)

**Admin Role**:
- Create/delete tasks
- Upload/delete documents
- View all tasks
- Full system access

**User Role**:
- View assigned tasks
- Update own task status
- Search documents
- View analytics (limited)

**Implementation**:
```python
@router.post("/tasks")
def create_task(
    current_user: User = Depends(require_role("admin"))
):
    # Only admins can access
```

## API Design

### RESTful Principles

- Resource-based URLs
- HTTP methods for CRUD operations
- Proper status codes
- JSON request/response format

### Filtering Implementation

**Query Parameters**:
```
GET /tasks?status=completed&assigned_to=1
```

**Backend Processing**:
```python
def get_tasks(
    status: Optional[TaskStatus] = Query(None),
    assigned_to: Optional[int] = Query(None)
):
    query = db.query(Task)
    if status:
        query = query.filter(Task.status == status)
    if assigned_to:
        query = query.filter(Task.assigned_to == assigned_to)
    return query.all()
```

### Error Handling

**Consistent Error Format**:
```json
{
  "detail": "Error message"
}
```

**HTTP Status Codes**:
- 200: Success
- 201: Created
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 500: Internal Server Error

## Activity Logging

### Tracked Events

1. **Authentication**: Login events
2. **Task Operations**: Create, update, delete
3. **Document Operations**: Upload, delete
4. **Search**: All search queries

### Implementation

```python
def log_activity(db: Session, user_id: int, action: str, details: str = None):
    activity = ActivityLog(
        user_id=user_id,
        action=action,
        details=details
    )
    db.add(activity)
    db.commit()
```

### Use Cases

- Audit trail
- User behavior analysis
- Security monitoring
- Debugging

## Performance Considerations

### Backend Optimizations

1. **Database Connection Pooling**
   - SQLAlchemy manages connection pool
   - Reuses connections for efficiency

2. **Lazy Loading**
   - Relationships loaded on demand
   - Reduces initial query overhead

3. **FAISS In-Memory Index**
   - Fast vector operations
   - No disk I/O during search

### Frontend Optimizations

1. **Code Splitting**
   - React lazy loading (can be added)
   - Reduces initial bundle size

2. **API Request Optimization**
   - Axios interceptors
   - Centralized error handling

3. **State Management**
   - Context API for global state
   - Prevents unnecessary re-renders

## Scalability Considerations

### Current Limitations

- Single server deployment
- In-memory FAISS index
- File-based document storage

### Scaling Strategies

**Horizontal Scaling**:
- Load balancer + multiple backend instances
- Shared database
- Distributed file storage (S3, MinIO)
- Redis for session management

**Database Scaling**:
- Read replicas for read-heavy workloads
- Partitioning for large tables
- Caching layer (Redis)

**AI Scaling**:
- Move FAISS to dedicated service
- Use approximate search (IndexIVFFlat)
- Distributed vector databases (Milvus, Weaviate)

## Testing Strategy

### Backend Testing

**Unit Tests**:
- Test individual functions
- Mock database calls
- Test business logic

**Integration Tests**:
- Test API endpoints
- Use test database
- Verify request/response

**Example**:
```python
def test_create_task():
    response = client.post(
        "/tasks",
        json={"title": "Test", "assigned_to": 1},
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 200
```

### Frontend Testing

**Component Tests**:
- React Testing Library
- Test user interactions
- Mock API calls

**E2E Tests**:
- Cypress or Playwright
- Test complete user flows

## Deployment

### Development
- uvicorn with --reload
- npm start with hot reload
- SQLite or local MySQL

### Production

**Backend**:
```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

**Frontend**:
```bash
npm run build
# Serve with nginx
```

**Database**:
- Production MySQL server
- Regular backups
- SSL connections

**Environment Variables**:
- Strong SECRET_KEY
- Production DATABASE_URL
- CORS settings

## Monitoring and Logging

### Application Logs
- FastAPI automatic logging
- Custom logging for business events
- Error tracking

### Database Monitoring
- Query performance
- Connection pool usage
- Slow query log

### Metrics to Track
- API response times
- Search query performance
- User activity patterns
- Error rates

## Future Enhancements

1. **PDF Support**: Add PDF parsing
2. **Advanced Search**: Filters, date ranges
3. **Real-time Updates**: WebSocket notifications
4. **Batch Operations**: Bulk task creation
5. **Export Features**: CSV, PDF reports
6. **Email Notifications**: Task assignments
7. **Advanced Analytics**: Charts, graphs
8. **API Rate Limiting**: Prevent abuse
9. **Caching**: Redis for frequent queries
10. **Mobile App**: React Native version
