from fastapi import APIRouter, Depends, status
from app.schemas.skill import UserSkillsResponse, SkillAddRequest
from app.services.skill_service import extract_and_save_user_skills, get_user_skills, add_manual_skill, delete_manual_skill
from app.core.deps import get_current_user

router = APIRouter(prefix="/skills", tags=["Skills"])

@router.post("/extract-my-skills", response_model=UserSkillsResponse)
async def extract_my_skills(current_user: dict = Depends(get_current_user)):
    result = await extract_and_save_user_skills(current_user)
    return result

@router.get("/my-skills", response_model=UserSkillsResponse)
async def get_my_skills(current_user: dict = Depends(get_current_user)):
    result = await get_user_skills(current_user["id"])
    return result

@router.post("/my-skills", response_model=UserSkillsResponse)
async def add_skill(payload: SkillAddRequest, current_user: dict = Depends(get_current_user)):
    result = await add_manual_skill(current_user, payload.skill_name, payload.category)
    return result

@router.delete("/my-skills/{skill_name}", response_model=UserSkillsResponse)
async def remove_skill(skill_name: str, current_user: dict = Depends(get_current_user)):
    result = await delete_manual_skill(current_user, skill_name)
    return result
