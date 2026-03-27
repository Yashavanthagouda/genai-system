from app.agents.structure_agent import analyze_structure
from app.agents.chunk_agent import process_chunks
from app.agents.embedding_agent import embed_chunks
from app.agents.doc_agent import generate_summary
from app.services.state_store import init_state, update_state, get_state,set_state
from app.services.llm_service import call_llm_with_trace
from app.services.state_store import get_state
from app.core.langfuse import langfuse
from app.agents.structure_agent import analyze_structure
from opentelemetry import trace
 
def check_paused(project_id):
    state = get_state(project_id)
    if state.get("status") == "paused":
        raise Exception("Processing paused")
 

tracer = trace.get_tracer(__name__)
 
def run_analysis(project, db):
 
    with tracer.start_as_current_span("project-analysis") as span:
        span.set_attribute("project.id", project.id)
        span.set_attribute("file.path", project.file_path)
 
        result = analyze_structure(project.file_path)
 
        span.set_attribute("result.total_files", result.get("total_files"))
 
        return result
 
 
 
def wait_if_paused(project_id):
    import time
    while get_state(project_id).get("status") == "paused":
        time.sleep(1)