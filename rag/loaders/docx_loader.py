import docx

def load_docx(file_path: str) -> list[dict]:
    """
    Extracts text from a DOCX file.
    Attempts to capture section titles based on Heading styles.
    Returns a list of dicts.
    """
    doc_data = []
    try:
        doc = docx.Document(file_path)
        current_section = "unknown"
        current_text = []
        
        for para in doc.paragraphs:
            text = para.text.strip()
            if not text:
                continue
            
            # Simple heuristic for section title
            if para.style.name.startswith('Heading'):
                # Save previous section if exists
                if current_text:
                    doc_data.append({
                        "text": "\n".join(current_text),
                        "metadata": {
                            "page_number": 1, # DOCX doesn't have native page numbers easily accessible
                            "section_title": current_section
                        }
                    })
                    current_text = []
                current_section = text
            else:
                current_text.append(text)
                
        # Append the last section
        if current_text:
            doc_data.append({
                "text": "\n".join(current_text),
                "metadata": {
                    "page_number": 1,
                    "section_title": current_section
                }
            })
            
    except Exception as e:
        raise RuntimeError(f"Error loading DOCX {file_path}: {e}")
    
    return doc_data
