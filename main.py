from fastapi import FastAPI

app = FastAPI()

tasks = [
    {"id": 1, "title": "Buy milk", "done": False},
    {"id": 2, "title": "Write code", "done": True},
    {"id": 3, "title": "Walk the dog", "done": False}
]

@app.get("/")
def read_root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health")
def read_health():
    return {"status": "ok"}

@app.post("/tasks")
def create_task(task: dict):
    task_id = len(tasks) + 1
    task["id"] = task_id
    tasks.append(task)
    return task

@app.get("/tasks")
def read_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def read_task(task_id: int):
    for task in tasks:
        if task[id] == task_id:
            return task