import os
import json
import re
from typing import Dict, Any, Tuple

SEED_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "skills_seed.json")

def load_seed_data() -> Dict[str, Any]:
    if os.path.exists(SEED_FILE):
        with open(SEED_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"canonical_skills": {}, "false_positives": []}

seed_data = load_seed_data()
CANONICAL_SKILLS = seed_data.get("canonical_skills", {})
FALSE_POSITIVES = set(seed_data.get("false_positives", []))

# Build lookup map from alias -> (canonical_name, category)
ALIAS_MAP = {}
for canonical, info in CANONICAL_SKILLS.items():
    category = info.get("category", "Technical")
    ALIAS_MAP[canonical.lower()] = (canonical, category)
    for alias in info.get("aliases", []):
        ALIAS_MAP[alias.lower()] = (canonical, category)

def normalize_skill(raw_skill: str) -> Tuple[str, str, float]:
    """
    Normalizes raw skill string.
    Returns: (canonical_name, category, confidence_modifier) or (None, None, 0.0) if not a recognized skill.
    """
    clean_raw = raw_skill.strip().lower()
    if not clean_raw or is_false_positive(clean_raw):
        return None, None, 0.0
        
    if clean_raw in ALIAS_MAP:
        canonical, category = ALIAS_MAP[clean_raw]
        return canonical, category, 1.0
        
    # Check if raw_skill matches known technical keywords/patterns (e.g., GraphQL, PyTorch, REST API)
    words = clean_raw.split()
    if len(words) <= 3:
        title_case = raw_skill.strip().title()
        
        # Action verbs or sentence fragments are never skills
        if any(w in FALSE_POSITIVES for w in words):
            return None, None, 0.0

        # Check explicit technical indicators
        if any(kw in clean_raw for kw in ["db", "sql", "mongo", "database", "store"]):
            return title_case, "Tool", 0.85
        if any(kw in clean_raw for kw in ["framework", "boot", "api", "apis", "sdk"]):
            return title_case, "Framework", 0.85
        if any(kw in clean_raw for kw in ["cloud", "aws", "azure", "devops", "ci/cd"]):
            return title_case, "Cloud", 0.85
        if any(kw in clean_raw for kw in ["learning", "vision", "nlp", "model", "transformers"]):
            return title_case, "AI/ML", 0.85
            
    # Reject unknown random English prose/words
    return None, None, 0.0

def is_false_positive(term: str) -> bool:
    clean_term = term.strip().lower()
    if not clean_term or clean_term in FALSE_POSITIVES:
        return True
    if len(clean_term) <= 1 and clean_term not in ["c", "r"]:
        return True
    # Ignore purely numeric strings
    if clean_term.isdigit():
        return True
    # Ignore strings that look like dates or percentages
    if re.match(r'^\d+[\s\-\/\%\.\+]*\d*$', clean_term):
        return True
    return False
