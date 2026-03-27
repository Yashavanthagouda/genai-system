from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.deps import get_db
from app.models.models import User, Project
 
router = APIRouter(prefix="/admin", tags=["Admin"])
 
# ---------------- USERS ----------------
@router.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()
 
 
# ---------------- PROJECTS ----------------
@router.get("/projects")
def get_projects(db: Session = Depends(get_db)):
    return db.query(Project).all()
 
 
@router.delete("/project/{project_id}")
def delete_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
 
    if project:
        db.delete(project)
        db.commit()
        return {"message": "deleted"}
 
    return {"message": "not found"}
 
 
# ---------------- ANALYTICS ----------------
@router.get("/analytics")
def analytics(db: Session = Depends(get_db)):
    projects = db.query(Project).all()
 
    total_tokens = sum(p.token_usage or 0 for p in projects)
 
    return {
        "total_projects": len(projects),
        "total_tokens_used": total_tokens,
        "avg_latency": sum(p.latency or 0 for p in projects) / len(projects) if projects else 0
    }
 
 
# ---------------- HEALTH ----------------
@router.get("/health")
def health(db: Session = Depends(get_db)):
    running = db.query(Project).filter(Project.status != "completed").all()
    completed = db.query(Project).filter(Project.status == "completed").all()
 
    return {
        "running_projects": running,
        "completed_projects": completed
    }


@router.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    total_users=db.query(User).count()
    total_projects=db.query(Project).count()
    completed=db.query(Project).filter(Project.status == "completed").count()

    return{
        "total_users":total_users,
        "total_projects":total_projects,
        "completed_projects":completed
    }
