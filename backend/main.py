from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client, Client
from dotenv import load_dotenv
import os

from routes import applications, contacts, meetings, todos, projects, goals, jobs

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

supabase: Client = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_SERVICE_KEY")
)

# make supabase client available to all routes
app.state.supabase = supabase

app.include_router(applications.router, prefix="/applications", tags=["applications"])
app.include_router(contacts.router, prefix="/contacts", tags=["contacts"])
app.include_router(meetings.router, prefix="/meetings", tags=["meetings"])
app.include_router(todos.router, prefix="/todos", tags=["todos"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(goals.router, prefix="/goals", tags=["goals"])
app.include_router(jobs.router, prefix="/jobs", tags=["jobs"])

@app.get("/")
def root():
    return {"status": "ok"}