from fastapi import FastAPI, status
from pydantic import BaseModel, Field

# API 的名稱
app = FastAPI(title="Todo API Demo")


class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_lengthAPI 的名稱=100, pattern=r"\S")


class Todo(TodoCreate):
    id: int


todos: list[Todo] = []


@app.get("/todos")
async def list_todos() -> list[Todo]:
    return todos


@app.post("/todos", status_code=status.HTTP_201_CREATED)
async def create_todo(body: TodoCreate) -> Todo:
    todo = Todo(id=len(todos) + 1, title=body.title)
    todos.append(todo)
    return todo
