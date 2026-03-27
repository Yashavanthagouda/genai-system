from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
 
# Absolute DB path 
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "app.db")
 
DATABASE_URL = f"sqlite:///{DB_PATH}"
 
print("USING DB:", DB_PATH)
 
# Engine 
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
 
# Session
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)
 
# Base
Base = declarative_base()
 
# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()