from fastapi import APIRouter, Depends, Response
from app.schemas.resume_builder import ResumeBuilderData
from app.services.resume_builder_service import get_user_resume_builder_data, save_user_resume_builder_data
from app.services.pdf_service import generate_one_page_pdf
from app.core.deps import get_current_user

router = APIRouter(prefix="/resume-builder", tags=["Resume Builder & One-Page PDF"])

@router.get("/data", response_model=ResumeBuilderData)
async def get_builder_data(current_user: dict = Depends(get_current_user)):
    return await get_user_resume_builder_data(current_user)

@router.post("/data", response_model=ResumeBuilderData)
async def save_builder_data(payload: ResumeBuilderData, current_user: dict = Depends(get_current_user)):
    return await save_user_resume_builder_data(current_user, payload.model_dump())

@router.get("/download-pdf")
async def download_one_page_pdf(current_user: dict = Depends(get_current_user)):
    data = await get_user_resume_builder_data(current_user)
    pdf_buffer = generate_one_page_pdf(data)
    
    clean_name = data.get("name", "candidate").strip().replace(" ", "_").lower()
    filename = f"{clean_name}_one_page_resume.pdf"
    
    return Response(
        content=pdf_buffer.getvalue(),
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="{filename}"'
        }
    )
