import os
import zipfile
from fastapi import UploadFile
 
UPLOAD_DIR = "uploads"
 
def save_zip(file: UploadFile, project_id: int):
    file_path = f"{UPLOAD_DIR}/{project_id}.zip"
 
    with open(file_path, "wb") as f:
        f.write(file.file.read())
 
    return file_path
 
 
def extract_zip(file_path: str, project_id: int):
    extract_path = f"{UPLOAD_DIR}/{project_id}"
 
    with zipfile.ZipFile(file_path, 'r') as zip_ref:
        zip_ref.extractall(extract_path)
 
    return extract_path