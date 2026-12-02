from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class RoadmapStep(BaseModel):
    level: int
    topic: str
    skills: List[str]

class CareerResponse(BaseModel):
    title: str
    domain: str
    description: str
    required_skills: List[str]
    optional_skills: List[str]
    roadmap: List[RoadmapStep]

class GraphOverviewResponse(BaseModel):
    neo4j_connected: bool
    total_careers: int
    total_skills: int
    total_relationships: int
    domains: List[str]
