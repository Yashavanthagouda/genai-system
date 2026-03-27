import os
 
def analyze_structure(project_path):
    files = []
    for root, _, filenames in os.walk(project_path):
        for f in filenames:
            files.append(os.path.join(root, f))
    return {
        "total_files": len(files),
        "sample_files": files[:10]
    }