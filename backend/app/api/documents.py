from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
import os
from app.core.database import get_db
from app.core.security import get_current_user, require_role
from app.models.user import User
from app.models.document import Document
from app.schemas.document import DocumentResponse
from app.services.activity_service import log_activity
from app.services.ai_service import ai_service

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.get("", response_model=List[DocumentResponse])
def get_documents(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all documents"""
    documents = db.query(Document).all()
    
    return [
        DocumentResponse(
            id=doc.id,
            filename=doc.filename,
            uploaded_by=doc.uploaded_by,
            uploader_name=doc.uploader.full_name or doc.uploader.email,
            uploaded_at=doc.uploaded_at,
            content_preview=doc.content[:200] if doc.content else None
        )
        for doc in documents
    ]

@router.post("", response_model=DocumentResponse)
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    """Upload a document (Admin only)"""
    # Validate file type
    if not file.filename.endswith('.txt'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only .txt files are supported"
        )
    
    # Save file
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    content = await file.read()
    
    with open(file_path, 'wb') as f:
        f.write(content)
    
    # Extract text content
    text_content = content.decode('utf-8')
    
    # Save to database
    document = Document(
        filename=file.filename,
        file_path=file_path,
        content=text_content,
        uploaded_by=current_user.id
    )
    db.add(document)
    db.commit()
    db.refresh(document)
    
    # Rebuild AI index
    all_documents = db.query(Document).all()
    doc_data = [
        {
            'id': doc.id,
            'filename': doc.filename,
            'content': doc.content
        }
        for doc in all_documents if doc.content
    ]
    ai_service.build_index(doc_data)
    
    # Log activity
    log_activity(db, current_user.id, "document_uploaded", f"Uploaded: {file.filename}")
    
    return DocumentResponse(
        id=document.id,
        filename=document.filename,
        uploaded_by=document.uploaded_by,
        uploader_name=document.uploader.full_name or document.uploader.email,
        uploaded_at=document.uploaded_at,
        content_preview=document.content[:200] if document.content else None
    )

@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get document details"""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    return DocumentResponse(
        id=document.id,
        filename=document.filename,
        uploaded_by=document.uploaded_by,
        uploader_name=document.uploader.full_name or document.uploader.email,
        uploaded_at=document.uploaded_at,
        content_preview=document.content
    )

@router.delete("/{document_id}")
def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    """Delete a document (Admin only)"""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    # Delete file
    if os.path.exists(document.file_path):
        os.remove(document.file_path)
    
    db.delete(document)
    db.commit()
    
    # Rebuild AI index
    all_documents = db.query(Document).all()
    doc_data = [
        {
            'id': doc.id,
            'filename': doc.filename,
            'content': doc.content
        }
        for doc in all_documents if doc.content
    ]
    ai_service.build_index(doc_data)
    
    log_activity(db, current_user.id, "document_deleted", f"Deleted: {document.filename}")
    
    return {"message": "Document deleted successfully"}
