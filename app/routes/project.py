import os
import shutil
import subprocess
import zipfile
 
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
 
from app.database import get_db
from app.utils.dependencies import get_current_user
from app.services.analyzer import analyze_project
from app.services.chunker import chunk_project
from fastapi.responses import StreamingResponse
import json
from app.services.progress_analyzer import stream_analysis
from app.services.search_store import search_project
from fastapi import APIRouter
from app.services.analyzer import chunk_code
from app.services.search_store import store_project_embeddings,get_relevant_chunks
from app.agents.orchestrator import run_analysis
from app.services.state_store import pause_project, resume_project, get_state
from app.services.ai_service import generate_ai_answer
from app.services.report_service import generate_sde_report
from app.services.diagram_service import generate_architecture_diagram,generate_flow_diagram,generate_sequence_diagram,generate_er_diagram
from app.services.export_service import generate_markdown,generate_pdf
from fastapi.responses import FileResponse
from app.models.models import Project


router = APIRouter()


@router.get("/{project_id}/search")
def search_code(project_id: int, query: str):
    results = search_project(project_id, query)
 
    return {
        "query": query,
        "results": results
    }
 
router = APIRouter(prefix="/project", tags=["Project"])
 
UPLOAD_DIR = "uploads"
 
# Ensure uploads folder exists
os.makedirs(UPLOAD_DIR, exist_ok=True)
 
 
# CREATE PROJECT FROM ZIP
@router.post("/upload")
def create_project_from_zip(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    if not file.filename.endswith(".zip"):
        raise HTTPException(status_code=400, detail="Only ZIP files allowed")
 
    # Save ZIP
    project = Project(owner_id=user)
    db.add(project)
    db.commit()
    db.refresh(project)
 
    project_path = os.path.join(UPLOAD_DIR, str(project.id))
    os.makedirs(project_path, exist_ok=True)
 
    zip_path = os.path.join(project_path, file.filename)
 
    with open(zip_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
 
    # Extract ZIP
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(project_path)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ZIP file")
 
    return {
        "message": "ZIP uploaded & extracted",
        "project_id": project.id
    }
 
 
# CREATE PROJECT FROM GIT REPO
@router.post("/project/repo")
def create_project_from_repo(
    repo_url: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    try:
        # Step 1: Create empty project (to get ID)
        project = Project(owner_id=user)
        db.add(project)
        db.commit()
        db.refresh(project)
 
        # Step 2: Create folder path
        project_path = os.path.join(UPLOAD_DIR, str(project.id))
 
        os.makedirs(project_path, exist_ok=True)
 
        # Step 3: Clone repo
        subprocess.run(
            ["git", "clone", repo_url, project_path],
            check=True
        )
 
        # Step 4: Extract repo name
        repo_name = repo_url.split("/")[-1].replace(".git", "")
 
        # Step 5: UPDATE project data
        project.name = repo_name
        project.repo = repo_url
        project.file_path = project_path
 
        db.commit()
 
        return {
            "message": "Repo cloned successfully",
            "project_id": project.id,
            "path": project_path
        }
 
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
 
 
# ANALYZE PROJECT STRUCTURE
@router.get("/{project_id}/analyze")
def analyze_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
 
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
 
    result =run_analysis(project,db)

    return result
    
 
 
# GET ALL PROJECTS
@router.get("/")
def get_projects(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    projects = db.query(Project).filter(
        Project.owner_id == user
    ).all()
 
    return projects
  
 
@router.get("/{project_id}/chunks")
def get_project_chunks(
    project_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    project = db.query(Project).filter(
        Project.id == project_id,
        Project.owner_id == user
    ).first()
 
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
 
    chunks = chunk_project(project.file_path)
 
    return {
        "total_chunks": len(chunks),
        "chunks": chunks[:50]  # limit for now
    }
 
 
@router.get("/{project_id}/analyze-stream")
def analyze_project_stream(
    project_id: int,
    token:str,
    db: Session = Depends(get_db),
    #user=Depends(get_current_user)
):
    project = db.query(Project).filter(
        Project.id == project_id,
        # Project.owner_id == user.id
    ).first()
 
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
 
    def event_generator():
        for update in stream_analysis(project.file_path):
            yield f"data: {json.dumps(update)}\n\n"
 
    return StreamingResponse(event_generator(), media_type="text/event-stream")

 
@router.get("/{project_id}/search")
def search_code(project_id: int, query: str):
    results = search_project(project_id, query)
 
    return {
        "query": query,
        "results": results
    }
  
 
@router.post("/{project_id}/pause")
def pause(project_id: int):
    pause_project(project_id)
    return {"status": "paused"}
 
 
@router.post("/{project_id}/resume")
def resume(project_id: int):
    resume_project(project_id)
    return {"status": "resumed"}
 
 
@router.get("/{project_id}/status")
def status(project_id: int):
    return get_state(project_id)

 
@router.get("/{project_id}/ask")
def ask_ai(project_id: int, query: str):
 
    state = get_state(project_id)
 
    chunks = get_relevant_chunks(project_id, query)
    answer = generate_ai_answer(project_id,query, chunks)
 
    return {
        "current_step": state.get("step"),
        "progress": state.get("progress"),
        "answer": answer
    }


@router.post("/{project_id}/pause")
def pause_analysis(project_id: int):
    pause(project_id)
    return {"message": "Analysis paused"}

@router.post("/{project_id}/resume")
def resume_analysis(project_id: int):
    resume(project_id)
    return {"message": "Analysis resumed"}


@router.post("/{project_id}/context")
def add_context_api(project_id: int, text: str):
    state = get_state(project_id)

    if "context" not in state:
        state["context"]=[]

    state["context"].append(text)

    return {"message": "context added"}

@router.get("/{project_id}/report/sde")
def get_sde_report(project_id: int):
    return generate_sde_report(project_id)
 

@router.get("/{project_id}/diagram/architecture")
def architecture(project_id: int):
    return generate_architecture_diagram(project_id)


@router.get("/{project_id}/export/md")
def export_md(project_id: int):
    return generate_markdown(project_id)
 

@router.get("/{project_id}/export/md")
def export_markdown(project_id: int):
    md = generate_markdown(project_id)
    return {"markdown": md}

 
@router.get("/{project_id}/export/pdf")
def export_pdf(project_id: int):
    file_path = generate_pdf(project_id)
    return FileResponse(file_path, media_type="application/pdf", filename="report.pdf")


@router.get("/{project_id}/diagram/flow")
def flow(project_id: int):
    return generate_flow_diagram(project_id)
 
@router.get("/{project_id}/diagram/sequence")
def sequence(project_id: int):
    return generate_sequence_diagram(project_id)
 
@router.get("/{project_id}/diagram/er")
def er(project_id: int):
    return generate_er_diagram(project_id)
 