# System Architecture Diagrams

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│                    (React.js Frontend)                          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │Dashboard │  │  Tasks   │  │Documents │  │  Search  │      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
│                                                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                    │
│  │Analytics │  │  Login   │  │  Navbar  │                    │
│  └──────────┘  └──────────┘  └──────────┘                    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/REST API
                              │ (JSON)
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      API GATEWAY LAYER                          │
│                    (FastAPI Backend)                            │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │   Auth   │  │  Tasks   │  │Documents │  │  Search  │      │
│  │   API    │  │   API    │  │   API    │  │   API    │      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
│                                                                 │
│  ┌──────────┐                                                  │
│  │Analytics │                                                  │
│  │   API    │                                                  │
│  └──────────┘                                                  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      BUSINESS LOGIC LAYER                       │
│                      (Service Layer)                            │
│  ┌──────────────────────┐  ┌──────────────────────┐           │
│  │    AI Service        │  │  Activity Service    │           │
│  │  - Embeddings        │  │  - Logging           │           │
│  │  - FAISS Search      │  │  - Tracking          │           │
│  └──────────────────────┘  └──────────────────────┘           │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      DATA ACCESS LAYER                          │
│                    (SQLAlchemy ORM)                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │   User   │  │   Task   │  │ Document │  │ Activity │      │
│  │  Model   │  │  Model   │  │  Model   │  │   Log    │      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      DATA STORAGE LAYER                         │
│  ┌──────────────────────┐  ┌──────────────────────┐           │
│  │   MySQL Database     │  │   File System        │           │
│  │  - Users             │  │  - Uploaded Docs     │           │
│  │  - Tasks             │  │  - FAISS Index       │           │
│  │  - Documents         │  └──────────────────────┘           │
│  │  - Activity Logs     │                                      │
│  └──────────────────────┘                                      │
└─────────────────────────────────────────────────────────────────┘
```

## Authentication Flow

```
┌──────────┐                                    ┌──────────┐
│  User    │                                    │ Backend  │
└────┬─────┘                                    └────┬─────┘
     │                                               │
     │  1. POST /auth/login                         │
     │  {email, password}                           │
     ├──────────────────────────────────────────────>
     │                                               │
     │                    2. Validate credentials   │
     │                       (check DB)             │
     │                                               │
     │                    3. Hash password          │
     │                       (bcrypt)               │
     │                                               │
     │                    4. Generate JWT           │
     │                       (python-jose)          │
     │                                               │
     │  5. Return token + user data                 │
     <──────────────────────────────────────────────┤
     │                                               │
     │  6. Store token in localStorage              │
     │                                               │
     │  7. Include in future requests               │
     │  Authorization: Bearer {token}               │
     ├──────────────────────────────────────────────>
     │                                               │
     │                    8. Validate token         │
     │                       (decode JWT)           │
     │                                               │
     │  9. Return protected resource                │
     <──────────────────────────────────────────────┤
     │                                               │
```

## AI Search Flow

```
┌──────────┐                                    ┌──────────┐
│  User    │                                    │ Backend  │
└────┬─────┘                                    └────┬─────┘
     │                                               │
     │  1. Upload Document                          │
     ├──────────────────────────────────────────────>
     │                                               │
     │                    2. Save to DB & File      │
     │                                               │
     │                    3. Extract Text           │
     │                                               │
     │                    4. Generate Embedding     │
     │                       (sentence-transformers)│
     │                       [384D vector]          │
     │                                               │
     │                    5. Store in FAISS Index   │
     │                                               │
     │  6. Success Response                         │
     <──────────────────────────────────────────────┤
     │                                               │
     │  7. Search Query: "machine learning"         │
     ├──────────────────────────────────────────────>
     │                                               │
     │                    8. Generate Query Embedding│
     │                       (sentence-transformers)│
     │                       [384D vector]          │
     │                                               │
     │                    9. FAISS Similarity Search│
     │                       (L2 distance)          │
     │                                               │
     │                    10. Retrieve Top K Docs   │
     │                        (with scores)         │
     │                                               │
     │  11. Return Results                          │
     │      [{doc, score}, ...]                     │
     <──────────────────────────────────────────────┤
     │                                               │
