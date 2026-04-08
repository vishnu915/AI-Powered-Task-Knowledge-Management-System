from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.models.task import TaskStatus

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None

class TaskCreate(TaskBase):
    assigned_to: int

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    assigned_to: Optional[int] = None

class TaskResponse(TaskBase):
    id: int
    status: TaskStatus
    assigned_to: int
    assigned_user_name: str
    created_by: int
    creator_name: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
