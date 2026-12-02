import logging
from datetime import datetime, timezone
from typing import List, Dict, Any
from fastapi import HTTPException, status
from app.database.mongodb import db_instance
from app.services.graph_service import load_careers_seed, sync_user_skills_to_graph
from app.services.skill_service import get_user_skills
from app.services.auth_service import log_activity

logger = logging.getLogger("skillgraph.recommendation_service")

def calculate_career_match(user_skills: List[str], career: Dict[str, Any]) -> Dict[str, Any]:
    """
    Explainable Graph-based Matching Algorithm:
    - User skills are compared against Career's required and optional skills.
    - Required skills carry 85% weight.
    - Optional skills carry 15% weight.
    - Generates a deterministic match percentage and clear explanation string.
    """
    user_skills_set = set(s.lower() for s in user_skills)
    
    req_skills = career.get("required_skills", [])
    opt_skills = career.get("optional_skills", [])
    
    matching_req = [s for s in req_skills if s.lower() in user_skills_set]
    missing_req = [s for s in req_skills if s.lower() not in user_skills_set]
    matching_opt = [s for s in opt_skills if s.lower() in user_skills_set]
    
    total_req_count = len(req_skills)
    req_match_count = len(matching_req)
    
    # 85% weight on required skills
    req_score = (req_match_count / total_req_count * 85.0) if total_req_count > 0 else 0.0
    
    # 15% weight on optional skills
    if len(opt_skills) > 0:
        opt_score = (len(matching_opt) / len(opt_skills)) * 15.0
    else:
        opt_score = 15.0 if req_match_count == total_req_count else 0.0
        
    match_percentage = round(min(100.0, req_score + opt_score), 1)
    
    # Build transparent textual explanation
    explanation_parts = [
        f"Matched {req_match_count} of {total_req_count} required skills ({int(req_match_count / max(1, total_req_count) * 100)}%)."
    ]
    
    if matching_opt:
        explanation_parts.append(f"Contains {len(matching_opt)} optional skill(s): {', '.join(matching_opt)}.")
    
    if missing_req:
        explanation_parts.append(f"Missing key required skills: {', '.join(missing_req[:3])}.")
    else:
        explanation_parts.append("You possess 100% of the core required skills for this role!")
        
    explanation = " ".join(explanation_parts)
    
    return {
        "career_title": career["title"],
        "domain": career.get("domain", "Technology"),
        "description": career.get("description", ""),
        "match_percentage": match_percentage,
        "required_match_count": req_match_count,
        "total_required_count": total_req_count,
        "matching_skills": matching_req,
        "missing_skills": missing_req,
        "optional_matching_skills": matching_opt,
        "explanation": explanation
    }

async def generate_user_recommendations(user: dict) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    user_id = user["id"]
    skills_data = await get_user_skills(user_id)
    user_skills_items = skills_data.get("skills", [])
    user_skill_names = [s["normalized_skill"] for s in user_skills_items]
    
    if not user_skill_names:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No skills detected in your profile. Please upload a resume and extract skills first."
        )
        
    # Sync skills to Neo4j graph nodes if connected
    await sync_user_skills_to_graph(user_id, user["email"], user_skill_names)
    
    # Load careers catalog
    careers = load_careers_seed()
    
    recommendation_list = []
    for career in careers:
        rec_item = calculate_career_match(user_skill_names, career)
        recommendation_list.append(rec_item)
        
    # Sort recommendations by match percentage descending
    recommendation_list.sort(key=lambda r: r["match_percentage"], reverse=True)
    
    generated_at = datetime.now(timezone.utc).isoformat()
    doc_payload = {
        "user_id": user_id,
        "generated_at": generated_at,
        "total_user_skills": len(user_skill_names),
        "total_recommendations": len(recommendation_list),
        "recommendations": recommendation_list
    }
    
    # Persist in MongoDB collection `recommendations`
    recs_col = db_instance.db["recommendations"]
    existing = await recs_col.find_one({"user_id": user_id})
    if existing:
        await recs_col.update_one({"user_id": user_id}, {"$set": doc_payload})
    else:
        await recs_col.insert_one(doc_payload)
        
    await log_activity(user_id, user["email"], "RECOMMENDATION_GENERATED", f"Generated {len(recommendation_list)} career recommendations")
    return doc_payload

async def get_user_recommendations(user_id: str) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    doc = await db_instance.db["recommendations"].find_one({"user_id": user_id})
    if not doc:
        return {
            "user_id": user_id,
            "generated_at": None,
            "total_user_skills": 0,
            "total_recommendations": 0,
            "recommendations": []
        }
    return {
        "user_id": user_id,
        "generated_at": doc.get("generated_at"),
        "total_user_skills": doc.get("total_user_skills", 0),
        "total_recommendations": doc.get("total_recommendations", 0),
        "recommendations": doc.get("recommendations", [])
    }
