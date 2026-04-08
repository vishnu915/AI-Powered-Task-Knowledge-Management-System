from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.search_log import SearchLog
from app.schemas.document import SearchRequest, SearchResult
from app.services.ai_service import ai_service
from app.services.activity_service import log_activity

router = APIRouter(prefix="/search", tags=["Search"])

@router.post("", response_model=List[SearchResult])
def search_documents(
    search_request: SearchRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Semantic search across documents"""
    # Perform AI search
    results = ai_service.search(search_request.query, search_request.top_k)
    
    # Log search
    search_log = SearchLog(
        user_id=current_user.id,
        query=search_request.query
    )
    db.add(search_log)
    
    log_activity(db, current_user.id, "search", f"Searched: {search_request.query}")
    db.commit()
    
    # Format results
    search_results = [
        SearchResult(
            document_id=doc['id'],
            filename=doc['filename'],
            content=doc['content'][:500],  # Limit content length
            score=score
        )
        for doc, score in results
    ]
    
    return search_results
