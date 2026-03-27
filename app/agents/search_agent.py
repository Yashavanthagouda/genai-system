from app.services.search_store import search_project
 
def search_agent(project_id, query):
    return search_project(project_id, query)