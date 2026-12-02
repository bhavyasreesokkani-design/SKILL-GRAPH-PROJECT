from fastapi import APIRouter, Depends
from app.schemas.roadmap import CareerRoadmapResponse, TopicStatusUpdate, MockTestSubmitRequest, MockTestResultResponse
from app.services.roadmap_service import get_user_career_roadmap, update_user_topic_status, submit_user_mock_test
from app.core.deps import get_current_user

router = APIRouter(tags=["Career Roadmap & Progress"])

@router.get("/roadmap/{career_title}", response_model=CareerRoadmapResponse)
async def get_roadmap(career_title: str, current_user: dict = Depends(get_current_user)):
    result = await get_user_career_roadmap(current_user, career_title)
    return result

@router.put("/progress/update-topic", response_model=CareerRoadmapResponse)
async def update_topic(payload: TopicStatusUpdate, current_user: dict = Depends(get_current_user)):
    result = await update_user_topic_status(current_user, payload.career_title, payload.topic_name, payload.status)
    return result

@router.post("/progress/submit-mock-test", response_model=MockTestResultResponse)
async def submit_mock_test(payload: MockTestSubmitRequest, current_user: dict = Depends(get_current_user)):
    result = await submit_user_mock_test(
        current_user,
        payload.career_title,
        payload.topic_name,
        payload.score,
        payload.answers
    )
    return result
