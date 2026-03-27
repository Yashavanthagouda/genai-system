import os
import time
 
SKIP_DIRS = ["venv", "__pycache__", ".git", "node_modules"]
 
 
def stream_analysis(project_path):
    files = []
 
    # Collect files
    for root, dirs, filenames in os.walk(project_path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
 
        for f in filenames:
            if f.endswith(".py"):
                files.append(os.path.join(root, f))
 
    total = len(files)
 
    for i, file in enumerate(files, start=1):
        percent = int((i / total) * 100)
 
        yield {
            "stage": "processing",
            "message": f"Processing file {i}/{total}: {os.path.basename(file)}",
            "progress": percent
        }
 
        time.sleep(0.1)
 
    yield {
        "stage": "completed",
        "message": "Preprocessing complete",
        "progress": 100
    }