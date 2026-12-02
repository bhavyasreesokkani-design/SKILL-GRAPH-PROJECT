from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class TopicStatusUpdate(BaseModel):
    career_title: str
    topic_name: str
    status: str = Field(..., pattern="^(Not Started|In Progress|Completed)$")

class YouTubeVideo(BaseModel):
    title: str
    url: str
    channel: str
    duration: str
    thumbnail: Optional[str] = None

class MockQuestion(BaseModel):
    id: str
    question: str
    options: List[str]
    correct_index: int
    explanation: str

class MockTest(BaseModel):
    title: str
    passing_score: int = 70
    questions: List[MockQuestion]

class MockTestSubmitRequest(BaseModel):
    career_title: str
    topic_name: str
    score: float
    answers: Dict[str, int]

class MockTestResultResponse(BaseModel):
    passed: bool
    score: float
    passing_score: int
    message: str
    topic_status: str

class RoadmapTopicItem(BaseModel):
    level: int
    topic: str
    skills: List[str]
    known_skills: List[str]
    missing_skills: List[str]
    status: str  # "Not Started" | "In Progress" | "Completed"
    youtube_videos: List[YouTubeVideo] = []
    mock_test: Optional[MockTest] = None

class CareerRoadmapResponse(BaseModel):
    career_title: str
    domain: str
    overall_percentage: float
    completed_count: int
    total_count: int
    current_topic: Optional[str] = None
    topics: List[RoadmapTopicItem]
