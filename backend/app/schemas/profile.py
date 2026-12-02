from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any

class ProfileUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    degree: Optional[str] = None
    college: Optional[str] = None
    graduation_year: Optional[str] = None
    cgpa: Optional[str] = None
    experience_years: Optional[str] = None
    linkedin: Optional[str] = None
    github: Optional[str] = None
    portfolio: Optional[str] = None

class ProfileResponse(BaseModel):
    user_id: str
    name: str
    email: EmailStr
    phone: Optional[str] = ""
    location: Optional[str] = ""
    degree: Optional[str] = ""
    college: Optional[str] = ""
    graduation_year: Optional[str] = ""
    cgpa: Optional[str] = ""
    experience_years: Optional[str] = ""
    linkedin: Optional[str] = ""
    github: Optional[str] = ""
    portfolio: Optional[str] = ""
    resume_uploaded: bool = False
    skills_count: int = 0
    updated_at: Optional[str] = None

class DashboardSummaryResponse(BaseModel):
    profile: ProfileResponse
    resume_status: Optional[Dict[str, Any]] = None
    skills_summary: List[Dict[str, Any]] = []
    top_recommendations: List[Dict[str, Any]] = []
    active_roadmap: Optional[Dict[str, Any]] = None
