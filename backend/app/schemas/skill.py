from pydantic import BaseModel, Field
from typing import Optional, List

class SkillItem(BaseModel):
    original_text: str
    normalized_skill: str
    category: str
    confidence: float

class SkillAddRequest(BaseModel):
    skill_name: str = Field(..., min_length=1, max_length=50)
    category: Optional[str] = "Technical"

class UserSkillsResponse(BaseModel):
    user_id: str
    total_skills: int
    extracted_at: Optional[str] = None
    skills: List[SkillItem]
