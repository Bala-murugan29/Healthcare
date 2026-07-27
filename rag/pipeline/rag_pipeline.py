from typing import Dict, List, Any
from datetime import datetime
from ..retrieval.retriever import Retriever
from ..llm.gemma_client import GemmaClient
from ..prompts.system_prompt import SYSTEM_PROMPT_TEMPLATE, build_prompt
from ..utils.logger import get_logger

logger = get_logger(__name__)

class RAGPipeline:
    def __init__(self, retriever: Retriever, llm_client: GemmaClient):
        self.retriever = retriever
        self.llm_client = llm_client

    def answer_question(
        self,
        question: str,
        user_profile: Dict[str, Any],
        prediction: Dict[str, Any],
        shap_explanation: List[str]
    ) -> Dict[str, Any]:
        """
        Executes the full RAG flow:
        1. Retrieves relevant documents based on the question.
        2. Constructs the prompt.
        3. Calls the LLM to generate the answer.
        """
        logger.info(f"Retrieving context for question: {question}")
        retrieved_results = self.retriever.search(question)
        
        # Extract chunks and scores
        retrieved_chunks = [result[0] for result in retrieved_results]
        
        # Log retrieved sources
        for i, (chunk, score) in enumerate(retrieved_results):
            meta = chunk.get('metadata', {})
            doc_name = meta.get('document_name', 'Unknown')
            logger.info(f"Retrieved Context {i+1}: {doc_name} (Score: {score:.4f})")
            
        logger.info("Building prompt")
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
        user_prompt = build_prompt(
            question=question,
            user_profile=user_profile,
            prediction=prediction,
            shap_explanation=shap_explanation,
            retrieved_chunks=retrieved_chunks,
            current_time=current_time
        )
        
        logger.info("Calling Gemma LLM")
        response = self.llm_client.generate(
            system_prompt=SYSTEM_PROMPT_TEMPLATE,
            user_prompt=user_prompt
        )
        
        # Inject sources into response if not already populated correctly by the LLM
        sources = []
        for chunk, score in retrieved_results:
            meta = chunk.get('metadata', {})
            doc_name = meta.get('document_name', 'Unknown')
            page = meta.get('page_number', '?')
            source_entry = f"{doc_name} (Page {page})"
            if source_entry not in sources:
                sources.append(source_entry)
                
        # The LLM is instructed to output JSON matching a schema.
        # Ensure 'sources' has our explicit sources if LLM didn't fill it.
        if not response.get('sources'):
            response['sources'] = sources
            
        # Add internal retrieved_chunks info for the query script to print if needed
        response['_retrieved_chunks'] = retrieved_results
        
        return response
