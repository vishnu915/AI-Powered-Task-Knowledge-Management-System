from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.core.database import engine, SessionLocal, init_db
from app.core.security import get_password_hash
from app.models import role, user, task, document, activity_log, search_log
from app.api import auth, tasks, documents, search, analytics
from app.services.ai_service import ai_service

app = FastAPI(title="AI-Powered Task & Knowledge Management System")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(documents.router)
app.include_router(search.router)
app.include_router(analytics.router)

@app.on_event("startup")
def startup_event():
    """Initialize database and create default data"""
    # Create tables
    init_db()
    
    db = SessionLocal()
    try:
        # Create roles if they don't exist
        admin_role = db.query(role.Role).filter(role.Role.name == "admin").first()
        if not admin_role:
            admin_role = role.Role(id=1, name="admin")
            db.add(admin_role)
        
        user_role = db.query(role.Role).filter(role.Role.name == "user").first()
        if not user_role:
            user_role = role.Role(id=2, name="user")
            db.add(user_role)
        
        db.commit()
        
        # Create default admin user
        admin_user = db.query(user.User).filter(user.User.email == "admin@example.com").first()
        if not admin_user:
            admin_user = user.User(
                email="admin@example.com",
                full_name="Admin User",
                hashed_password=get_password_hash("admin123"),
                role_id=1
            )
            db.add(admin_user)
        
        # Create default regular user
        regular_user = db.query(user.User).filter(user.User.email == "user@example.com").first()
        if not regular_user:
            regular_user = user.User(
                email="user@example.com",
                full_name="Regular User",
                hashed_password=get_password_hash("user123"),
                role_id=2
            )
            db.add(regular_user)
        
        db.commit()
        
        # Load AI index if exists
        ai_service.load_index()
        
        # If no index exists, build from existing documents
        if ai_service.index is None:
            all_documents = db.query(document.Document).all()
            if all_documents:
                doc_data = [
                    {
                        'id': doc.id,
                        'filename': doc.filename,
                        'content': doc.content
                    }
                    for doc in all_documents if doc.content
                ]
                ai_service.build_index(doc_data)
        
    finally:
        db.close()

@app.get("/")
def root():
    return {
        "message": "AI-Powered Task & Knowledge Management System",
        "docs": "/docs"
    }
