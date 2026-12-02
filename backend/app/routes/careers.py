from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.career import CareerResponse, GraphOverviewResponse
from app.services.graph_service import load_careers_seed, get_graph_overview
from app.core.deps import get_current_user
from app.database.mongodb import db_instance

router = APIRouter(tags=["Careers & Graph"])

@router.get("/careers", response_model=List[CareerResponse])
async def list_careers():
    # Try fetching from Mongo or seed
    if db_instance.db is not None:
        try:
            docs = await db_instance.db["careers"].find({}).to_list(length=100)
            if docs:
                for d in docs:
                    d.pop("_id", None)
                return docs
        except Exception:
            pass
    return load_careers_seed()

@router.get("/careers/{title}", response_model=CareerResponse)
async def get_career_details(title: str):
    careers = load_careers_seed()
    for c in careers:
        if c["title"].lower() == title.lower():
            return c
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Career '{title}' not found")

@router.get("/graph/overview", response_model=GraphOverviewResponse)
async def graph_overview():
    return await get_graph_overview()
