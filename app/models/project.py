from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base
 
class Project(Base):
    __tablename__ = "projects"
 
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String,nullable=True)
    owner_id = Column(Integer, ForeignKey("users.id"))
    file_path=Column(String, nullable=True)
    repo=Column(String, nullable=True) 