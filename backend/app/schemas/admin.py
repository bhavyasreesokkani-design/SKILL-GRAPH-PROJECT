from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any

class AdminStatsResponse(BaseModel):
    total_users: int
    total_resumes: int
    total_skills: int
    total_careers: int
    total_recommendations: int
    system_health: str = "Healthy"

class UserAdminListItem(BaseModel):
    id: str
    name: str
    email: EmailStr
    role: str
    created_at: Optional[str] = None
    resume_uploaded: bool = False

class ActivityLogItem(BaseModel):
    id: str
    user_id: str
    email: str
    action: str
    details: str
    timestamp: str

class AdminSkillCreate(BaseModel):
    canonical_name: str = Field(..., min_length=1, max_length=50)
    category: str = "Technical"
    aliases: List[str] = []

class AdminCareerCreate(BaseModel):
    title: str = Field(..., min_length=2, max_length=100)
    domain: str = "Technology"
    description: str
    required_skills: List[str]
    optional_skills: List[str] = []
