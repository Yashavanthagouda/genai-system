import os
import ast
 
SKIP_DIRS = ["venv", "__pycache__", ".git", "node_modules"]
 
 
def extract_chunks_from_file(file_path):
    chunks = []
 
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
 
        tree = ast.parse(content)
 
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                chunks.append({
                    "type": "function",
                    "name": node.name,
                    "line": node.lineno,
                    "file": file_path
                })
 
            elif isinstance(node, ast.ClassDef):
                chunks.append({
                    "type": "class",
                    "name": node.name,
                    "line": node.lineno,
                    "file": file_path
                })
 
    except Exception:
        pass
 
    return chunks
 
 
def chunk_project(project_path):
    all_chunks = []
 
    for root, dirs, files in os.walk(project_path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
 
        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)
                chunks = extract_chunks_from_file(file_path)
                all_chunks.extend(chunks)
 
    return all_chunks