"""Initialize database and create default users"""
import sys
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Add app to path
sys.path.insert(0, '.')

from app.core.database import Base, engine
from app.core.security import get_password_hash
from app.models.role import Role
from app.models.user import User
from app.models.task import Task
from app.models.document import Document
from app.models.activity_log import ActivityLog
from app.models.search_log import SearchLog

def init_database():
    """Initialize database with tables and default data"""
    print("Creating database tables...")
    
    # Create all tables
    Base.metadata.create_all(bind=engine)
    print("✓ Tables created successfully")
    
    # Create session
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        # Check if roles exist
        admin_role = db.query(Role).filter(Role.name == "admin").first()
        if not admin_role:
            print("Creating roles...")
            admin_role = Role(id=1, name="admin")
            user_role = Role(id=2, name="user")
            db.add(admin_role)
            db.add(user_role)
            db.commit()
            print("✓ Roles created")
        else:
            print("✓ Roles already exist")
        
        # Check if admin user exists
        admin_user = db.query(User).filter(User.email == "admin@example.com").first()
        if not admin_user:
            print("Creating default users...")
            admin_user = User(
                email="admin@example.com",
                full_name="Admin User",
                hashed_password=get_password_hash("admin123"),
                role_id=1
            )
            db.add(admin_user)
            
            regular_user = User(
                email="user@example.com",
                full_name="Regular User",
                hashed_password=get_password_hash("user123"),
                role_id=2
            )
            db.add(regular_user)
            db.commit()
            print("✓ Default users created")
            print("\nDefault Credentials:")
            print("  Admin: admin@example.com / admin123")
            print("  User:  user@example.com / user123")
        else:
            print("✓ Default users already exist")
        
        print("\n✅ Database initialization complete!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    init_database()
