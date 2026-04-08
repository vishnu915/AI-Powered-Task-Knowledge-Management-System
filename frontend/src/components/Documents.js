import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { documentsAPI } from '../services/api';
import './Documents.css';

function Documents() {
  const { isAdmin } = useAuth();
  const [documents, setDocuments] = useState([]);
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploading, setUploading] = useState(false);

  useEffect(() => {
    loadDocuments();
  }, []);

  const loadDocuments = async () => {
    try {
      const response = await documentsAPI.getDocuments();
      setDocuments(response.data);
    } catch (error) {
      console.error('Error loading documents:', error);
    }
  };

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!selectedFile) return;

    setUploading(true);
    try {
      await documentsAPI.uploadDocument(selectedFile);
      setSelectedFile(null);
      loadDocuments();
      alert('Document uploaded successfully');
    } catch (error) {
      alert('Error uploading document');
    } finally {
      setUploading(false);
    }
  };

  const handleDelete = async (id) => {
    if (!window.confirm('Delete this document?')) return;
    
    try {
      await documentsAPI.deleteDocument(id);
      loadDocuments();
    } catch (error) {
      alert('Error deleting document');
    }
  };

  return (
    <div className="container">
      <h1>Documents</h1>

      {isAdmin() && (
        <div className="card">
          <h3>Upload Document</h3>
          <form onSubmit={handleUpload}>
            <div className="form-group">
              <input
                type="file"
                accept=".txt"
                onChange={(e) => setSelectedFile(e.target.files[0])}
                required
              />
            </div>
            <button type="submit" className="btn btn-primary" disabled={uploading}>
              {uploading ? 'Uploading...' : 'Upload'}
            </button>
          </form>
        </div>
      )}

      <div className="documents-list">
        {documents.map(doc => (
          <div key={doc.id} className="document-card">
            <div className="document-header">
              <h3>{doc.filename}</h3>
              {isAdmin() && (
                <button onClick={() => handleDelete(doc.id)} className="btn btn-danger btn-sm">
                  Delete
                </button>
              )}
            </div>
            <div className="document-meta">
              <small>Uploaded by: {doc.uploader_name}</small>
              <small>Date: {new Date(doc.uploaded_at).toLocaleDateString()}</small>
            </div>
            {doc.content_preview && (
              <p className="document-preview">{doc.content_preview}...</p>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}

export default Documents;
