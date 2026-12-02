import logging
from neo4j import GraphDatabase
from app.core.config import settings

logger = logging.getLogger("skillgraph.neo4j")

class Neo4jHandler:
    def __init__(self):
        self.driver = None

    def connect(self):
        try:
            self.driver = GraphDatabase.driver(
                settings.NEO4J_URI,
                auth=(settings.NEO4J_USERNAME, settings.NEO4J_PASSWORD)
            )
            # Verify connectivity
            self.driver.verify_connectivity()
            logger.info("Successfully connected to Neo4j Graph Database.")
            return True
        except Exception as e:
            logger.warning(f"Neo4j connection warning: {e}. Graph operations will fall back to in-memory graph service.")
            self.driver = None
            return False

    def close(self):
        if self.driver:
            self.driver.close()
            logger.info("Neo4j connection closed.")

    def run_query(self, query: str, parameters: dict = None):
        if not self.driver:
            logger.warning("Neo4j driver is not connected. Query skipped.")
            return []
        with self.driver.session() as session:
            result = session.run(query, parameters or {})
            return [record.data() for record in result]

neo4j_instance = Neo4jHandler()

def get_neo4j():
    return neo4j_instance
