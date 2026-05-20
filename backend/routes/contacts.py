from fastapi import APIRouter, Request
from pydantic import BaseModel
from typing import Optional
from datetime import date

router = APIRouter()

class Contact(BaseModel):
    name: str
    company: Optional[str] = None
    role: Optional[str] = None
    how_met: Optional[str] = None
    date_met: Optional[date] = None
    linkedin_url: Optional[str] = None
    notes: Optional[str] = None
    follow_up_date: Optional[date] = None
    follow_up_done: Optional[bool] = False
    contacted: Optional[bool] = False
    is_starred: Optional[bool] = False

@router.get("/")
def get_contacts(request: Request):
    return request.app.state.supabase.table("contacts").select("*").execute().data

@router.post("/")
def create_contact(request: Request, contact: Contact):
    return request.app.state.supabase.table("contacts").insert(contact.dict()).execute().data

@router.patch("/{id}")
def update_contact(request: Request, id: str, updates: dict):
    return request.app.state.supabase.table("contacts").update(updates).eq("id", id).execute().data

@router.delete("/{id}")
def delete_contact(request: Request, id: str):
    request.app.state.supabase.table("contacts").delete().eq("id", id).execute()
    return {"deleted": id}