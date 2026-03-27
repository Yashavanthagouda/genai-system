from app.services.search_store import get_relevant_chunks
from app.services.ai_service import call_llm
from app.services.llm_service import call_llm_with_trace



def generate_architecture_diagram(project_id):
    chunks = get_relevant_chunks(project_id, "architecture components services")
 
    context = "\n".join([str(c) for c in chunks])
 
    prompt = f"""
Generate a Mermaid diagram (graph TD) for system architecture.
 
Context:
{context}
 
Return ONLY Mermaid code.
"""
 
    return call_llm_with_trace(prompt,project_id)


def generate_flow_diagram(project_id):
    chunks = get_relevant_chunks(project_id, "business flow logic")
 
    context = "\n".join([str(c) for c in chunks])
 
    prompt = f"""
Generate a Mermaid flowchart showing system flow.
 
Context:
{context}
 
Return ONLY Mermaid code.
"""
    return call_llm_with_trace(prompt,project_id)


def generate_sequence_diagram(project_id):
    chunks = get_relevant_chunks(project_id, "api interaction request response")
 
    context = "\n".join([str(c) for c in chunks])
 
    prompt = f"""
Generate a Mermaid sequence diagram for API interactions.
 
Context:
{context}
 
Return ONLY Mermaid code.
"""
    return call_llm_with_trace(prompt,project_id)


def generate_er_diagram(project_id):
    chunks = get_relevant_chunks(project_id, "database models schema tables")
 
    context = "\n".join([str(c) for c in chunks])
 
    prompt = f"""
Generate a Mermaid ER diagram for database schema.
 
Context:
{context}
 
Return ONLY Mermaid code.
"""
    return call_llm_with_trace(prompt,project_id)