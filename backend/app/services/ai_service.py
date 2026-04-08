from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from typing import List, Tuple
import pickle
import os

class AIService:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self.documents = []
        self.index_path = "faiss_index.bin"
        self.docs_path = "documents.pkl"
        
    def create_embedding(self, text: str) -> np.ndarray:
        """Generate embedding for a single text"""
        return self.model.encode([text])[0]
    
    def create_embeddings(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings for multiple texts"""
        return self.model.encode(texts)
    
    def build_index(self, documents: List[dict]):
        """Build FAISS index from documents"""
        self.documents = documents
        
        if not documents:
            self.index = None
            return
        
        # Extract text content
        texts = [doc['content'] for doc in documents]
        
        # Generate embeddings
        embeddings = self.create_embeddings(texts)
        
        # Create FAISS index
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings.astype('float32'))
        
        # Save index and documents
        self.save_index()
    
    def search(self, query: str, top_k: int = 5) -> List[Tuple[dict, float]]:
        """Search for similar documents"""
        if self.index is None or len(self.documents) == 0:
            return []
        
        # Generate query embedding
        query_embedding = self.create_embedding(query)
        
        # Search in FAISS
        distances, indices = self.index.search(
            query_embedding.reshape(1, -1).astype('float32'), 
            min(top_k, len(self.documents))
        )
        
        # Prepare results
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.documents):
                # Convert L2 distance to similarity score (inverse)
                score = 1 / (1 + distance)
                results.append((self.documents[idx], float(score)))
        
        return results
    
    def save_index(self):
        """Save FAISS index and documents to disk"""
        if self.index is not None:
            faiss.write_index(self.index, self.index_path)
        
        with open(self.docs_path, 'wb') as f:
            pickle.dump(self.documents, f)
    
    def load_index(self):
        """Load FAISS index and documents from disk"""
        if os.path.exists(self.index_path) and os.path.exists(self.docs_path):
            self.index = faiss.read_index(self.index_path)
            
            with open(self.docs_path, 'rb') as f:
                self.documents = pickle.load(f)
            
            return True
        return False

# Global AI service instance
ai_service = AIService()
