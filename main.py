from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class TaskCreate(BaseModel):
    title: str


class TaskUpdate(BaseModel):
    title: str | None = None
    done: bool | None = None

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
def create_task(task: TaskCreate):
    if not task.title:
        raise HTTPException(status_code=400, detail="Bad request; task title is missing")

    newtask = {
        "id": len(tasks) + 1,
        "title": task.title,
        "done": False,
    }

    tasks.append(newtask)
    return newtask

@app.get("/tasks", status_code=200)
def read_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def read_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
        
    raise HTTPException(status_code=404, detail={"error": "Task not found"})

@app.put("/tasks/{task_id}")
def update_task(task_id: int, update: TaskUpdate):
    for task in tasks:
        if task["id"] == task_id:
            if update.title is not None:
                task["title"] = update.title
            if update.done is not None:
                task["done"] = update.done
            return task

    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return



    raise HTTPException(status_code=404, detail="Task not found")