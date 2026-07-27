def load_txt(file_path: str) -> list[dict]:
    """
    Extracts text from a generic text file.
    Returns a single dict in a list.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
            if text.strip():
                return [{
                    "text": text,
                    "metadata": {
                        "page_number": 1,
                        "section_title": "unknown"
                    }
                }]
        return []
    except Exception as e:
        raise RuntimeError(f"Error loading TXT {file_path}: {e}")
