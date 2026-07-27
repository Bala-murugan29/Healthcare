from sentence_transformers import SentenceTransformer
from typing import List
import numpy as np

class Embedder:
    def __init__(self, model_name: str = "BAAI/bge-base-en-v1.5"):
        self.model = SentenceTransformer(model_name)
        
    def embed_documents(self, texts: List[str], batch_size: int = 32) -> List[List[float]]:
        """
        Generates embeddings for a list of texts in batches.
        Returns a list of float arrays.
        """
        # encode returns numpy array, we convert to list of floats for ChromaDB
        embeddings = self.model.encode(texts, batch_size=batch_size, show_progress_bar=False)
        return embeddings.tolist()
        
    def embed_query(self, text: str) -> List[float]:
        """
        Generates an embedding for a single query text.
        """
        embedding = self.model.encode([text], show_progress_bar=False)[0]
        return embedding.tolist()
