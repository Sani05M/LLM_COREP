from typing import List, Dict

class TextChunker:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk_documents(self, documents: List[Dict]) -> List[Dict]:
        """Chunks a list of documents into smaller overlapping segments."""
        all_chunks = []
        for doc in documents:
            content = doc["content"]
            source = doc["source"]
            filename = doc["filename"]
            
            chunks = self._split_text(content)
            for i, chunk in enumerate(chunks):
                all_chunks.append({
                    "content": chunk,
                    "metadata": {
                        "source": source,
                        "filename": filename,
                        "chunk_id": i
                    }
                })
        return all_chunks

    def _split_text(self, text: str) -> List[str]:
        """Basic sliding window chunking."""
        if not text:
            return []
            
        chunks = []
        start = 0
        while start < len(text):
            end = start + self.chunk_size
            chunks.append(text[start:end])
            if end >= len(text):
                break
            start += self.chunk_size - self.chunk_overlap
        return chunks
