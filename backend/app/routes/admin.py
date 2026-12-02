from typing import List
from fastapi import APIRouter, Depends, status
from app.schemas.admin import AdminStatsResponse, UserAdminListItem, ActivityLogItem, AdminCareerCreate
from app.services.admin_service import get_admin_statistics, get_admin_users, delete_admin_user, get_admin_activity_logs, add_admin_career, delete_admin_career
from app.core.deps import get_current_admin

router = APIRouter(prefix="/admin", tags=["Admin Portal"])

@router.get("/statistics", response_model=AdminStatsResponse)
async def admin_statistics(admin_user: dict = Depends(get_current_admin)):
    return await get_admin_statistics()

@router.get("/users", response_model=List[UserAdminListItem])
async def admin_list_users(admin_user: dict = Depends(get_current_admin)):
    return await get_admin_users()

@router.delete("/users/{user_id}")
async def admin_delete_user(user_id: str, admin_user: dict = Depends(get_current_admin)):
    await delete_admin_user(admin_user, user_id)
    return {"message": "User account and associated data deleted successfully"}

@router.get("/activity", response_model=List[ActivityLogItem])
async def admin_activity_logs(admin_user: dict = Depends(get_current_admin)):
    return await get_admin_activity_logs()

@router.post("/careers")
async def admin_add_career(payload: AdminCareerCreate, admin_user: dict = Depends(get_current_admin)):
    return await add_admin_career(admin_user, payload.model_dump())

@router.delete("/careers/{career_title}")
async def admin_delete_career(career_title: str, admin_user: dict = Depends(get_current_admin)):
    await delete_admin_career(admin_user, career_title)
    return {"message": f"Career '{career_title}' deleted successfully"}
