import os
from .pdf_loader import load_pdf
from .docx_loader import load_docx
from .txt_loader import load_txt
from .md_loader import load_markdown
from ..utils.logger import get_logger

logger = get_logger(__name__)

def load_document(file_path: str) -> list[dict]:
    """
    Routes the file to the appropriate loader based on its extension.
    Returns a list of dictionaries with 'text' and 'metadata'.
    """
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == '.pdf':
        return load_pdf(file_path)
    elif ext == '.docx':
        return load_docx(file_path)
    elif ext == '.txt':
        return load_txt(file_path)
    elif ext == '.md':
        return load_markdown(file_path)
    else:
        logger.warning(f"Unsupported file format: {ext} for file {file_path}")
        return []
