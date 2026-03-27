from app.services.search_store import get_relevant_chunks
from app.services.ai_service import call_llm
from app.services.llm_service import call_llm_with_trace


def generate_sde_report(project_id: int):
    chunks = get_relevant_chunks(project_id, "architecture api database flow")
 
    context = "\n\n".join([
        chunk.get("text") or chunk.get("content") or str(chunk)
        for chunk in chunks
    ])
 
    prompt = f"""
You are a senior software engineer.
 
Generate a structured technical report with these sections:
 
1. Architecture Overview
2. API Design
3. Database Schema
4. Code Structure
5. Setup Instructions
6. Key Observations
 
Use ONLY the project context below.
 
Context:
{context}
"""
 
    return call_llm_with_trace(prompt,project_id)
 

def generate_pm_report(project_id: int):
    chunks = get_relevant_chunks(project_id, "features user flow business logic")
 
    context = "\n\n".join([str(c) for c in chunks])
 
    prompt = f"""
Generate a PRODUCT MANAGER report:
 
1. Feature List
2. User Flow
3. Business Logic
4. Integrations
5. Limitations
 
Use simple language.
Context:
{context}
"""
    return call_llm_with_trace(prompt,project_id)
 