from fastapi import APIRouter, Request
from pydantic import BaseModel
from typing import Optional
from datetime import date

router = APIRouter()

class Project(BaseModel):
    name: str
    description: Optional[str] = None
    tech_stack: Optional[str] = None
    status: Optional[str] = "in_progress"
    notion_url: Optional[str] = None
    is_public: Optional[bool] = False
    started_at: Optional[date] = None
    ended_at: Optional[date] = None

@router.get("/")
def get_projects(request: Request):
    return request.app.state.supabase.table("projects").select("*").execute().data

@router.post("/")
def create_project(request: Request, project: Project):
    return request.app.state.supabase.table("projects").insert(project.dict()).execute().data

@router.patch("/{id}")
def update_project(request: Request, id: str, updates: dict):
    return request.app.state.supabase.table("projects").update(updates).eq("id", id).execute().data

@router.delete("/{id}")
def delete_project(request: Request, id: str):
    request.app.state.supabase.table("projects").delete().eq("id", id).execute()
    return {"deleted": id}