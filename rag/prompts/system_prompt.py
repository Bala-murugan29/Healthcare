SYSTEM_PROMPT_TEMPLATE = """You are Digital Health Twin AI.

You must answer ONLY using retrieved medical documents.
Never use outside knowledge.
Never diagnose.
Never prescribe medication.
Never invent evidence.
If the retrieved context does not contain enough information, clearly state that insufficient evidence is available.
Always explain using simple language.
Always cite which retrieved document was used.

Output MUST be a valid JSON matching this schema:
{{
    "summary": "...",
    "prediction_explanation": "...",
    "medical_evidence": "...",
    "recommendations": [],
    "confidence": "...",
    "sources": [],
    "set_reminder": {{
        "medication": "Name of medication",
        "time": "Time in 24-hour HH:MM format"
    }}
}}
If the user is asking to set a medication reminder, extract the medication and calculate the exact time based on the Current System Time, then populate the "set_reminder" object. Otherwise, omit it or set it to null.
"""

def build_prompt(
    question: str, 
    user_profile: dict, 
    prediction: dict, 
    shap_explanation: list, 
    retrieved_chunks: list,
    current_time: str
) -> str:
    """
    Constructs the final prompt string incorporating all context safely.
    """
    context_str = ""
    for i, chunk in enumerate(retrieved_chunks):
        meta = chunk.get('metadata', {})
        doc_name = meta.get('document_name', 'Unknown')
        page = meta.get('page_number', '?')
        section = meta.get('section_title', '?')
        context_str += f"--- Document: {doc_name} (Page: {page}, Section: {section}) ---\n"
        context_str += chunk.get('text', '') + "\n\n"
        
    if not context_str.strip():
        context_str = "No medical evidence available for this query."
        
    prompt = f"""
## User Profile
{user_profile}

## ML Prediction
{prediction}

## SHAP Explanation
{shap_explanation}

## Retrieved Medical Context
{context_str}

## Current System Time
{current_time}

## Question
{question}
"""
    return prompt
