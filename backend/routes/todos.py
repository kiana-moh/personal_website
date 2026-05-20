from fastapi import APIRouter, Request
from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

router = APIRouter()

class Todo(BaseModel):
    text: str
    done: Optional[bool] = False
    due_date: Optional[date] = None
    category_id: Optional[str] = None
    application_id: Optional[str] = None
    project_id: Optional[str] = None

@router.get("/")
def get_todos(request: Request):
    return request.app.state.supabase.table("todos").select("*").execute().data

@router.post("/")
def create_todo(request: Request, todo: Todo):
    return request.app.state.supabase.table("todos").insert(todo.dict()).execute().data

@router.patch("/{id}")
def update_todo(request: Request, id: str, updates: dict):
    supabase = request.app.state.supabase
    if updates.get("done") == True:
        updates["done_at"] = datetime.utcnow().isoformat()
    return supabase.table("todos").update(updates).eq("id", id).execute().data

@router.delete("/{id}")
def delete_todo(request: Request, id: str):
    request.app.state.supabase.table("todos").delete().eq("id", id).execute()
    return {"deleted": id}