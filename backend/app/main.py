import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.database.mongodb import connect_to_mongo, close_mongo_connection
from app.database.neo4j_db import neo4j_instance

from app.services.auth_service import seed_admin_user
from app.services.graph_service import seed_graph_data
from app.routes.auth import router as auth_router
from app.routes.resume import router as resume_router
from app.routes.skills import router as skills_router
from app.routes.careers import router as careers_router
from app.routes.recommendations import router as recommendations_router
from app.routes.roadmap import router as roadmap_router
from app.routes.profile import router as profile_router
from app.routes.admin import router as admin_router
from app.routes.resume_builder import router as resume_builder_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("skillgraph")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing SkillGraph Backend Services...")
    await connect_to_mongo()
    await seed_admin_user()
    await seed_graph_data()
    neo4j_instance.connect()
    yield
    logger.info("Shutting down SkillGraph Backend Services...")
    await close_mongo_connection()
    neo4j_instance.close()

app = FastAPI(
    title="SkillGraph API",
    description="AI-Powered Career Recommendation Engine Using Knowledge Graphs",
    version="1.0.0",
    lifespan=lifespan
)

# Enable CORS for Vite frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api")
app.include_router(resume_router, prefix="/api")
app.include_router(skills_router, prefix="/api")
app.include_router(careers_router, prefix="/api")
app.include_router(recommendations_router, prefix="/api")
app.include_router(roadmap_router, prefix="/api")
app.include_router(profile_router, prefix="/api")
app.include_router(admin_router, prefix="/api")
app.include_router(resume_builder_router, prefix="/api")

@app.get("/")
def read_root():
    return {
        "status": "online",
        "service": "SkillGraph API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/api/health")
async def health_check():
    from app.database.mongodb import db_instance
    mongo_status = "connected" if db_instance.db is not None else "disconnected"
    neo4j_status = "connected" if neo4j_instance.driver is not None else "disconnected"
    
    return {
        "status": "healthy",
        "databases": {
            "mongodb": mongo_status,
            "neo4j": neo4j_status
        }
    }
