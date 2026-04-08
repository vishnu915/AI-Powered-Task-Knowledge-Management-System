from sqlalchemy.orm import Session
from app.models.activity_log import ActivityLog
from app.models.user import User

def log_activity(db: Session, user_id: int, action: str, details: str = None):
    """Log user activity"""
    activity = ActivityLog(
        user_id=user_id,
        action=action,
        details=details
    )
    db.add(activity)
    db.commit()
