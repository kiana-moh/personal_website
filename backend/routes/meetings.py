from fastapi import APIRouter, Request
from pydantic import BaseModel
from typing import Optional
from datetime import date, time

router = APIRouter()

class Meeting(BaseModel):
    title: str
    type: Optional[str] = None
    date: date
    time: Optional[str] = None
    contact_id: Optional[str] = None
    application_id: Optional[str] = None
    notes: Optional[str] = None
    action_items: Optional[str] = None
    gcal_event_id: Optional[str] = None

@router.get("/")
def get_meetings(request: Request):
    return request.app.state.supabase.table("meetings").select("*").execute().data

@router.post("/")
def create_meeting(request: Request, meeting: Meeting):
    return request.app.state.supabase.table("meetings").insert(meeting.dict()).execute().data

@router.patch("/{id}")
def update_meeting(request: Request, id: str, updates: dict):
    return request.app.state.supabase.table("meetings").update(updates).eq("id", id).execute().data

@router.delete("/{id}")
def delete_meeting(request: Request, id: str):
    request.app.state.supabase.table("meetings").delete().eq("id", id).execute()
    return {"deleted": id}