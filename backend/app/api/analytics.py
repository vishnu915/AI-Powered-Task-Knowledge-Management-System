from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.task import Task, TaskStatus
from app.models.search_log import SearchLog
from app.models.activity_log import ActivityLog

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("")
def get_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get system analytics"""
    # Task statistics
    total_tasks = db.query(Task).count()
    completed_tasks = db.query(Task).filter(Task.status == TaskStatus.COMPLETED).count()
    pending_tasks = db.query(Task).filter(Task.status == TaskStatus.PENDING).count()
    in_progress_tasks = db.query(Task).filter(Task.status == TaskStatus.IN_PROGRESS).count()
    
    # Most searched queries
    top_searches = db.query(
        SearchLog.query,
        func.count(SearchLog.id).label('count')
    ).group_by(SearchLog.query).order_by(func.count(SearchLog.id).desc()).limit(10).all()
    
    # Recent activity
    recent_activities = db.query(ActivityLog).order_by(
        ActivityLog.created_at.desc()
    ).limit(10).all()
    
    # User-specific stats if regular user
    if current_user.role.name == "user":
        my_tasks = db.query(Task).filter(Task.assigned_to == current_user.id).count()
        my_completed = db.query(Task).filter(
            Task.assigned_to == current_user.id,
            Task.status == TaskStatus.COMPLETED
        ).count()
    else:
        my_tasks = None
        my_completed = None
    
    return {
        "tasks": {
            "total": total_tasks,
            "completed": completed_tasks,
            "pending": pending_tasks,
            "in_progress": in_progress_tasks,
            "completion_rate": round((completed_tasks / total_tasks * 100) if total_tasks > 0 else 0, 2)
        },
        "my_tasks": {
            "total": my_tasks,
            "completed": my_completed
        } if my_tasks is not None else None,
        "top_searches": [
            {"query": query, "count": count}
            for query, count in top_searches
        ],
        "recent_activity": [
            {
                "id": activity.id,
                "user": activity.user.full_name or activity.user.email,
                "action": activity.action,
                "details": activity.details,
                "timestamp": activity.created_at
            }
            for activity in recent_activities
        ]
    }
