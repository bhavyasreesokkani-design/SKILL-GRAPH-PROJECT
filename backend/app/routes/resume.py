from fastapi import APIRouter, Depends, UploadFile, File, status, HTTPException
from app.schemas.resume import ResumeResponse, ResumeDeleteResponse
from app.services.resume_service import save_and_process_resume, get_user_resume, delete_user_resume
from app.core.deps import get_current_user

router = APIRouter(prefix="/resume", tags=["Resume"])

@router.post("/upload", response_model=ResumeResponse, status_code=status.HTTP_201_CREATED)
async def upload_resume(file: UploadFile = File(...), current_user: dict = Depends(get_current_user)):
    result = await save_and_process_resume(current_user, file)
    return result

@router.get("/my-resume", response_model=ResumeResponse)
async def get_my_resume(current_user: dict = Depends(get_current_user)):
    resume = await get_user_resume(current_user["id"])
    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No resume uploaded yet"
        )
    return resume

@router.delete("/my-resume", response_model=ResumeDeleteResponse)
async def delete_my_resume(current_user: dict = Depends(get_current_user)):
    await delete_user_resume(current_user)
    return {"message": "Resume deleted successfully"}
