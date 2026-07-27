import re

def load_markdown(file_path: str) -> list[dict]:
    """
    Extracts text from a Markdown file.
    Attempts to capture section titles based on ATX headings (#).
    """
    doc_data = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        current_section = "unknown"
        current_text = []
        
        for line in lines:
            # Check for heading
            match = re.match(r'^(#{1,6})\s+(.*)', line)
            if match:
                # Save previous section
                if current_text:
                    text_joined = "".join(current_text).strip()
                    if text_joined:
                        doc_data.append({
                            "text": text_joined,
                            "metadata": {
                                "page_number": 1,
                                "section_title": current_section
                            }
                        })
                current_text = []
                current_section = match.group(2).strip()
            else:
                current_text.append(line)
                
        # Append last section
        if current_text:
            text_joined = "".join(current_text).strip()
            if text_joined:
                doc_data.append({
                    "text": text_joined,
                    "metadata": {
                        "page_number": 1,
                        "section_title": current_section
                    }
                })
                
    except Exception as e:
        raise RuntimeError(f"Error loading MD {file_path}: {e}")
        
    return doc_data
