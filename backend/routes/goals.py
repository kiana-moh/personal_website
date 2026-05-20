from fastapi import APIRouter, Request
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class Goal(BaseModel):
    emoji: Optional[str] = None
    title: str
    notes: Optional[str] = None

@router.get("/")
def get_goals(request: Request):
    return request.app.state.supabase.table("goals").select("*").execute().data

@router.post("/")
def create_goal(request: Request, goal: Goal):
    return request.app.state.supabase.table("goals").insert(goal.dict()).execute().data

@router.patch("/{id}")
def update_goal(request: Request, id: str, updates: dict):
    return request.app.state.supabase.table("goals").update(updates).eq("id", id).execute().data

@router.delete("/{id}")
def delete_goal(request: Request, id: str):
    request.app.state.supabase.table("goals").delete().eq("id", id).execute()
    return {"deleted": id}