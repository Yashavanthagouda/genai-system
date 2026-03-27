from sqlalchemy import Column, Integer, String, Float,ForeignKey
from app.database import Base

 

class User(Base):
    __tablename__ = "users"
 
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String,unique=True,index=True)
    password = Column(String)

class Project(Base):
    __tablename__ = "projects"
 
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    status = Column(String)
    file_path= Column(String)
    owner_id=Column(Integer,ForeignKey("users.id"))
    token_usage=Column(Integer,nullable=True)
    latency = Column(Float,nullable=True)

