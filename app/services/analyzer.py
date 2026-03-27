import os
 
 
SKIP_DIRS = ["venv", "__pycache__", ".git", "node_modules"]
 
 
# Detect Project Type (FastAPI / Django / Flask)
def detect_project_type(project_path: str):
    req_file = os.path.join(project_path, "requirements.txt")
 
    if os.path.exists(req_file):
        with open(req_file, "r", encoding="utf-8") as f:
            content = f.read().lower()
 
            if "fastapi" in content:
                return "Python FastAPI"
            elif "django" in content:
                return "Python Django"
            elif "flask" in content:
                return "Python Flask"
 
    return "Unknown"
 
 
# Count API Endpoints (FastAPI)
def count_fastapi_routes(project_path: str):
    count = 0
 
    for root, dirs, files in os.walk(project_path):
        # Skip unwanted folders
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
 
        for file in files:
            if file.endswith(".py"):
                try:
                    with open(os.path.join(root, file), encoding="utf-8") as f:
                        content = f.read()
 
                        count += content.count("@app.get")
                        count += content.count("@app.post")
                        count += content.count("@app.put")
                        count += content.count("@app.delete")
 
                        count += content.count("@router.get")
                        count += content.count("@router.post")
                        count += content.count("@router.put")
                        count += content.count("@router.delete")
 
                except:
                    pass
 
    return count
 
 
# Find Entry Points (main.py etc.)
def find_entry_points(project_path: str):
    entry_points = []
 
    for root, dirs, files in os.walk(project_path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
 
        for file in files:
            if file in ["main.py", "app.py", "run.py"]:
                entry_points.append(os.path.join(root, file))
 
    return entry_points
 
 
#Count total files
def count_total_files(project_path: str):
    total = 0
 
    for root, dirs, files in os.walk(project_path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        total += len(files)
 
    return total
 
 
#Find Important Files
def find_important_files(project_path: str):
    important = []
 
    for root, dirs, files in os.walk(project_path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
 
        for file in files:
            if file in ["requirements.txt", "Dockerfile", ".env"]:
                important.append(os.path.join(root, file))
 
    return important
 
 
# MAIN ANALYZER FUNCTION
def analyze_project(project_path: str):
    project_type = detect_project_type(project_path)
    total_files = count_total_files(project_path)
    entry_points = find_entry_points(project_path)
    important_files = find_important_files(project_path)
 
    api_count = 0
    if "FastAPI" in project_type:
        api_count = count_fastapi_routes(project_path)
 
    return {
        "project_type": project_type,
        "total_files": total_files,
        "important_files": important_files,
        "entry_points": entry_points,
        "api_endpoints": api_count,
        "message": f"Detected: {project_type} project"
    }
 
def chunk_code(file_path):
    chunks = []
    
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
 
        lines = content.split("\n")
 
        chunk = []
        for line in lines:
            chunk.append(line)
 
            if len(chunk) >= 20:
                chunks.append("\n".join(chunk))
                chunk = []
 
        if chunk:
            chunks.append("\n".join(chunk))
 
    except:
        pass
 
    return chunks 