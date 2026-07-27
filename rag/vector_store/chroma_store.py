import chromadb
from chromadb.config import Settings
from typing import List, Dict
import hashlib
from ..utils.logger import get_logger

logger = get_logger(__name__)

class ChromaStore:
    def __init__(self, db_dir: str, collection_name: str = "health_docs"):
        self.client = chromadb.PersistentClient(path=db_dir)
        self.collection_name = collection_name
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"hnsw:space": "cosine"} # Cosine similarity is usually preferred for BGE models
        )

    def _generate_id(self, text: str, metadata: dict) -> str:
        """
        Generates a unique ID based on chunk text and metadata for deduplication.
        """
        content = text + str(metadata.get('chunk_id', ''))
        return hashlib.sha256(content.encode('utf-8')).hexdigest()

    def add_chunks(self, chunks: List[Dict], embeddings: List[List[float]]):
        """
        Adds chunks and their embeddings to the ChromaDB collection.
        Uses deduplication based on ID.
        """
        if len(chunks) != len(embeddings):
            raise ValueError("Number of chunks must match number of embeddings.")
            
        ids = []
        texts = []
        metadatas = []
        
        for chunk, embedding in zip(chunks, embeddings):
            chunk_id = self._generate_id(chunk["text"], chunk["metadata"])
            ids.append(chunk_id)
            texts.append(chunk["text"])
            
            # Ensure metadata values are strings, ints, or floats (ChromaDB requirement)
            clean_metadata = {}
            for k, v in chunk["metadata"].items():
                if isinstance(v, (str, int, float, bool)):
                    clean_metadata[k] = v
                else:
                    clean_metadata[k] = str(v)
            metadatas.append(clean_metadata)
            
        # Add to Chroma in batches to avoid max batch size limits
        batch_size = 5000
        for i in range(0, len(ids), batch_size):
            try:
                self.collection.upsert(
                    ids=ids[i:i + batch_size],
                    embeddings=embeddings[i:i + batch_size],
                    metadatas=metadatas[i:i + batch_size],
                    documents=texts[i:i + batch_size]
                )
                logger.info(f"Upserted {len(ids[i:i + batch_size])} chunks into ChromaDB.")
            except Exception as e:
                logger.error(f"Error adding to ChromaDB: {e}")
                raise

    def get_collection_size(self) -> int:
        return self.collection.count()
