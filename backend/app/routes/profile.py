from fastapi import APIRouter, Depends
from app.schemas.profile import ProfileResponse, ProfileUpdate, DashboardSummaryResponse
from app.services.profile_service import get_user_profile, update_user_profile, get_dashboard_summary
from app.core.deps import get_current_user

router = APIRouter(tags=["User Profile & Dashboard"])

@router.get("/profile/me", response_model=ProfileResponse)
async def get_my_profile(current_user: dict = Depends(get_current_user)):
    return await get_user_profile(current_user)

@router.put("/profile/me", response_model=ProfileResponse)
async def update_my_profile(payload: ProfileUpdate, current_user: dict = Depends(get_current_user)):
    return await update_user_profile(current_user, payload.model_dump())

@router.get("/dashboard/summary", response_model=DashboardSummaryResponse)
async def get_my_dashboard(current_user: dict = Depends(get_current_user)):
    return await get_dashboard_summary(current_user)
