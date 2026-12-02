import os
import json
import logging
from typing import Dict, Any, List
from app.database.neo4j_db import neo4j_instance
from app.database.mongodb import db_instance

logger = logging.getLogger("skillgraph.graph_service")

CAREERS_SEED_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "careers_seed.json")

def load_careers_seed() -> List[Dict[str, Any]]:
    if os.path.exists(CAREERS_SEED_FILE):
        with open(CAREERS_SEED_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

async def seed_graph_data():
    """
    Initializes knowledge graph schema and seeds nodes/relationships in Neo4j and MongoDB.
    """
    careers_data = load_careers_seed()
    if not careers_data:
        logger.warning("No career seed data found.")
        return

    # 1. Seed MongoDB careers collection
    if db_instance.db is not None:
        try:
            careers_col = db_instance.db["careers"]
            for c in careers_data:
                await careers_col.update_one(
                    {"title": c["title"]},
                    {"$set": c},
                    upsert=True
                )
            logger.info(f"Seeded {len(careers_data)} careers into MongoDB.")
        except Exception as e:
            logger.warning(f"MongoDB career seeding error: {e}")

    # 2. Seed Neo4j Graph if driver connected
    if neo4j_instance.driver:
        try:
            logger.info("Initializing Neo4j Graph schema & constraints...")
            # Create constraints
            neo4j_instance.run_query("CREATE CONSTRAINT IF NOT EXISTS FOR (s:Skill) REQUIRE s.name IS UNIQUE")
            neo4j_instance.run_query("CREATE CONSTRAINT IF NOT EXISTS FOR (c:Career) REQUIRE c.title IS UNIQUE")
            neo4j_instance.run_query("CREATE CONSTRAINT IF NOT EXISTS FOR (u:User) REQUIRE u.id IS UNIQUE")
            
            for career in careers_data:
                # Merge Career node
                neo4j_instance.run_query(
                    "MERGE (c:Career {title: $title}) SET c.description = $desc, c.domain = $domain",
                    {"title": career["title"], "desc": career["description"], "domain": career["domain"]}
                )
                
                # Merge Required Skills
                for req_skill in career.get("required_skills", []):
                    neo4j_instance.run_query(
                        """
                        MERGE (s:Skill {name: $skill})
                        WITH s
                        MATCH (c:Career {title: $title})
                        MERGE (c)-[:REQUIRES {importance: "required"}]->(s)
                        MERGE (s)-[:SUITABLE_FOR]->(c)
                        """,
                        {"skill": req_skill, "title": career["title"]}
                    )
                    
                # Merge Optional Skills
                for opt_skill in career.get("optional_skills", []):
                    neo4j_instance.run_query(
                        """
                        MERGE (s:Skill {name: $skill})
                        WITH s
                        MATCH (c:Career {title: $title})
                        MERGE (c)-[:REQUIRES {importance: "optional"}]->(s)
                        """,
                        {"skill": opt_skill, "title": career["title"]}
                    )
                    
                # Merge Roadmap Learning Topics
                for rm in career.get("roadmap", []):
                    neo4j_instance.run_query(
                        """
                        MERGE (t:LearningTopic {name: $topic}) SET t.level = $level
                        WITH t
                        MATCH (c:Career {title: $title})
                        MERGE (c)-[:HAS_ROADMAP]->(t)
                        """,
                        {"topic": rm["topic"], "level": rm["level"], "title": career["title"]}
                    )
                    for dev_skill in rm.get("skills", []):
                        neo4j_instance.run_query(
                            """
                            MATCH (t:LearningTopic {name: $topic})
                            MERGE (s:Skill {name: $skill})
                            MERGE (t)-[:DEVELOPS]->(s)
                            """,
                            {"topic": rm["topic"], "skill": dev_skill}
                        )
                        
            logger.info("Successfully populated Neo4j Knowledge Graph nodes & relationships.")
        except Exception as e:
            logger.warning(f"Neo4j seeding warning: {e}. Graph operations running with fallback graph layer.")

async def sync_user_skills_to_graph(user_id: str, email: str, skills: List[str]):
    """
    Syncs user skills into Neo4j graph nodes and HAS_SKILL relationships.
    """
    if neo4j_instance.driver:
        try:
            # Merge User node
            neo4j_instance.run_query(
                "MERGE (u:User {id: $id}) SET u.email = $email",
                {"id": user_id, "email": email}
            )
            
            # Remove old HAS_SKILL relationships
            neo4j_instance.run_query(
                "MATCH (u:User {id: $id})-[r:HAS_SKILL]->() DELETE r",
                {"id": user_id}
            )
            
            # Connect skills
            for s_name in skills:
                neo4j_instance.run_query(
                    """
                    MATCH (u:User {id: $id})
                    MERGE (s:Skill {name: $skill})
                    MERGE (u)-[:HAS_SKILL]->(s)
                    """,
                    {"id": user_id, "skill": s_name}
                )
        except Exception as e:
            logger.warning(f"Neo4j user skill sync warning: {e}")

async def get_graph_overview() -> Dict[str, Any]:
    """
    Returns statistics about graph nodes, careers, and skills.
    """
    careers = load_careers_seed()
    all_skills = set()
    total_relationships = 0
    
    for c in careers:
        req = c.get("required_skills", [])
        opt = c.get("optional_skills", [])
        all_skills.update(req)
        all_skills.update(opt)
        total_relationships += len(req) + len(opt)
        
    neo4j_active = neo4j_instance.driver is not None
    
    return {
        "neo4j_connected": neo4j_active,
        "total_careers": len(careers),
        "total_skills": len(all_skills),
        "total_relationships": total_relationships,
        "domains": list(set(c.get("domain", "") for c in careers))
    }
