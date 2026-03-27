from app.database import SessionLocal, engine, Base
from app.models.models import User, Project
import app.models.models
 
# Create tables (if not exist)
Base.metadata.create_all(bind=engine)
 
db = SessionLocal()
 
# create user
user = User(name="Admin User", email="yashavpatil@deloitte.com")
 
# create project
project = Project(
    name="AI Project",
    status="completed",
    file_path="C:/Projects/Genai-system/app",
    token_usage=100,
    latency=1.5
)
 
db.add(user)
db.add(project)
 
db.commit()
db.close()
 
print("Data inserted successfully")
 