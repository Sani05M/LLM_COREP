import faiss
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer
from pathlib import Path
from typing import List, Dict, Any
from .config import EMBEDDING_MODEL, VECTOR_STORE_PATH

class VectorStore:
    def __init__(self):
        self.embedding_model = SentenceTransformer(EMBEDDING_MODEL, device='cpu')
        self.embedding_model.encode = lambda *args, **kwargs: self._encode_silent(*args, **kwargs)
        self.index = None
        self.metadata = []
        self.dimension = 384  # Dimension for all-MiniLM-L6-v2

    def _encode_silent(self, *args, **kwargs):
        """Wrapper to suppress progress bars during encoding."""
        kwargs['show_progress_bar'] = False
        return SentenceTransformer.encode(self.embedding_model, *args, **kwargs)

    def create_index(self, chunks: List[Dict]):
        """Creates a FAISS index from document chunks. Saves metadata first for resilience."""
        # Include content in metadata for retrieval
        self.metadata = []
        for chunk in chunks:
            meta = chunk["metadata"].copy()
            meta["content"] = chunk["content"]
            self.metadata.append(meta)
        
        # Save metadata immediately so keyword search is available even if embeddings fail
        self.save_metadata()
        
        texts = [chunk["content"] for chunk in chunks]
        embeddings = self._get_embeddings(texts)
        embeddings_np = np.array(embeddings).astype('float32')
        
        self.index = faiss.IndexFlatL2(self.dimension)
        self.index.add(embeddings_np)
        self.save_index()

    def _get_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Fetches embeddings from local SentenceTransformer model."""
        # encode returns numpy array, convert to list
        embeddings = self.embedding_model.encode(texts)
        return embeddings.tolist()

    def save_index(self):
        """Persists the FAISS index to disk."""
        if not VECTOR_STORE_PATH.exists():
            VECTOR_STORE_PATH.mkdir(parents=True)
        if self.index:
            faiss.write_index(self.index, str(VECTOR_STORE_PATH / "index.faiss"))

    def save_metadata(self):
        """Persists the metadata to disk."""
        if not VECTOR_STORE_PATH.exists():
            VECTOR_STORE_PATH.mkdir(parents=True)
        with open(VECTOR_STORE_PATH / "metadata.pkl", "wb") as f:
            pickle.dump(self.metadata, f)

    def save(self):
        """Saves both index and metadata."""
        self.save_index()
        self.save_metadata()

    def load(self):
        """Loads the index and metadata from disk. Returns True if at least metadata is present."""
        metadata_exists = (VECTOR_STORE_PATH / "metadata.pkl").exists()
        index_exists = (VECTOR_STORE_PATH / "index.faiss").exists()
        
        if metadata_exists:
            with open(VECTOR_STORE_PATH / "metadata.pkl", "rb") as f:
                self.metadata = pickle.load(f)
            if index_exists:
                self.index = faiss.read_index(str(VECTOR_STORE_PATH / "index.faiss"))
            return True
        return False

    def search(self, query: str, top_k: int = 5) -> List[Dict]:
        """Searches for relevant chunks, falls back to keyword matching on API error."""
        try:
            query_embedding = self._get_embeddings([query])[0]
            query_np = np.array([query_embedding]).astype('float32')
            
            distances, indices = self.index.search(query_np, top_k)
            
            results = []
            for i, idx in enumerate(indices[0]):
                if idx != -1 and idx < len(self.metadata):
                    results.append({
                        "metadata": self.metadata[idx],
                        "score": float(distances[0][i])
                    })
            return results
        except Exception as e:
            err_msg = str(e).lower()
            # Automatic fallback to keyword search for quota, connection, or rate limit issues
            if any(term in err_msg for term in ["insufficient_quota", "connection", "rate_limit", "429"]):
                return self.keyword_search(query, top_k)
            raise e

    def keyword_search(self, query: str, top_k: int = 5) -> List[Dict]:
        """Simple keyword-based search fallback when API is unavailable."""
        query_words = set(query.lower().split())
        scored_metadata = []
        for meta in self.metadata:
            content = meta.get("content", "").lower()
            # Simple word overlap count for grounding
            score = sum(1 for word in query_words if word in content)
            if score > 0:
                scored_metadata.append((score, meta))
        
        # Sort by score descending
        scored_metadata.sort(key=lambda x: x[0], reverse=True)
        
        results = []
        for score, meta in scored_metadata[:top_k]:
            results.append({
                "metadata": meta,
                "score": float(score)
            })
        return results
