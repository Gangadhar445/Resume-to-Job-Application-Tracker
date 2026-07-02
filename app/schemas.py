from pydantic import BaseModel
from datetime import date


# -------------------------
# USER SCHEMAS
# -------------------------

class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str


# -------------------------
# JOB SCHEMAS
# -------------------------

class JobCreate(BaseModel):
    company_name: str
    role: str
    location: str | None = None
    job_url: str | None = None
    applied_date: date | None = None
    status: str = "Saved"
    notes: str | None = None


class JobUpdate(BaseModel):
    company_name: str
    role: str
    location: str | None = None
    job_url: str | None = None
    applied_date: date | None = None
    status: str
    notes: str | None = None


class JobResponse(BaseModel):
    id: int
    company_name: str
    role: str
    location: str | None
    job_url: str | None
    status: str

    class Config:
        from_attributes = True