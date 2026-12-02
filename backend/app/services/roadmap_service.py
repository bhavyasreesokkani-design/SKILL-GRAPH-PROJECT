import logging
from datetime import datetime, timezone
from typing import List, Dict, Any
from fastapi import HTTPException, status
from app.database.mongodb import db_instance
from app.services.graph_service import load_careers_seed
from app.services.skill_service import get_user_skills
from app.services.auth_service import log_activity
from app.utils.roadmap_resources import get_resources_for_topic

logger = logging.getLogger("skillgraph.roadmap_service")

async def get_user_career_roadmap(user: dict, career_title: str) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    user_id = user["id"]
    
    # Load career details
    careers = load_careers_seed()
    career = next((c for c in careers if c["title"].lower() == career_title.lower()), None)
    if not career:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Career '{career_title}' not found")
        
    # Get user detected skills
    skills_data = await get_user_skills(user_id)
    user_skills_set = set(s["normalized_skill"].lower() for s in skills_data.get("skills", []))
    
    # Load user saved progress from MongoDB `progress` collection
    progress_doc = await db_instance.db["progress"].find_one({"user_id": user_id, "career_title": career["title"]})
    saved_topic_states = progress_doc.get("topic_states", {}) if progress_doc else {}
    
    raw_roadmap = career.get("roadmap", [])
    roadmap_topics = []
    
    completed_count = 0
    total_count = len(raw_roadmap)
    current_topic = None
    
    for item in raw_roadmap:
        topic_name = item["topic"]
        req_topic_skills = item.get("skills", [])
        
        known = [s for s in req_topic_skills if s.lower() in user_skills_set]
        missing = [s for s in req_topic_skills if s.lower() not in user_skills_set]
        
        # Determine status: user explicit status > auto-completed if user knows all skills > Not Started
        if topic_name in saved_topic_states:
            status_val = saved_topic_states[topic_name]
        elif len(req_topic_skills) > 0 and len(missing) == 0:
            status_val = "Completed"
        else:
            status_val = "Not Started"
            
        if status_val == "Completed":
            completed_count += 1
        elif current_topic is None:
            current_topic = topic_name
            
        # Get YouTube videos and Mock Test questions for topic
        yt_videos, mock_test = get_resources_for_topic(topic_name, req_topic_skills)

        roadmap_topics.append({
            "level": item["level"],
            "topic": topic_name,
            "skills": req_topic_skills,
            "known_skills": known,
            "missing_skills": missing,
            "status": status_val,
            "youtube_videos": yt_videos,
            "mock_test": mock_test
        })
        
    overall_percentage = round((completed_count / max(1, total_count)) * 100.0, 1)
    
    return {
        "career_title": career["title"],
        "domain": career.get("domain", "Technology"),
        "overall_percentage": overall_percentage,
        "completed_count": completed_count,
        "total_count": total_count,
        "current_topic": current_topic or "All topics completed!",
        "topics": roadmap_topics
    }

async def update_user_topic_status(user: dict, career_title: str, topic_name: str, new_status: str) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    user_id = user["id"]
    progress_col = db_instance.db["progress"]
    
    existing = await progress_col.find_one({"user_id": user_id, "career_title": career_title})
    topic_states = existing.get("topic_states", {}) if existing else {}
    
    topic_states[topic_name] = new_status
    updated_at = datetime.now(timezone.utc).isoformat()
    
    if existing:
        await progress_col.update_one(
            {"user_id": user_id, "career_title": career_title},
            {"$set": {"topic_states": topic_states, "updated_at": updated_at}}
        )
    else:
        await progress_col.insert_one({
            "user_id": user_id,
            "career_title": career_title,
            "topic_states": topic_states,
            "updated_at": updated_at
        })
        
    await log_activity(user_id, user["email"], "ROADMAP_PROGRESS_UPDATE", f"Updated topic '{topic_name}' to {new_status}")
    
    return await get_user_career_roadmap(user, career_title)

async def submit_user_mock_test(user: dict, career_title: str, topic_name: str, score: float, answers: dict) -> dict:
    if db_instance.db is None:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database unavailable")
        
    user_id = user["id"]
    passing_score = 70.0
    passed = score >= passing_score
    
    # Save mock test attempt to MongoDB `mock_test_results`
    attempt_doc = {
        "user_id": user_id,
        "career_title": career_title,
        "topic_name": topic_name,
        "score": score,
        "passed": passed,
        "answers": answers,
        "completed_at": datetime.now(timezone.utc).isoformat()
    }
    await db_instance.db["mock_test_results"].insert_one(attempt_doc)
    
    new_status = "Completed" if passed else "In Progress"
    
    # Auto-update topic progress status if passed
    if passed:
        await update_user_topic_status(user, career_title, topic_name, "Completed")
        msg = f"Congratulations! You scored {score:.1f}% and passed the mock test! Topic marked as Completed."
    else:
        await update_user_topic_status(user, career_title, topic_name, "In Progress")
        msg = f"You scored {score:.1f}%. The passing threshold is {passing_score}%. Keep reviewing the resources and try again!"

    await log_activity(user_id, user["email"], "MOCK_TEST_SUBMITTED", f"Completed mock test for '{topic_name}' (Score: {score}%)")
    
    return {
        "passed": passed,
        "score": score,
        "passing_score": int(passing_score),
        "message": msg,
        "topic_status": new_status
    }
