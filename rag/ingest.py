import os
import argparse
import sys

# Ensure the rag package is importable when running as a script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag.config import DOCUMENTS_DIR, CHROMA_DB_DIR, CHUNK_SIZE_WORDS, CHUNK_OVERLAP_WORDS, EMBEDDING_MODEL_NAME
from rag.utils.logger import get_logger
from rag.loaders import load_document
from rag.chunking import DocumentChunker
from rag.embeddings import Embedder
from rag.vector_store import ChromaStore
from tqdm import tqdm

logger = get_logger(__name__)

def main():
    parser = argparse.ArgumentParser(description="Ingest medical documents into the RAG vector store.")
    parser.parse_args() # no arguments needed currently, it just processes DOCUMENTS_DIR

    logger.info("Initializing embedding model...")
    embedder = Embedder(model_name=EMBEDDING_MODEL_NAME)
    
    logger.info("Initializing vector store...")
    chroma_store = ChromaStore(db_dir=CHROMA_DB_DIR)
    
    chunker = DocumentChunker(chunk_size_words=CHUNK_SIZE_WORDS, chunk_overlap_words=CHUNK_OVERLAP_WORDS)

    files_to_process = [f for f in os.listdir(DOCUMENTS_DIR) if os.path.isfile(os.path.join(DOCUMENTS_DIR, f))]
    
    if not files_to_process:
        logger.warning(f"No documents found in {DOCUMENTS_DIR}")
        return

    logger.info(f"Found {len(files_to_process)} files. Starting ingestion...")

    total_chunks = 0
    for filename in tqdm(files_to_process, desc="Processing Documents"):
        filepath = os.path.join(DOCUMENTS_DIR, filename)
        
        try:
            # 1. Load Document
            doc_data = load_document(filepath)
            if not doc_data:
                continue
                
            # 2. Chunk Document
            chunks = chunker.chunk_documents(doc_data, document_name=filename)
            if not chunks:
                continue
                
            # 3. Generate Embeddings (batch processed inside Embedder)
            texts = [c["text"] for c in chunks]
            embeddings = embedder.embed_documents(texts)
            
            # 4. Store in ChromaDB
            chroma_store.add_chunks(chunks, embeddings)
            
            total_chunks += len(chunks)
            logger.info(f"Successfully processed {filename} ({len(chunks)} chunks).")
            
        except Exception as e:
            logger.error(f"Failed to process {filename}: {e}")

    logger.info(f"Ingestion complete. Total chunks in database: {chroma_store.get_collection_size()}")

if __name__ == "__main__":
    main()