```

## Database Schema

```
┌─────────────────┐
│     roles       │
├─────────────────┤
│ id (PK)         │
│ name            │
└────────┬────────┘
         │
         │ 1:N
         │
         ▼
┌─────────────────┐
│     users       │
├─────────────────┤
│ id (PK)         │
│ email           │
│ hashed_password │
│ full_name       │
│ role_id (FK)    │
│ created_at      │
└────┬────────────┘
     │
     │ 1:N (creator)
     │
     ▼
┌─────────────────┐         ┌─────────────────┐
│     tasks       │         │   documents     │
├─────────────────┤         ├─────────────────┤
│ id (PK)         │         │ id (PK)         │
│ title           │         │ filename        │
│ description     │         │ file_path       │
│ status          │         │ content         │
│ assigned_to(FK) │◄────┐   │ uploaded_by(FK) │
│ created_by (FK) │     │   │ uploaded_at     │
│ created_at      │     │   └─────────────────┘
│ updated_at      │     │
└─────────────────┘     │
                        │
                        │ 1:N (assigned)
                        │
                        └───────────┐
                                    │
                                    ▼
┌─────────────────┐         ┌─────────────────┐
│ activity_logs   │         │  search_logs    │
├─────────────────┤         ├─────────────────┤
│ id (PK)         │         │ id (PK)         │
│ user_id (FK)    │         │ user_id (FK)    │
│ action          │         │ query           │
│ details         │         │ created_at      │
│ created_at      │         └─────────────────┘
└─────────────────┘
```

## Component Hierarchy (Frontend)

```
App
├── AuthProvider (Context)
│   └── Router
│       ├── Navbar
│       │   ├── Logo
│       │   ├── Navigation Links
│       │   └── User Info + Logout
│       │
│       └── Routes
│           ├── Login
│           │   └── LoginForm
│           │
│           ├── Dashboard
│           │   ├── WelcomeMessage
│           │   ├── StatsCards
│           │   └── RecentTasksList
│           │
│           ├── Tasks
│           │   ├── TaskFilter
│           │   ├── CreateTaskForm (Admin)
│           │   └── TaskGrid
│           │       └── TaskCard[]
│           │
│           ├── Documents
│           │   ├── UploadForm (Admin)
│           │   └── DocumentList
│           │       └── DocumentCard[]
│           │
│           ├── Search
│           │   ├── SearchForm
│           │   └── SearchResults
│           │       └── ResultCard[]
│           │
│           └── Analytics
│               ├── TaskStatistics
│               ├── TopSearches
│               └── RecentActivity
```

## Request/Response Flow

```
Frontend                API Layer           Service Layer        Database
   │                       │                     │                  │
   │  1. User Action       │                     │                  │
   │  (Click, Submit)      │                     │                  │
   │                       │                     │                  │
   │  2. API Call          │                     │                  │
   │  (Axios)              │                     │                  │
   ├──────────────────────>│                     │                  │
   │                       │                     │                  │
   │                       │  3. Validate        │                  │
   │                       │     Request         │                  │
   │                       │     (Pydantic)      │                  │
   │                       │                     │                  │
   │                       │  4. Check Auth      │                  │
   │                       │     (JWT)           │                  │
   │                       │                     │                  │
   │                       │  5. Call Service    │                  │
   │                       ├────────────────────>│                  │
   │                       │                     │                  │
   │                       │                     │  6. Query DB     │
   │                       │                     ├─────────────────>│
   │                       │                     │                  │
   │                       │                     │  7. Return Data  │
   │                       │                     │<─────────────────┤
   │                       │                     │                  │
   │                       │  8. Process Data    │                  │
   │                       │     (Business Logic)│                  │
   │                       │                     │                  │
   │                       │  9. Return Response │                  │
   │                       │<────────────────────┤                  │
   │                       │                     │                  │
   │  10. JSON Response    │                     │                  │
   │<──────────────────────┤                     │                  │
   │                       │                     │                  │
   │  11. Update UI        │                     │                  │
   │  (React State)        │                     │                  │
   │                       │                     │                  │
