import os
import logging
from datetime import datetime, timezone
from bson import ObjectId
from fastapi import HTTPException, status, UploadFile
from app.database.mongodb import db_instance
from app.core.config import settings
from app.utils.document_processor import validate_file, sanitize_filename, process_document
from app.services.resume_parser import extract_resume_info
from app.services.auth_service import log_activity

logger = logging.getLogger("skillgraph.resume_service")

def format_resume_doc(doc: dict) -> dict:
    return {
        "id": str(doc.get("_id")),
        "user_id": doc.get("user_id"),
        "original_filename": doc.get("original_filename", ""),
        "stored_filename": doc.get("stored_filename", ""),
        "file_type": doc.get("file_type", ""),
        "file_size": doc.get("file_size", 0),
        "upload_date": doc.get("upload_date", ""),
        "processing_status": doc.get("processing_status", "processed"),
        "ocr_used": doc.get("ocr_used", False),
        "parsed_info": doc.get("parsed_info", {}),
        "extracted_text_preview": (doc.get("extracted_text", "")[:300] + "...") if len(doc.get("extracted_text", "")) > 300 else doc.get("extracted_text", "")
    }

async def save_and_process_resume(user: dict, file: UploadFile) -> dict:
    if db_instance.db is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection is not available"
        )
    
    # Read file content to get size
    contents = await file.read()
    file_size = len(contents)
    
    # 1. Validate file format and size
    is_valid, err_msg = validate_file(file.filename, file_size)
    if not is_valid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=err_msg
        )
    
    # Ensure upload directory exists
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    
    # 2. Sanitize filename and save locally
    stored_filename = sanitize_filename(file.filename)
    file_path = os.path.join(settings.UPLOAD_DIR, stored_filename)
    
    try:
        with open(file_path, "wb") as f:
            f.write(contents)
    except Exception as e:
        logger.error(f"Failed to save file to disk: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save uploaded file on server."
        )
        
    # 3. Extract text (PDF/DOCX/OCR)
    doc_result = process_document(file_path, file.filename)
    if not doc_result["success"]:
        # Remove bad file
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=doc_result["error"]
        )
        
    extracted_text = doc_result["text"]
    ocr_used = doc_result["ocr_used"]
    
    # 4. Parse resume information (Name, Email, Phone, Links, Education)
    parsed_info = extract_resume_info(extracted_text)
    
    user_id = user["id"]
    resumes_col = db_instance.db["resumes"]
    
    # Check if user already has a resume, delete old record and file if replacing
    existing = await resumes_col.find_one({"user_id": user_id})
    if existing:
        old_path = os.path.join(settings.UPLOAD_DIR, existing.get("stored_filename", ""))
        if os.path.exists(old_path):
            try:
                os.remove(old_path)
            except Exception:
                pass
        await resumes_col.delete_one({"_id": existing["_id"]})
        
    # 5. Insert new resume record in MongoDB
    resume_doc = {
        "user_id": user_id,
        "original_filename": file.filename,
        "stored_filename": stored_filename,
        "file_type": os.path.splitext(file.filename)[1].lower(),
        "file_size": file_size,
        "upload_date": datetime.now(timezone.utc).isoformat(),
        "processing_status": "processed",
        "ocr_used": ocr_used,
        "extracted_text": extracted_text,
        "parsed_info": parsed_info
    }
    
    res = await resumes_col.insert_one(resume_doc)
    resume_doc["_id"] = res.inserted_id
    
    # Update profile in MongoDB
    await db_instance.db["profiles"].update_one(
        {"user_id": user_id},
        {"$set": {
            "resume_id": str(res.inserted_id),
            "resume_uploaded": True,
            "parsed_info": parsed_info,
            "updated_at": datetime.now(timezone.utc).isoformat()
        }},
        upsert=True
    )
    
    # Automatically extract skills and generate recommendations immediately upon resume upload
    try:
        from app.services.skill_service import extract_and_save_user_skills
        from app.services.recommendation_service import generate_user_recommendations
        await extract_and_save_user_skills(user)
        await generate_user_recommendations(user)
    except Exception as e:
        logger.warning(f"Auto extraction during resume upload warning: {e}")
        
    await log_activity(user_id, user["email"], "RESUME_UPLOAD", f"Uploaded {file.filename} (OCR used: {ocr_used})")
    
    return format_resume_doc(resume_doc)

async def get_user_resume(user_id: str) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
    
    doc = await db_instance.db["resumes"].find_one({"user_id": user_id})
    if not doc:
        return None
    return format_resume_doc(doc)

async def delete_user_resume(user: dict) -> bool:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
    
    user_id = user["id"]
    doc = await db_instance.db["resumes"].find_one({"user_id": user_id})
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No resume found to delete")
        
    old_path = os.path.join(settings.UPLOAD_DIR, doc.get("stored_filename", ""))
    if os.path.exists(old_path):
        try:
            os.remove(old_path)
        except Exception:
            pass
            
    await db_instance.db["resumes"].delete_one({"_id": doc["_id"]})
    await db_instance.db["profiles"].update_one(
        {"user_id": user_id},
        {"$set": {"resume_uploaded": False, "resume_id": None}}
    )
    
    await log_activity(user_id, user["email"], "RESUME_DELETE", f"Deleted resume {doc.get('original_filename')}")
    return True
