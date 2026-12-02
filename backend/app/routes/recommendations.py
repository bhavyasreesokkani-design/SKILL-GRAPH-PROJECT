from fastapi import APIRouter, Depends
from app.schemas.recommendation import UserRecommendationsResponse
from app.services.recommendation_service import generate_user_recommendations, get_user_recommendations
from app.core.deps import get_current_user

router = APIRouter(prefix="/recommendations", tags=["Career Recommendations"])

@router.post("/generate", response_model=UserRecommendationsResponse)
async def generate_recommendations(current_user: dict = Depends(get_current_user)):
    result = await generate_user_recommendations(current_user)
    return result

@router.get("/my-recommendations", response_model=UserRecommendationsResponse)
async def get_my_recommendations(current_user: dict = Depends(get_current_user)):
    result = await get_user_recommendations(current_user["id"])
    return result
