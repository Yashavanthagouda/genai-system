from fastapi import FastAPI
from app.database import engine, Base
from app.routes import auth, project as project_routes, admin
 
# import models ONCE (important)
from app.models.models import Base, User, Project
 
app = FastAPI(title="GenAI System")
 
# create tables
Base.metadata.create_all(bind=engine)
 
# include routes
app.include_router(admin.router)
app.include_router(auth.router)
app.include_router(project_routes.router)
 
@app.get("/")
def root():
    return {"message": "Server Running"}