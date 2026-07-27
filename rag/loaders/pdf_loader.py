import pypdf

def load_pdf(file_path: str) -> list[dict]:
    """
    Extracts text from a PDF file page by page using pypdf.
    Returns a list of dicts containing text and metadata.
    """
    doc_data = []
    try:
        with open(file_path, "rb") as file:
            reader = pypdf.PdfReader(file)
            for page_num in range(len(reader.pages)):
                page = reader.pages[page_num]
                text = page.extract_text()
                if text and text.strip():
                    doc_data.append({
                        "text": text,
                        "metadata": {
                            "page_number": page_num + 1,
                            "section_title": "unknown"
                        }
                    })
    except Exception as e:
        raise RuntimeError(f"Error loading PDF {file_path}: {e}")
    return doc_data
