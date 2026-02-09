from typing import List, Dict
from .vector_store import VectorStore

class Retriever:
    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store

    def retrieve(self, query: str, top_k: int = 5) -> str:
        """Retrieves and formats relevant context for the LLM."""
        results = self.vector_store.search(query, top_k=top_k)
        
        context_parts = []
        for res in results:
            content = res["metadata"]["content"]
            source = res["metadata"]["source"]
            context_parts.append(f"Source: {source}\nContent: {content}\n---")
            
        return "\n".join(context_parts)
