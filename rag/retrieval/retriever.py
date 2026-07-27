from typing import List, Dict, Tuple
from ..vector_store.chroma_store import ChromaStore
from ..embeddings.embedder import Embedder

class Retriever:
    def __init__(self, chroma_store: ChromaStore, embedder: Embedder, top_k: int = 5, similarity_threshold: float = 0.5):
        self.chroma_store = chroma_store
        self.embedder = embedder
        self.top_k = top_k
        self.similarity_threshold = similarity_threshold

    def search(self, query: str) -> List[Tuple[Dict, float]]:
        """
        Embeds the query and searches ChromaDB.
        Returns a list of tuples (chunk_dict, similarity_score).
        """
        query_embedding = self.embedder.embed_query(query)
        
        # We query ChromaDB. Since we use cosine similarity, distance is usually 1 - similarity.
        results = self.chroma_store.collection.query(
            query_embeddings=[query_embedding],
            n_results=self.top_k,
            include=['documents', 'metadatas', 'distances']
        )
        
        if not results['documents'] or not results['documents'][0]:
            return []
            
        retrieved = []
        for i in range(len(results['documents'][0])):
            doc = results['documents'][0][i]
            meta = results['metadatas'][0][i]
            dist = results['distances'][0][i]
            
            # For cosine, Chroma typically returns distance = 1 - cosine_similarity
            # Let's assume similarity = 1 - distance
            similarity = 1.0 - dist
            
            if similarity >= self.similarity_threshold:
                retrieved.append((
                    {"text": doc, "metadata": meta},
                    similarity
                ))
                
        return retrieved
