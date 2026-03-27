import os
from dotenv import load_dotenv
from openai import OpenAI
from app.services.state_store import get_state
 
load_dotenv(dotenv_path="app/.env")
 
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
  
 
def generate_ai_answer(project_id, query, context_chunks):
 
    # Safe chunk handling
    context_text = "\n\n".join(
        chunk.get("text") or chunk.get("content") or str(chunk)
        for chunk in context_chunks
    )
 
    # Add user context
    state = get_state(project_id)
    user_context = "\n".join(state.get("context", []))
 
    final_context = user_context + "\n\n" + context_text
 
    prompt = f"""
    You are a senior backend engineer.
    
    IMPORTANT:
    - Answer ONLY based on the given project context
    - Do NOT give generic answers
    - If context is insufficient, say "Not enough project data"
    
    PROJECT CONTEXT:
    {final_context}
    
    QUESTION:
    {query}
    
    Explain specifically using project code structure, APIs, and flow.
    """
 
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
 
    return response.choices[0].message.content
 
def call_llm(prompt: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # or your model
        messages=[
            {"role": "system", "content": "You are a software architect."},
            {"role": "user", "content": prompt},
        ],
    )
 
    return response.choices[0].message.content