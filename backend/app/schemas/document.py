from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class DocumentResponse(BaseModel):
    id: int
    filename: str
    uploaded_by: int
    uploader_name: str
    uploaded_at: datetime
    content_preview: Optional[str] = None
    
    class Config:
        from_attributes = True

class SearchRequest(BaseModel):
    query: str
    top_k: int = 5

class SearchResult(BaseModel):
    document_id: int
    filename: str
    content: str
    score: float
