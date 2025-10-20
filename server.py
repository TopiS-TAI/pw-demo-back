from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import sqlite3

db = sqlite3.connect('todos.db')
cur = db.cursor()

class Todo(BaseModel):
    title: str
    description: str
    due: str

class ResponseMessage(BaseModel):
    message: str

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/todos/", response_model=list[Todo], operation_id="getTodos")
async def get_users():
    res = cur.execute('SELECT * FROM todos;')
    data = res.fetchall()
    cols = [c[0] for c in cur.description]
    todos = [dict(zip(cols, t)) for t in data]
    return todos

@app.post("/todo/", response_model=ResponseMessage, operation_id="createTodo")
async def create_todo(todo: Todo):
    cur.execute('INSERT INTO todos (title, description, due) VALUES (?, ?, ?);', (todo.title, todo.description, todo.due))
    db.commit()
    id = cur.lastrowid
    return {"message": f"inserted id {id}"}

@app.delete("/todo/", response_model=ResponseMessage, operation_id='deleteTodo')
async def delete_todo(id: int):
    try:
        cur.execute('DELETE FROM todos WHERE id = ?', [id])
        db.commit()
        rows = cur.rowcount
        if rows == 1:
            return {"message": f"deleted id {id}"}
        else:
            raise HTTPException(status_code=404, detail=f"deletion of id {id} failed")
    except:
        raise HTTPException(status_code=404, detail=f"deletion of id {id} failed")
