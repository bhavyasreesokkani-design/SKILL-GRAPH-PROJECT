import logging
from datetime import datetime, timezone
from fastapi import HTTPException, status
from app.database.mongodb import db_instance
from app.services.resume_service import get_user_resume
from app.services.skill_service import get_user_skills
from app.services.profile_service import get_user_profile
from app.services.pdf_service import generate_one_page_pdf
from app.services.auth_service import log_activity

logger = logging.getLogger("skillgraph.resume_builder_service")

async def get_user_resume_builder_data(user: dict) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    user_id = user["id"]
    doc = await db_instance.db["resume_builder_data"].find_one({"user_id": user_id})
    
    if doc:
        doc.pop("_id", None)
        return doc
        
    # Pre-fill from existing profile, parsed resume info, and extracted skills
    profile = await get_user_profile(user)
    resume = await get_user_resume(user_id)
    skills_data = await get_user_skills(user_id)
    
    parsed_info = resume.get("parsed_info", {}) if resume else {}
    user_skills = [s["normalized_skill"] for s in skills_data.get("skills", [])]
    
    edu_list = []
    if profile.get("degree"):
        edu_list.append({
            "degree": profile.get("degree", ""),
            "college": profile.get("college", ""),
            "year": profile.get("graduation_year", ""),
            "cgpa": profile.get("cgpa", "")
        })
    elif parsed_info.get("education"):
        for item in parsed_info["education"]:
            edu_list.append({
                "degree": item.get("degree", ""),
                "college": item.get("details", ""),
                "year": item.get("year", ""),
                "cgpa": ""
            })
            
    prefilled_data = {
        "user_id": user_id,
        "name": profile.get("name") or parsed_info.get("name") or user.get("name", ""),
        "email": profile.get("email") or parsed_info.get("email") or user.get("email", ""),
        "phone": profile.get("phone") or parsed_info.get("phone") or "",
        "location": profile.get("location") or "",
        "linkedin": profile.get("linkedin") or parsed_info.get("links", {}).get("linkedin", ""),
        "github": profile.get("github") or parsed_info.get("links", {}).get("github", ""),
        "portfolio": profile.get("portfolio") or parsed_info.get("links", {}).get("portfolio", ""),
        "summary": "Passionate technology professional with expertise in software engineering, backend systems, and AI models.",
        "education": edu_list or [{"degree": "Bachelor of Technology", "college": "State University", "year": "2025", "cgpa": "8.5"}],
        "experience": [
            {
                "company": "Tech Solutions Inc.",
                "role": "Software Engineering Intern",
                "duration": "Jun 2024 - Present",
                "description": "Developed REST APIs with Python & FastAPI, optimized MongoDB query performance, and containerized services using Docker."
            }
        ],
        "projects": [
            {
                "name": "SkillGraph Career Engine",
                "technologies": "Python, FastAPI, MongoDB, React",
                "link": "https://github.com/example/skillgraph",
                "description": "AI-powered career recommendation engine using Knowledge Graphs and dynamic NLP skill extraction."
            }
        ],
        "technical_skills": user_skills or ["Python", "FastAPI", "MongoDB", "SQL", "Git"],
        "soft_skills": ["Problem Solving", "Teamwork", "Communication"],
        "certifications": [
            {"name": "Certified Cloud Associate", "issuer": "AWS", "year": "2024"}
        ],
        "achievements": ["Hackathon Finalist 2024", "Dean's List Academic Excellence"],
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
    
    await db_instance.db["resume_builder_data"].insert_one(prefilled_data.copy())
    prefilled_data.pop("_id", None)
    return prefilled_data

async def save_user_resume_builder_data(user: dict, data: dict) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    user_id = user["id"]
    data["user_id"] = user_id
    data["updated_at"] = datetime.now(timezone.utc).isoformat()
    
    await db_instance.db["resume_builder_data"].update_one(
        {"user_id": user_id},
        {"$set": data},
        upsert=True
    )
    
    await log_activity(user_id, user["email"], "RESUME_BUILDER_SAVE", "Saved single-page resume builder data")
    return await get_user_resume_builder_data(user)
