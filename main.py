
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal, Optional

app = FastAPI()

# Task Model
class Task(BaseModel):
    task_id: int
    title: str
    status: Literal["pending", "in progress", "completed"]

# In-memory storage
tasks = []

# POST: Add a new task
@app.post("/tasks")
def add_task(task: Task):
    tasks.append(task)
    return {"message": "Task added successfully", "task": task}

# GET: List all tasks with optional status filter
@app.get("/tasks")
def get_tasks(status: Optional[Literal["pending", "in progress", "completed"]] = None):
    if status:
        return [task for task in tasks if task.status == status]
    return tasks

# GET: Fetch a task by ID
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task.task_id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

# PATCH: Update only task status
@app.patch("/tasks/{task_id}/status")
def update_status(task_id: int, status: Literal["pending", "in progress", "completed"]):
    for task in tasks:
        if task.task_id == task_id:
            task.status = status
            return {"message": "Task status updated successfully", "task": task}
    raise HTTPException(status_code=404, detail="Task not found")
