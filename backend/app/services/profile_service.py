import logging
from datetime import datetime, timezone
from fastapi import HTTPException, status
from app.database.mongodb import db_instance
from app.services.resume_service import get_user_resume
from app.services.skill_service import get_user_skills
from app.services.recommendation_service import get_user_recommendations
from app.services.roadmap_service import get_user_career_roadmap
from app.services.auth_service import log_activity

logger = logging.getLogger("skillgraph.profile_service")

async def get_user_profile(user: dict) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    user_id = user["id"]
    prof_doc = await db_instance.db["profiles"].find_one({"user_id": user_id})
    skills_data = await get_user_skills(user_id)
    
    if not prof_doc:
        prof_doc = {
            "user_id": user_id,
            "name": user.get("name", ""),
            "email": user.get("email", ""),
            "phone": "",
            "location": "",
            "degree": "",
            "college": "",
            "graduation_year": "",
            "cgpa": "",
            "experience_years": "",
            "linkedin": "",
            "github": "",
            "portfolio": "",
            "resume_uploaded": False,
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
        await db_instance.db["profiles"].insert_one(prof_doc)
        
    return {
        "user_id": user_id,
        "name": prof_doc.get("name", user.get("name", "")),
        "email": prof_doc.get("email", user.get("email", "")),
        "phone": prof_doc.get("phone", ""),
        "location": prof_doc.get("location", ""),
        "degree": prof_doc.get("degree", ""),
        "college": prof_doc.get("college", ""),
        "graduation_year": prof_doc.get("graduation_year", ""),
        "cgpa": prof_doc.get("cgpa", ""),
        "experience_years": prof_doc.get("experience_years", ""),
        "linkedin": prof_doc.get("linkedin", ""),
        "github": prof_doc.get("github", ""),
        "portfolio": prof_doc.get("portfolio", ""),
        "resume_uploaded": prof_doc.get("resume_uploaded", False),
        "skills_count": skills_data.get("total_skills", 0),
        "updated_at": prof_doc.get("updated_at")
    }

async def update_user_profile(user: dict, update_data: dict) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    user_id = user["id"]
    clean_data = {k: v for k, v in update_data.items() if v is not None}
    clean_data["updated_at"] = datetime.now(timezone.utc).isoformat()
    
    await db_instance.db["profiles"].update_one(
        {"user_id": user_id},
        {"$set": clean_data},
        upsert=True
    )
    
    # Also update user name in users collection if provided
    if "name" in clean_data and clean_data["name"].strip():
        from bson import ObjectId
        await db_instance.db["users"].update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {"name": clean_data["name"].strip()}}
        )
        
    await log_activity(user_id, user["email"], "PROFILE_UPDATE", "Updated profile details")
    return await get_user_profile(user)

async def get_dashboard_summary(user: dict) -> dict:
    user_id = user["id"]
    profile = await get_user_profile(user)
    resume = await get_user_resume(user_id)
    skills_data = await get_user_skills(user_id)
    
    # Auto-extract skills and generate recommendations if resume is uploaded but skills are 0
    if resume and skills_data.get("total_skills", 0) == 0:
        try:
            from app.services.skill_service import extract_and_save_user_skills
            from app.services.recommendation_service import generate_user_recommendations
            skills_data = await extract_and_save_user_skills(user)
            await generate_user_recommendations(user)
        except Exception as e:
            logger.warning(f"Auto-extraction during dashboard summary warning: {e}")
            
    recs_data = await get_user_recommendations(user_id)
    
    top_recs = recs_data.get("recommendations", [])[:4]
    active_roadmap = None
    
    if top_recs:
        top_career_title = top_recs[0]["career_title"]
        try:
            active_roadmap = await get_user_career_roadmap(user, top_career_title)
        except Exception:
            active_roadmap = None
            
    return {
        "profile": profile,
        "resume_status": resume,
        "skills_summary": skills_data.get("skills", []),
        "top_recommendations": top_recs,
        "active_roadmap": active_roadmap
    }