```

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         INTERNET                                │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  Load Balancer │
                    │   (Optional)   │
                    └────────┬───────┘
                             │
                ┌────────────┴────────────┐
                │                         │
                ▼                         ▼
        ┌───────────────┐         ┌───────────────┐
        │  Web Server   │         │  Web Server   │
        │   (Nginx)     │         │   (Nginx)     │
        └───────┬───────┘         └───────┬───────┘
                │                         │
                │  Reverse Proxy          │
                │                         │
                ▼                         ▼
        ┌───────────────┐         ┌───────────────┐
        │   Backend     │         │   Backend     │
        │  (Gunicorn)   │         │  (Gunicorn)   │
        │   + FastAPI   │         │   + FastAPI   │
        └───────┬───────┘         └───────┬───────┘
                │                         │
                └────────────┬────────────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  MySQL Server  │
                    │   (Primary)    │
                    └────────┬───────┘
                             │
                             │ Replication
                             │
                             ▼
                    ┌────────────────┐
                    │  MySQL Server  │
                    │   (Replica)    │
                    └────────────────┘

        ┌───────────────┐         ┌───────────────┐
        │  File Storage │         │  Cache Layer  │
        │   (S3/Local)  │         │    (Redis)    │
        └───────────────┘         └───────────────┘
```

## Security Layers

```
┌─────────────────────────────────────────────────────────────────┐
│                      SECURITY LAYERS                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Layer 1: Network Security                                      │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ - HTTPS/TLS                                              │  │
│  │ - Firewall Rules                                         │  │
│  │ - CORS Configuration                                     │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
│  Layer 2: Authentication                                        │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ - JWT Tokens                                             │  │
│  │ - Password Hashing (bcrypt)                              │  │
│  │ - Token Expiration                                       │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
│  Layer 3: Authorization                                         │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ - Role-Based Access Control (RBAC)                       │  │
│  │ - Endpoint Protection                                    │  │
│  │ - Resource Ownership Checks                              │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
│  Layer 4: Input Validation                                      │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ - Pydantic Schemas                                       │  │
│  │ - Type Checking                                          │  │
│  │ - SQL Injection Prevention (ORM)                         │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
│  Layer 5: Data Protection                                       │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ - Encrypted Passwords                                    │  │
│  │ - Secure Token Storage                                   │  │
│  │ - Database Access Control                                │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow: Task Creation

```
Admin User → Create Task Form → Submit
                                  │
                                  ▼
                        Validate Input (Frontend)
                                  │
                                  ▼
                        POST /tasks {title, description, assigned_to}
                                  │
                                  ▼
                        Verify JWT Token (Backend)
                                  │
                                  ▼
                        Check Admin Role (RBAC)
                                  │
                                  ▼
                        Validate Schema (Pydantic)
                                  │
                                  ▼
                        Check User Exists (Database)
                                  │
                                  ▼
                        Create Task Record (SQLAlchemy)
                                  │
                                  ▼
                        Log Activity (Activity Service)
                                  │
                                  ▼
                        Return Task Object (JSON)
                                  │
                                  ▼
                        Update UI (React State)
                                  │
                                  ▼
                        Show Success Message
```

## Technology Stack Layers

```
┌─────────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                           │
│  React 18 | React Router | Context API | Axios | CSS3          │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                            │
│  FastAPI | Uvicorn | Pydantic | Python 3.9+                    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    BUSINESS LOGIC LAYER                         │
│  Custom Services | AI Service | Activity Service               │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DATA ACCESS LAYER                            │
│  SQLAlchemy ORM | PyMySQL Driver                               │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DATA STORAGE LAYER                           │
│  MySQL 8.0 | File System | FAISS Index                         │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    AI/ML LAYER                                  │
│  sentence-transformers | FAISS | NumPy                         │
└─────────────────────────────────────────────────────────────────┘
```

These diagrams provide a visual representation of the system architecture, data flows, and component relationships. They complement the written documentation and help understand the system structure at a glance.
