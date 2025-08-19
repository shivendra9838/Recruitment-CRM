from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional, Literal
import uuid
from datetime import datetime


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI(title="Recruitment CRM API")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Data Models
class Company(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    industry: Optional[str] = None
    size: Optional[str] = None
    location: Optional[str] = None
    website: Optional[str] = None
    description: Optional[str] = None
    status: Literal["active", "inactive", "prospect"] = "active"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class CompanyCreate(BaseModel):
    name: str
    industry: Optional[str] = None
    size: Optional[str] = None
    location: Optional[str] = None
    website: Optional[str] = None
    description: Optional[str] = None
    status: Literal["active", "inactive", "prospect"] = "active"

class Contact(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    company_id: str
    name: str
    role: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    linkedin: Optional[str] = None
    is_primary: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ContactCreate(BaseModel):
    company_id: str
    name: str
    role: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    linkedin: Optional[str] = None
    is_primary: bool = False

class Job(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    company_id: str
    title: str
    department: Optional[str] = None
    location: Optional[str] = None
    job_type: Literal["full-time", "part-time", "contract", "internship"] = "full-time"
    experience_level: Literal["entry", "mid", "senior", "executive"] = "mid"
    salary_range: Optional[str] = None
    description: Optional[str] = None
    requirements: Optional[str] = None
    status: Literal["open", "closed", "on-hold", "filled"] = "open"
    posted_date: datetime = Field(default_factory=datetime.utcnow)
    created_at: datetime = Field(default_factory=datetime.utcnow)

class JobCreate(BaseModel):
    company_id: str
    title: str
    department: Optional[str] = None
    location: Optional[str] = None
    job_type: Literal["full-time", "part-time", "contract", "internship"] = "full-time"
    experience_level: Literal["entry", "mid", "senior", "executive"] = "mid"
    salary_range: Optional[str] = None
    description: Optional[str] = None
    requirements: Optional[str] = None
    status: Literal["open", "closed", "on-hold", "filled"] = "open"

class Candidate(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    job_id: str
    company_id: str
    name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    resume_url: Optional[str] = None
    linkedin: Optional[str] = None
    skills: List[str] = []
    experience_years: Optional[int] = None
    status: Literal["applied", "screening", "interview", "offer", "hired", "rejected"] = "applied"
    notes: Optional[str] = None
    submitted_date: datetime = Field(default_factory=datetime.utcnow)

class CandidateCreate(BaseModel):
    job_id: str
    company_id: str
    name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    resume_url: Optional[str] = None
    linkedin: Optional[str] = None
    skills: List[str] = []
    experience_years: Optional[int] = None
    status: Literal["applied", "screening", "interview", "offer", "hired", "rejected"] = "applied"
    notes: Optional[str] = None

class Activity(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    company_id: str
    contact_id: Optional[str] = None
    job_id: Optional[str] = None
    type: Literal["call", "email", "meeting", "note", "follow-up"] = "note"
    subject: str
    description: Optional[str] = None
    created_by: str = "recruiter"
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ActivityCreate(BaseModel):
    company_id: str
    contact_id: Optional[str] = None
    job_id: Optional[str] = None
    type: Literal["call", "email", "meeting", "note", "follow-up"] = "note"
    subject: str
    description: Optional[str] = None
    created_by: str = "recruiter"

# Company endpoints
@api_router.post("/companies", response_model=Company)
async def create_company(company_data: CompanyCreate):
    company = Company(**company_data.dict())
    await db.companies.insert_one(company.dict())
    return company

@api_router.get("/companies", response_model=List[Company])
async def get_companies():
    companies = await db.companies.find().to_list(1000)
    return [Company(**company) for company in companies]

@api_router.get("/companies/{company_id}", response_model=Company)
async def get_company(company_id: str):
    company = await db.companies.find_one({"id": company_id})
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return Company(**company)

@api_router.put("/companies/{company_id}", response_model=Company)
async def update_company(company_id: str, company_data: CompanyCreate):
    update_data = company_data.dict()
    update_data["updated_at"] = datetime.utcnow()
    
    result = await db.companies.update_one(
        {"id": company_id}, 
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Company not found")
    
    updated_company = await db.companies.find_one({"id": company_id})
    return Company(**updated_company)

@api_router.delete("/companies/{company_id}")
async def delete_company(company_id: str):
    result = await db.companies.delete_one({"id": company_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Company not found")
    return {"message": "Company deleted successfully"}

# Contact endpoints
@api_router.post("/contacts", response_model=Contact)
async def create_contact(contact_data: ContactCreate):
    contact = Contact(**contact_data.dict())
    await db.contacts.insert_one(contact.dict())
    return contact

@api_router.get("/contacts", response_model=List[Contact])
async def get_contacts(company_id: Optional[str] = None):
    filter_query = {"company_id": company_id} if company_id else {}
    contacts = await db.contacts.find(filter_query).to_list(1000)
    return [Contact(**contact) for contact in contacts]

@api_router.get("/contacts/{contact_id}", response_model=Contact)
async def get_contact(contact_id: str):
    contact = await db.contacts.find_one({"id": contact_id})
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    return Contact(**contact)

@api_router.put("/contacts/{contact_id}", response_model=Contact)
async def update_contact(contact_id: str, contact_data: ContactCreate):
    result = await db.contacts.update_one(
        {"id": contact_id}, 
        {"$set": contact_data.dict()}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Contact not found")
    
    updated_contact = await db.contacts.find_one({"id": contact_id})
    return Contact(**updated_contact)

@api_router.delete("/contacts/{contact_id}")
async def delete_contact(contact_id: str):
    result = await db.contacts.delete_one({"id": contact_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Contact not found")
    return {"message": "Contact deleted successfully"}

# Job endpoints
@api_router.post("/jobs", response_model=Job)
async def create_job(job_data: JobCreate):
    job = Job(**job_data.dict())
    await db.jobs.insert_one(job.dict())
    return job

@api_router.get("/jobs", response_model=List[Job])
async def get_jobs(company_id: Optional[str] = None):
    filter_query = {"company_id": company_id} if company_id else {}
    jobs = await db.jobs.find(filter_query).to_list(1000)
    return [Job(**job) for job in jobs]

@api_router.get("/jobs/{job_id}", response_model=Job)
async def get_job(job_id: str):
    job = await db.jobs.find_one({"id": job_id})
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return Job(**job)

@api_router.put("/jobs/{job_id}", response_model=Job)
async def update_job(job_id: str, job_data: JobCreate):
    result = await db.jobs.update_one(
        {"id": job_id}, 
        {"$set": job_data.dict()}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Job not found")
    
    updated_job = await db.jobs.find_one({"id": job_id})
    return Job(**updated_job)

@api_router.delete("/jobs/{job_id}")
async def delete_job(job_id: str):
    result = await db.jobs.delete_one({"id": job_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Job not found")
    return {"message": "Job deleted successfully"}

# Candidate endpoints
@api_router.post("/candidates", response_model=Candidate)
async def create_candidate(candidate_data: CandidateCreate):
    candidate = Candidate(**candidate_data.dict())
    await db.candidates.insert_one(candidate.dict())
    return candidate

@api_router.get("/candidates", response_model=List[Candidate])
async def get_candidates(company_id: Optional[str] = None, job_id: Optional[str] = None):
    filter_query = {}
    if company_id:
        filter_query["company_id"] = company_id
    if job_id:
        filter_query["job_id"] = job_id
    
    candidates = await db.candidates.find(filter_query).to_list(1000)
    return [Candidate(**candidate) for candidate in candidates]

@api_router.get("/candidates/{candidate_id}", response_model=Candidate)
async def get_candidate(candidate_id: str):
    candidate = await db.candidates.find_one({"id": candidate_id})
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return Candidate(**candidate)

@api_router.put("/candidates/{candidate_id}", response_model=Candidate)
async def update_candidate(candidate_id: str, candidate_data: CandidateCreate):
    result = await db.candidates.update_one(
        {"id": candidate_id}, 
        {"$set": candidate_data.dict()}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Candidate not found")
    
    updated_candidate = await db.candidates.find_one({"id": candidate_id})
    return Candidate(**updated_candidate)

@api_router.delete("/candidates/{candidate_id}")
async def delete_candidate(candidate_id: str):
    result = await db.candidates.delete_one({"id": candidate_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return {"message": "Candidate deleted successfully"}

# Activity endpoints
@api_router.post("/activities", response_model=Activity)
async def create_activity(activity_data: ActivityCreate):
    activity = Activity(**activity_data.dict())
    await db.activities.insert_one(activity.dict())
    return activity

@api_router.get("/activities", response_model=List[Activity])
async def get_activities(company_id: Optional[str] = None, contact_id: Optional[str] = None):
    filter_query = {}
    if company_id:
        filter_query["company_id"] = company_id
    if contact_id:
        filter_query["contact_id"] = contact_id
    
    activities = await db.activities.find(filter_query).sort("created_at", -1).to_list(1000)
    return [Activity(**activity) for activity in activities]

@api_router.get("/activities/{activity_id}", response_model=Activity)
async def get_activity(activity_id: str):
    activity = await db.activities.find_one({"id": activity_id})
    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")
    return Activity(**activity)

@api_router.delete("/activities/{activity_id}")
async def delete_activity(activity_id: str):
    result = await db.activities.delete_one({"id": activity_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Activity not found")
    return {"message": "Activity deleted successfully"}

# Quick action endpoints for common recruiter tasks
@api_router.post("/quick-actions/log-call")
async def log_call(activity_data: ActivityCreate):
    activity_data.type = "call"
    activity = Activity(**activity_data.dict())
    await db.activities.insert_one(activity.dict())
    return {"message": "Call logged successfully", "activity": activity}

@api_router.post("/quick-actions/send-email")
async def send_email(activity_data: ActivityCreate):
    activity_data.type = "email"
    activity = Activity(**activity_data.dict())
    await db.activities.insert_one(activity.dict())
    return {"message": "Email logged successfully", "activity": activity}

@api_router.post("/quick-actions/add-note")
async def add_note(activity_data: ActivityCreate):
    activity_data.type = "note"
    activity = Activity(**activity_data.dict())
    await db.activities.insert_one(activity.dict())
    return {"message": "Note added successfully", "activity": activity}

# Dashboard summary endpoint
@api_router.get("/companies/{company_id}/summary")
async def get_company_summary(company_id: str):
    # Get company details
    company = await db.companies.find_one({"id": company_id})
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    # Get counts
    contacts_count = await db.contacts.count_documents({"company_id": company_id})
    jobs_count = await db.jobs.count_documents({"company_id": company_id})
    candidates_count = await db.candidates.count_documents({"company_id": company_id})
    activities_count = await db.activities.count_documents({"company_id": company_id})
    
    # Get recent activities
    recent_activities = await db.activities.find({"company_id": company_id}).sort("created_at", -1).limit(5).to_list(5)
    
    return {
        "company": Company(**company),
        "stats": {
            "contacts": contacts_count,
            "jobs": jobs_count,
            "candidates": candidates_count,
            "activities": activities_count
        },
        "recent_activities": [Activity(**activity) for activity in recent_activities]
    }

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
