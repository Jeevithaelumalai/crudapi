from fastapi import FastAPI, HTTPException,status,Response
from pydantic import BaseModel
from typing import Optional
app = FastAPI()

tasks = [
    {"id": 1, "title": "Learn FastAPI", "done": False},
    {"id": 2, "title": "Build a CRUD API", "done": False},
    {"id": 3, "title": "TEST ENDPOINT", "done": True}
]
class Task(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = False

@app.get("/")
def root():
    return {
        "name": "Task API", 
        "version": "1.0",
        "endpoint":["/tasks"]
    }
@app.get("/health")
def health():
    return {
        "status": "ok"
    }
@app.get("/tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(
        status_code=404, 
        detail={"error": f"Task {task_id} not found"}
        )
@app.post("/tasks",status_code=status.HTTP_201_CREATED)
def create_task(task: Task):
    if task.title is None:
        raise HTTPException(
            status_code=400,
            detail={"error": "Title is required"}
        )

    if not task.title.strip():
        raise HTTPException(
            status_code=400,
            detail={"error": "Task title cannot be empty"}
        )
    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "done": False
    }
    tasks.append(new_task)
    return new_task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    for t in tasks:
        if t["id"] == task_id:
            if task.title is not None:
                if not task.title.strip():
                    raise HTTPException(
                        status_code=400,
                        detail={"error": "Task title cannot be empty"}
                    )
                t["title"] = task.title
            t["done"] = task.done
            return t
    raise HTTPException(
        status_code=404, 
        detail={"error": f"Task {task_id} not found"}
    )
@app.delete("/tasks/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            del tasks[i]
            return Response(status_code=status.HTTP_204_NO_CONTENT)
    raise HTTPException(
        status_code=404, 
        detail={"error": f"Task {task_id} not found"}
    )
    