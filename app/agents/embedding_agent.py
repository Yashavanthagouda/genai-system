from app.services.search_store import store_project_embeddings
 
def embed_chunks(project_id,chunks):
    store_project_embeddings(project_id,chunks)
    return {"status": "embedded", "count": len(chunks)}