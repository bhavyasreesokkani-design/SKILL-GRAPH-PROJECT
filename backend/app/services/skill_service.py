import logging
from datetime import datetime, timezone
from fastapi import HTTPException, status
from app.database.mongodb import db_instance
from app.services.skill_extractor import extract_skills_from_text
from app.utils.skill_normalizer import normalize_skill
from app.services.auth_service import log_activity

logger = logging.getLogger("skillgraph.skill_service")

async def extract_and_save_user_skills(user: dict) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
    
    user_id = user["id"]
    resume_doc = await db_instance.db["resumes"].find_one({"user_id": user_id})
    
    if not resume_doc or not resume_doc.get("extracted_text"):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No uploaded resume text found. Please upload your resume first."
        )
        
    resume_text = resume_doc["extracted_text"]
    skills = extract_skills_from_text(resume_text)
    
    skills_col = db_instance.db["extracted_skills"]
    existing = await skills_col.find_one({"user_id": user_id})
    
    extracted_at = datetime.now(timezone.utc).isoformat()
    doc_payload = {
        "user_id": user_id,
        "total_skills": len(skills),
        "extracted_at": extracted_at,
        "skills": skills
    }
    
    if existing:
        await skills_col.update_one({"user_id": user_id}, {"$set": doc_payload})
    else:
        await skills_col.insert_one(doc_payload)
        
    # Update profile extracted_skills list
    skill_names = [s["normalized_skill"] for s in skills]
    await db_instance.db["profiles"].update_one(
        {"user_id": user_id},
        {"$set": {
            "skills": skill_names,
            "skills_updated_at": extracted_at
        }}
    )
    
    await log_activity(user_id, user["email"], "SKILLS_EXTRACTED", f"Extracted {len(skills)} skills dynamically")
    return doc_payload

async def get_user_skills(user_id: str) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    doc = await db_instance.db["extracted_skills"].find_one({"user_id": user_id})
    if not doc:
        return {
            "user_id": user_id,
            "total_skills": 0,
            "extracted_at": None,
            "skills": []
        }
    return {
        "user_id": user_id,
        "total_skills": doc.get("total_skills", 0),
        "extracted_at": doc.get("extracted_at"),
        "skills": doc.get("skills", [])
    }

async def add_manual_skill(user: dict, skill_name: str, category: str = "Technical") -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    user_id = user["id"]
    canonical, norm_cat, _ = normalize_skill(skill_name)
    final_cat = category if category != "Technical" else norm_cat
    
    skills_data = await get_user_skills(user_id)
    skills = skills_data.get("skills", [])
    
    # Check if already present
    if any(s["normalized_skill"].lower() == canonical.lower() for s in skills):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Skill '{canonical}' is already in your skills profile")
        
    new_item = {
        "original_text": skill_name.strip(),
        "normalized_skill": canonical,
        "category": final_cat,
        "confidence": 1.0
    }
    skills.append(new_item)
    
    extracted_at = datetime.now(timezone.utc).isoformat()
    doc_payload = {
        "user_id": user_id,
        "total_skills": len(skills),
        "extracted_at": extracted_at,
        "skills": skills
    }
    
    await db_instance.db["extracted_skills"].update_one(
        {"user_id": user_id},
        {"$set": doc_payload},
        upsert=True
    )
    
    skill_names = [s["normalized_skill"] for s in skills]
    await db_instance.db["profiles"].update_one(
        {"user_id": user_id},
        {"$set": {"skills": skill_names, "skills_updated_at": extracted_at}}
    )
    
    await log_activity(user_id, user["email"], "SKILL_ADDED", f"Manually added skill: {canonical}")
    return doc_payload

async def delete_manual_skill(user: dict, skill_name: str) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    user_id = user["id"]
    skills_data = await get_user_skills(user_id)
    skills = skills_data.get("skills", [])
    
    filtered_skills = [s for s in skills if s["normalized_skill"].lower() != skill_name.lower()]
    
    if len(filtered_skills) == len(skills):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Skill '{skill_name}' not found in skills list")
        
    extracted_at = datetime.now(timezone.utc).isoformat()
    doc_payload = {
        "user_id": user_id,
        "total_skills": len(filtered_skills),
        "extracted_at": extracted_at,
        "skills": filtered_skills
    }
    
    await db_instance.db["extracted_skills"].update_one(
        {"user_id": user_id},
        {"$set": doc_payload}
    )
    
    skill_names = [s["normalized_skill"] for s in filtered_skills]
    await db_instance.db["profiles"].update_one(
        {"user_id": user_id},
        {"$set": {"skills": skill_names, "skills_updated_at": extracted_at}}
    )
    
    await log_activity(user_id, user["email"], "SKILL_DELETED", f"Deleted skill: {skill_name}")
    return doc_payload
