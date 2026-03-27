state_db = {}
 
def init_state(project_id):
    state_db[project_id] = {
        "step": "starting",
        "progress": 0,
        "status": "running",
        "context": []
    }
 
def set_state(project_id, step, progress):
    if project_id not in state_db:
        init_state(project_id)
 
    state_db[project_id]["step"] = step
    state_db[project_id]["progress"] = progress
 
def get_state(project_id):
    return state_db.setdefault(project_id, {
        "step":"starting",
        "progress":0,
        "status":"running",
        "context":[]
    })
 
def update_state(project_id, data):
    if project_id not in state_db:
        init_state(project_id)
    state_db[project_id].update(data)
 
def pause_project(project_id):
    state_db[project_id]["status"] = "paused"
 
def resume_project(project_id):
    state_db[project_id]["status"] = "running"
 
def add_context(project_id, text):
    state_db[project_id]["context"].append(text)
 