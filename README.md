# CRUD API with FastAPI

A simple Task Management REST API built using **FastAPI**. This project demonstrates the basic CRUD (Create, Read, Update, Delete) operations on an in-memory list of tasks.

## Features

- Create a task
- View all tasks
- View a task by ID
- Update a task
- Delete a task
- Input validation
- Interactive Swagger documentation

---

## Tech Stack

- Python 3
- FastAPI
- Uvicorn

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Jeevithaelumalai/crudapi.git
cd crudapi
```

### 2. Create a virtual environment (Optional)

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn
```

---

# Run the API

Run the following command:

```bash
uvicorn main:app --reload
```

The API will start at

```
http://127.0.0.1:8000
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get task by ID |
| POST | `/tasks` | Create a new task |
| PUT | `/tasks/{task_id}` | Update an existing task |
| DELETE | `/tasks/{task_id}` | Delete a task |

---

# Example Request

### Create Task

```http
POST /tasks
```

Body

```json
{
  "title": "Buy milk"
}
```

---

# curl Output

```bash
curl.exe --% -i -X POST http://127.0.0.1:8000/tasks
-H "Content-Type: application/json"
-d "{\"title\":\"Buy milk\"}"
```

Output

```http
HTTP/1.1 201 Created
date: Sun, 26 Jul 2026 14:35:15 GMT
server: uvicorn
content-length: 40
content-type: application/json

{"id":1,"title":"Buy milk","done":false}
```

---
## Swagger UI

![Swagger UI](![alt text](image.png))
![Swagger UI](![alt text](image-1.png))

![Swagger UI]![alt text](image-2.png)
![Swagger UI]![alt text](image-3.png)

# Project Structure

```
crudapi/
│
├── main.py
├── README.md
├── docs-screenshot.png
└── .gitignore
```

---

# Status Codes

| Status Code | Meaning |
|-------------|---------|
| 200 |              OK |
| 201 |         Created |
| 400 |     Bad Request |
| 404 | Not Found |

---

# Author

**Jeevitha Elumalai**

GitHub:
https://github.com/Jeevithaelumalai