from fastapi import APIRouter, Request
from pydantic import BaseModel
from typing import Optional
from datetime import date

router = APIRouter()

class Job(BaseModel):
    company: str
    role: str
    url: Optional[str] = None
    description: Optional[str] = None
    posted_date: Optional[date] = None
    deadline: Optional[date] = None
    source: Optional[str] = None
    is_new: Optional[bool] = True

@router.get("/")
def get_jobs(request: Request):
    return request.app.state.supabase.table("jobs").select("*").execute().data

@router.post("/")
def create_job(request: Request, job: Job):
    return request.app.state.supabase.table("jobs").insert(job.dict()).execute().data

@router.patch("/{id}")
def update_job(request: Request, id: str, updates: dict):
    return request.app.state.supabase.table("jobs").update(updates).eq("id", id).execute().data

@router.delete("/{id}")
def delete_job(request: Request, id: str):
    request.app.state.supabase.table("jobs").delete().eq("id", id).execute()
    return {"deleted": id}