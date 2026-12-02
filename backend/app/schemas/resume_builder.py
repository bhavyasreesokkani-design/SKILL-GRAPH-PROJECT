from pydantic import BaseModel, EmailStr
from typing import Optional, List

class EducationEntry(BaseModel):
    degree: str = ""
    college: str = ""
    year: str = ""
    cgpa: str = ""

class ExperienceEntry(BaseModel):
    company: str = ""
    role: str = ""
    duration: str = ""
    description: str = ""

class ProjectEntry(BaseModel):
    name: str = ""
    technologies: str = ""
    link: str = ""
    description: str = ""

class CertificationEntry(BaseModel):
    name: str = ""
    issuer: str = ""
    year: str = ""

class ResumeBuilderData(BaseModel):
    name: str = ""
    email: str = ""
    phone: str = ""
    location: str = ""
    linkedin: str = ""
    github: str = ""
    portfolio: str = ""
    summary: str = ""
    education: List[EducationEntry] = []
    experience: List[ExperienceEntry] = []
    projects: List[ProjectEntry] = []
    technical_skills: List[str] = []
    soft_skills: List[str] = []
    certifications: List[CertificationEntry] = []
    achievements: List[str] = []
