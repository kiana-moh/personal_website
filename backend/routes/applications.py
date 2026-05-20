from fastapi import APIRouter, Request
from pydantic import BaseModel
from typing import Optional
from datetime import date

router = APIRouter()

def serialize(model):
    return model.model_dump(mode='json')

class Application(BaseModel):
    company: str
    role: str
    job_url: Optional[str] = None
    job_description: Optional[str] = None
    status: Optional[str] = "wishlist"
    deadline: Optional[date] = None
    applied_date: Optional[date] = None
    salary_range: Optional[str] = None
    recruiter_name: Optional[str] = None
    interview_notes: Optional[str] = None

@router.get("/")
def get_applications(request: Request):
    supabase = request.app.state.supabase
    result = supabase.table("applications").select("*").execute()
    return result.data

@router.post("/")
def create_application(request: Request, application: Application):
    supabase = request.app.state.supabase
    result = supabase.table("applications").insert(serialize(application)).execute()
    return result.data

@router.patch("/{id}")
def update_application(request: Request, id: str, updates: dict):
    supabase = request.app.state.supabase
    result = supabase.table("applications").update(updates).eq("id", id).execute()
    return result.data

@router.delete("/{id}")
def delete_application(request: Request, id: str):
    supabase = request.app.state.supabase
    result = supabase.table("applications").delete().eq("id", id).execute()
    return {"deleted": id}