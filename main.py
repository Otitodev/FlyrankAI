from fastapi import FastAPI, HTTPException

app = FastAPI()

tasks = [
    {"id": 1, "title": "Wash clohtes", "done": False},
    {"id": 2, "title": "Debug old project code", "done": True},
    {"id": 3, "title": "Call dad", "done": True}
]

@app.get("/")
def read_root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health")
def read_health():
    return {"status": "ok"}

@app.post("/tasks", status_code=201)
def create_task(task: dict):
    title = task.get("title")

    if not title:
        raise HTTPException(status_code=400, detail="Bad request; task title is missing")
    
    newtask = {
        "id" : len(tasks) + 1,
        "title" : title,
        "done" : False
    }

    tasks.append(newtask)
    return newtask

@app.get("/tasks")
def read_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def read_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
        else:
            raise HTTPException(status_code=404, detail={"error": "Task 99 not found"})