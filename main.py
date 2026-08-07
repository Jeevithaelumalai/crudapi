from fastapi import FastAPI, HTTPException,status,Response
from pydantic import BaseModel
from typing import Optional
import sqlite3
conn=sqlite3.connect('tasks.db',check_same_thread=False)
cursor=conn.cursor()

cursor.execute(""" 
               CREATE TABLE IF NOT EXISTS tasks (
               id INTEGER PRIMARY KEY AUTOINCREMENT, 
               title TEXT NOT NULL, 
               done BOOLEAN DEFAULT FALSE
               )
               """)
conn.commit()
cursor.execute("SELECT count(*) FROM tasks")
count = cursor.fetchone()[0]

# Seed data only if the table is empty
if count == 0:
    tasks = [
        ("Learn FastAPI", 0),
        ("Build CRUD API", 0),
        ("Practice SQLite", 1)
    ]

    cursor.executemany(
        "INSERT INTO tasks (title, done) VALUES (?, ?)",
        tasks
    )

# Save changes
conn.commit()

# Close the connection
conn.close()

app = FastAPI(
    title="Task API",
    description="A simple CRUD API for managing tasks",
    version="1.0",
)

class Task(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = False

@app.get("/",summary="Root Endpoint", description="Returns the API name, version, and available endpoints")
def root():
    return {
        "name": "Task API", 
        "version": "1.0",
        "endpoint":["/tasks"]
    }
@app.get("/health",summary="Health Check Endpoint", description="Returns the health status of the API")
def health():
    return {
        "status": "ok"
    }
@app.get("/tasks",summary="Get All Tasks", description="Returns a list of all tasks")
def get_task():
    
    conn = sqlite3.connect('tasks.db', check_same_thread=False)
    conn.row_factory = sqlite3.Row  # This allows us to access columns by name
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    task=[dict(row) for row in cursor.fetchall()]  # Convert rows to dictionaries
    conn.close()
    return task

@app.get("/tasks/{task_id}",summary="Get Task by ID", description="Returns a task by its ID")
def get_task(task_id: int):
    conn = sqlite3.connect('tasks.db', check_same_thread=False)
    conn.row_factory = sqlite3.Row  # This allows us to access columns by name
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()
    conn.close()
    if task is None:
        raise HTTPException(
            status_code=404, 
            detail={"error": f"Task {task_id} not found"}
        )
    return dict(task)  # Convert row to dictionary
@app.post("/tasks",status_code=status.HTTP_201_CREATED,summary="Create a New Task", description="Creates a new task with the given title and done status")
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
   #connect to the database
    conn=sqlite3.connect('tasks.db')
    conn.row_factory = sqlite3.Row  # This allows us to access columns by name
    cursor=conn.cursor()
    cursor.execute("INSERT INTO tasks (title, done) VALUES (?, ?)", (task.title,0))
    conn.commit()
    task_id = cursor.lastrowid
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    new_task = dict(cursor.fetchone())
    conn.close()
    return new_task
@app.put("/tasks/{task_id}",summary="Update Task by ID", description="Updates a task's title and done status by its ID")
def update_task(task_id: int, task: Task):
    #connect to the database
    conn=sqlite3.connect('tasks.db')
    conn.row_factory = sqlite3.Row  # This allows us to access columns by name
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    existing_task = cursor.fetchone()
    if existing_task is None:
        conn.close()
        raise HTTPException(
            status_code=404, 
            detail={"error": "Task not found"}
        )
    if task.title is not None and not task.title.strip():
        conn.close()
        raise HTTPException(
            status_code=400,
            detail={"error": "Task title cannot be empty"}
        )
        title = task.title if task.title is not None else existing_task["title"]
        done = task.done if task.done is not None else existing_task["done"]
        cursor.execute("UPDATE tasks SET title = ?, done = ? WHERE id = ?", (title, done, task_id))
        conn.commit()
        cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        updated_task = dict(cursor.fetchone())
        conn.close()
        return updated_task
    
@app.delete("/tasks/{task_id}",status_code=status.HTTP_204_NO_CONTENT,summary="Delete Task by ID", description="Deletes a task by its ID")
def delete_task(task_id: int):
    conn=sqlite3.connect('tasks.db')
    cursor=conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    # if no rows were affected, the task was not found
    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(
            status_code=404, 
            detail={"error": "Task not found"}
        )
    conn.close()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
