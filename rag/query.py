import argparse
import json
import sys
import os

# Ensure the rag package is importable when running as a script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag.config import CHROMA_DB_DIR, EMBEDDING_MODEL_NAME, TOP_K_CHUNKS, SIMILARITY_THRESHOLD, GEMMA_BASE_URL, GEMMA_MODEL_NAME
from rag.utils.logger import get_logger
from rag.embeddings import Embedder
from rag.vector_store import ChromaStore
from rag.retrieval import Retriever
from rag.llm import GemmaClient
from rag.pipeline import RAGPipeline

logger = get_logger(__name__)

def main():
    parser = argparse.ArgumentParser(description="Query the Digital Health Twin RAG module.")
    parser.add_argument("--question", type=str, required=True, help="User question for the RAG system")
    args = parser.parse_args()

    logger.info("Initializing components...")
    
    embedder = Embedder(model_name=EMBEDDING_MODEL_NAME)
    chroma_store = ChromaStore(db_dir=CHROMA_DB_DIR)
    
    retriever = Retriever(
        chroma_store=chroma_store,
        embedder=embedder,
        top_k=TOP_K_CHUNKS,
        similarity_threshold=SIMILARITY_THRESHOLD
    )
    
    llm_client = GemmaClient(base_url=GEMMA_BASE_URL, model_name=GEMMA_MODEL_NAME)
    
    pipeline = RAGPipeline(retriever=retriever, llm_client=llm_client)
    
    # Mock User Profile Data as requested
    user_profile = {
        "age": 42,
        "gender": "Male",
        "height": 170,
        "weight": 82,
        "bmi": 28.3,
        "steps": 4200,
        "sleep_hours": 5.6,
        "stress": 8,
        "blood_pressure": "145/90",
        "glucose": 118
    }

    prediction = {
        "risk_score": 82,
        "risk_level": "High"
    }

    shap_explanation = [
        "High BMI",
        "High Sugar Intake",
        "Low Sleep",
        "High Stress"
    ]
    
    logger.info(f"Querying RAG with question: {args.question}")
    
    response = pipeline.answer_question(
        question=args.question,
        user_profile=user_profile,
        prediction=prediction,
        shap_explanation=shap_explanation
    )
    
    print("\n" + "="*50)
    print("RETRIEVED CHUNKS & SIMILARITY SCORES")
    print("="*50)
    retrieved_chunks = response.pop('_retrieved_chunks', [])
    if not retrieved_chunks:
        print("No chunks retrieved.")
    for i, (chunk, score) in enumerate(retrieved_chunks):
        meta = chunk.get('metadata', {})
        print(f"\n[{i+1}] Source: {meta.get('document_name')} (Score: {score:.4f})")
        print(f"Text snippet: {chunk.get('text', '')[:200]}...")

    print("\n" + "="*50)
    print("FINAL JSON ANSWER")
    print("="*50)
    print(json.dumps(response, indent=4))
    
    print("\n" + "="*50)
    print("SOURCES")
    print("="*50)
    sources = response.get('sources', [])
    if sources:
        for s in sources:
            print(f"- {s}")
    else:
        print("No sources cited.")

if __name__ == "__main__":
    main()
