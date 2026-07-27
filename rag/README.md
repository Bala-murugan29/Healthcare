# Digital Health Twin - RAG Module

This is a standalone Retrieval-Augmented Generation (RAG) module designed to answer healthcare questions using medical documents.

## Features
- **Supported Documents:** PDF, DOCX, TXT, Markdown.
- **Chunking:** Splits text into chunks of 800 words with a 150-word overlap.
- **Embeddings:** Generates embeddings using `sentence-transformers` (`BAAI/bge-base-en-v1.5`) in batches.
- **Vector Store:** Local, persistent ChromaDB for storing and retrieving document vectors.
- **LLM Integration:** Connects to a local Gemma model (Gemma 3/4 27B) via an OpenAI-compatible endpoint.
- **Strict Guidelines:** The system prompt enforces strict rules: answers must be solely based on retrieved context, no hallucination, no diagnosis or prescription.

## Setup Instructions

1. **Install Dependencies:**
   Ensure you have a Python environment (3.8+ recommended), then install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configuration:**
   - Review `config.py` to adjust embedding models, LLM endpoint URLs (`GEMMA_BASE_URL`), or chunk sizes.
   - The default Gemma endpoint is `http://192.168.56.1:1234/v1`.

3. **Add Documents:**
   Place your medical documents (`.pdf`, `.docx`, `.txt`, `.md`) into the `documents/` folder.

## Usage

### 1. Ingest Documents
Run the ingest script to read the documents, chunk them, generate embeddings, and store them in the ChromaDB vector database.
```bash
python ingest.py
```

### 2. Query the RAG
Run the query script to ask a question. The script uses a mock user profile, ML prediction, and SHAP explanation, fetches relevant medical context, and calls the Gemma model.
```bash
python query.py --question "What is the recommended treatment for high blood pressure based on the provided documents?"
```

The output will include:
- The top 5 retrieved chunks with their similarity scores.
- A structured JSON response containing the summary, prediction explanation, medical evidence, recommendations, confidence score, and sources.
- A separate printout of the sources cited.

## Project Structure
- `config.py`: Global configurations.
- `requirements.txt`: Python dependencies.
- `loaders/`: Modules for reading PDF, DOCX, TXT, and MD files.
- `chunking/`: Text splitting and chunk management.
- `embeddings/`: Embedding generation using `sentence-transformers`.
- `vector_store/`: Persistent ChromaDB management.
- `retrieval/`: Semantic search component.
- `prompts/`: System prompt template and prompt builder.
- `llm/`: Integration with the Gemma LLM API.
- `pipeline/`: Orchestrates the RAG flow.
- `ingest.py`: CLI script for document ingestion.
- `query.py`: CLI script for answering user questions.
