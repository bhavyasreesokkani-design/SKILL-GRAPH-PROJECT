from pydantic import BaseModel
from typing import List, Optional

class CareerRecommendationItem(BaseModel):
    career_title: str
    domain: str
    description: str
    match_percentage: float
    required_match_count: int
    total_required_count: int
    matching_skills: List[str]
    missing_skills: List[str]
    optional_matching_skills: List[str]
    explanation: str

class UserRecommendationsResponse(BaseModel):
    user_id: str
    generated_at: Optional[str] = None
    total_user_skills: int
    total_recommendations: int
    recommendations: List[CareerRecommendationItem]
