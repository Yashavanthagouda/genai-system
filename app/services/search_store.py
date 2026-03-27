from app.services.embedding_service import EmbeddingService
 
project_embeddings = {}
 
def store_project_embeddings(project_id, chunks):
    service = EmbeddingService()
    service.create_embeddings(chunks)
    project_embeddings[project_id] = service
 
def search_project(project_id, query):
    service = project_embeddings.get(project_id)
 
    if not service:
        return []
 
    return service.search(query)


def get_relevant_chunks(project_id, query):
    service = project_embeddings.get(project_id)
 
    if not service:
        return []
 
    return service.search(query)