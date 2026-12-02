import logging
from datetime import datetime, timezone
from bson import ObjectId
from fastapi import HTTPException, status
from app.database.mongodb import db_instance
from app.services.graph_service import load_careers_seed
from app.utils.skill_normalizer import ALIAS_MAP, CANONICAL_SKILLS
from app.services.auth_service import log_activity

logger = logging.getLogger("skillgraph.admin_service")

async def get_admin_statistics() -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    total_users = await db_instance.db["users"].count_documents({})
    total_resumes = await db_instance.db["resumes"].count_documents({})
    total_recs = await db_instance.db["recommendations"].count_documents({})
    total_careers = await db_instance.db["careers"].count_documents({})
    if total_careers == 0:
        total_careers = len(load_careers_seed())
        
    return {
        "total_users": total_users,
        "total_resumes": total_resumes,
        "total_skills": len(CANONICAL_SKILLS),
        "total_careers": total_careers,
        "total_recommendations": total_recs,
        "system_health": "Operational"
    }

async def get_admin_users() -> list:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    users_cursor = db_instance.db["users"].find({}, {"password_hash": 0})
    users = await users_cursor.to_list(length=500)
    
    result = []
    for u in users:
        u_id = str(u["_id"])
        resume_doc = await db_instance.db["resumes"].find_one({"user_id": u_id})
        result.append({
            "id": u_id,
            "name": u.get("name", ""),
            "email": u.get("email", ""),
            "role": u.get("role", "user"),
            "created_at": u.get("created_at"),
            "resume_uploaded": bool(resume_doc)
        })
    return result

async def delete_admin_user(admin_user: dict, target_user_id: str) -> bool:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    if admin_user["id"] == target_user_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Admin cannot delete their own active account")
        
    try:
        obj_id = ObjectId(target_user_id)
    except Exception:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid user ID format")
        
    user_doc = await db_instance.db["users"].find_one({"_id": obj_id})
    if not user_doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        
    # Cascade delete user artifacts
    await db_instance.db["users"].delete_one({"_id": obj_id})
    await db_instance.db["profiles"].delete_many({"user_id": target_user_id})
    await db_instance.db["resumes"].delete_many({"user_id": target_user_id})
    await db_instance.db["extracted_skills"].delete_many({"user_id": target_user_id})
    await db_instance.db["recommendations"].delete_many({"user_id": target_user_id})
    await db_instance.db["progress"].delete_many({"user_id": target_user_id})
    
    await log_activity(admin_user["id"], admin_user["email"], "ADMIN_DELETE_USER", f"Admin deleted user {user_doc.get('email')}")
    return True

async def get_admin_activity_logs() -> list:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    logs_cursor = db_instance.db["activity_logs"].find({}).sort("timestamp", -1).limit(100)
    logs = await logs_cursor.to_list(length=100)
    
    result = []
    for l in logs:
        result.append({
            "id": str(l["_id"]),
            "user_id": l.get("user_id", ""),
            "email": l.get("email", ""),
            "action": l.get("action", ""),
            "details": l.get("details", ""),
            "timestamp": l.get("timestamp", "")
        })
    return result

async def add_admin_career(admin_user: dict, career_data: dict) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    title = career_data["title"].strip()
    careers_col = db_instance.db["careers"]
    
    existing = await careers_col.find_one({"title": title})
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Career '{title}' already exists")
        
    doc = {
        "title": title,
        "domain": career_data.get("domain", "Technology"),
        "description": career_data.get("description", ""),
        "required_skills": career_data.get("required_skills", []),
        "optional_skills": career_data.get("optional_skills", []),
        "roadmap": [
            {"level": 1, "topic": f"{title} Fundamentals", "skills": career_data.get("required_skills", [])[:2]},
            {"level": 2, "topic": f"Advanced {title} Concepts", "skills": career_data.get("required_skills", [])[2:]}
        ]
    }
    
    await careers_col.insert_one(doc)
    await log_activity(admin_user["id"], admin_user["email"], "ADMIN_ADD_CAREER", f"Added career path: {title}")
    
    # Return formatted career
    doc.pop("_id", None)
    return doc

async def delete_admin_career(admin_user: dict, career_title: str) -> bool:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    res = await db_instance.db["careers"].delete_one({"title": career_title})
    if res.deleted_count == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Career '{career_title}' not found")
        
    await log_activity(admin_user["id"], admin_user["email"], "ADMIN_DELETE_CAREER", f"Deleted career path: {career_title}")
    return True
