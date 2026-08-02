from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class TaskCreate(BaseModel):
    title: str | None = None


class TaskUpdate(BaseModel):
    title: str | None = None
    done: bool | None = None

tasks = [
    {"id": 1, "title": "Wash clohtes", "done": False},
    {"id": 2, "title": "Debug old project code", "done": True},
    {"id": 3, "title": "Call dad", "done": True}
]

@app.get("/", summary="API info", description="Describes this API and lists its endpoints.")
def read_root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health", summary="Health check", description="Reports whether the server is alive.")
def read_health():
    return {"status": "ok"}

@app.post("/tasks", status_code=201, summary="Create a task", description="Creates a task from a title. Fails with 400 if the title is missing or empty.")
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

@app.get("/tasks", status_code=200, summary="List tasks", description="Returns every task currently in memory.")
def read_tasks():
    return tasks

@app.get("/tasks/{task_id}", summary="Get a task", description="Returns a single task by id, or 404 if it doesn't exist.")
def read_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(status_code=404, detail={"error": f"Task {task_id} not found"})

@app.put("/tasks/{task_id}", summary="Update a task", description="Replaces a task's title and/or done status. 404 if the id doesn't exist.")
def update_task(task_id: int, update: TaskUpdate):
    for task in tasks:
        if task["id"] == task_id:
            if update.title is not None:
                task["title"] = update.title
            if update.done is not None:
                task["done"] = update.done
            return task

    raise HTTPException(status_code=404, detail={"error": f"Task {task_id} not found"})

@app.delete("/tasks/{task_id}", status_code=204, summary="Delete a task", description="Removes a task by id. 404 if the id doesn't exist.")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return

    raise HTTPException(status_code=404, detail={"error": f"Task {task_id} not found"})