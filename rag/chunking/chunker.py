import re
from typing import List, Dict

class DocumentChunker:
    def __init__(self, chunk_size_words: int, chunk_overlap_words: int):
        self.chunk_size_words = chunk_size_words
        self.chunk_overlap_words = chunk_overlap_words

    def split_text(self, text: str) -> List[str]:
        """
        Splits text into chunks of specified word count with overlap.
        """
        # Split by whitespace to get words
        words = re.findall(r'\S+', text)
        
        chunks = []
        i = 0
        while i < len(words):
            chunk_words = words[i:i + self.chunk_size_words]
            chunks.append(" ".join(chunk_words))
            
            # Move forward by chunk_size - overlap, ensuring we progress
            step = self.chunk_size_words - self.chunk_overlap_words
            if step <= 0:
                step = 1 # Prevent infinite loop if overlap is >= chunk_size
            i += step
            
        return chunks

    def chunk_documents(self, documents_data: List[Dict], document_name: str) -> List[Dict]:
        """
        Takes a list of document parts (from loaders) and chunks them, 
        preserving and extending metadata.
        """
        all_chunks = []
        chunk_counter = 1
        
        for doc_part in documents_data:
            text = doc_part.get("text", "")
            base_metadata = doc_part.get("metadata", {})
            
            chunks = self.split_text(text)
            
            for chunk in chunks:
                if not chunk.strip():
                    continue
                    
                # Create detailed metadata for each chunk
                meta = {
                    "document_name": document_name,
                    "page_number": base_metadata.get("page_number", 1),
                    "section_title": base_metadata.get("section_title", "unknown"),
                    "chunk_id": f"{document_name}_chunk_{chunk_counter}"
                }
                
                all_chunks.append({
                    "text": chunk,
                    "metadata": meta
                })
                chunk_counter += 1
                
        return all_chunks
