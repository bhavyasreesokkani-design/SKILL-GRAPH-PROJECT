import re
from typing import List, Dict, Any
from app.utils.skill_normalizer import normalize_skill, is_false_positive, ALIAS_MAP, FALSE_POSITIVES

def extract_skills_from_text(text: str) -> List[Dict[str, Any]]:
    """
    High-Precision Skill Extraction Pipeline:
    1. Direct dictionary boundary matching for known technical & soft skills (ALIAS_MAP).
    2. Contextual block detection strictly within designated Skills/Technologies sections.
    3. Sentence & item tokenization filtered against non-skill false positives.
    4. Fallback pass for formatted resumes.
    """
    if not text:
        return []

    detected_skills: Dict[str, Dict[str, Any]] = {}
    text_lower = text.lower()
    lines = text.split('\n')
    
    # 1. First pass: High-precision regex search for dictionary skills in ALIAS_MAP
    for alias, (canonical, category) in ALIAS_MAP.items():
        found = False
        if alias in ["c++", "c#", ".net", "c/c++", "ci/cd", "pl/sql", "plsql"]:
            found = alias in text_lower
        elif len(alias) <= 3:
            pattern = r'(?:\b|[^\w])' + re.escape(alias) + r'(?:\b|[^\w])'
            found = bool(re.search(pattern, text_lower))
        else:
            pattern = r'\b' + re.escape(alias) + r'\b'
            found = bool(re.search(pattern, text_lower))
            
        if found and not is_false_positive(alias):
            if canonical not in detected_skills:
                detected_skills[canonical] = {
                    "original_text": alias,
                    "normalized_skill": canonical,
                    "category": category,
                    "confidence": 0.95
                }

    # 2. Second pass: Section-aware candidate extraction strictly inside Skills sections
    skills_header_pattern = r'^\s*(technical\s+|key\s+|core\s+|professional\s+|software\s+|hardware\s+|tools\s*&\s*)?(skills|technologies|tools|competencies|languages|frameworks|expertise|technical\s+stack|tech\s+stack)\b'
    section_end_pattern = r'^\s*(experience|work\s+history|employment|education|projects|project\s+history|certifications|awards|summary|profile|objective|declaration|references|hobbies|interests)\b'
    category_label_pattern = r'\b(language|languages|framework|frameworks|library|libraries|tool|tools|database|databases|cloud|platform|platforms|methodology|methodologies|skill|skills|stack|competencies)\b'

    in_skills_section = False
    
    for line in lines:
        line_clean = line.strip()
        if not line_clean:
            continue
            
        # Check if line starts a Skills section
        if re.search(skills_header_pattern, line_clean, re.I):
            in_skills_section = True
            continue
            
        # Check if line starts a non-skills section (ending the Skills section)
        if in_skills_section and re.search(section_end_pattern, line_clean, re.I):
            in_skills_section = False
            
        # Only parse candidates if we are inside an explicit Skills section
        if in_skills_section:
            # If line has a sub-category colon like "Languages: Python, Java", split at colon first
            if ':' in line_clean:
                parts = line_clean.split(':', 1)
                # If part before colon is a category label, only process part after colon
                if re.search(category_label_pattern, parts[0], re.I):
                    line_to_process = parts[1]
                else:
                    line_to_process = line_clean
            else:
                line_to_process = line_clean

            # Split line by comma, pipe, slash, bullet, or tab
            items = re.split(r'[,;|\u2022\u25cf\t/]+', line_to_process)
            for item in items:
                candidate = item.strip()
                # Clean leading/trailing punctuation except + and #
                candidate = re.sub(r'^[^\w\+\#]+', '', candidate)
                candidate = re.sub(r'[^\w\s\+\#\.-]+', '', candidate).strip()
                
                # Ignore items that look like generic category headers
                if re.search(r'^(programming|technical|core|other|soft|key)?\s*' + category_label_pattern + r'$', candidate, re.I):
                    continue

                if candidate and 2 <= len(candidate) <= 35:
                    if is_false_positive(candidate):
                        continue
                        
                    canonical, category, conf_mod = normalize_skill(candidate)
                    if not canonical or is_false_positive(canonical):
                        continue

                    if canonical not in detected_skills:
                        detected_skills[canonical] = {
                            "original_text": candidate,
                            "normalized_skill": canonical,
                            "category": category,
                            "confidence": 0.85
                        }

    # 3. Fallback check: if < 3 skills detected, scan for common tech keywords
    if len(detected_skills) < 3:
        common_fallback_cues = {
            "python": ("Python", "Technical"),
            "java": ("Java", "Technical"),
            "sql": ("SQL", "Technical"),
            "html": ("HTML/CSS", "Technical"),
            "css": ("HTML/CSS", "Technical"),
            "js": ("JavaScript", "Technical"),
            "javascript": ("JavaScript", "Technical"),
            "react": ("React", "Framework"),
            "git": ("Git", "Tool"),
            "docker": ("Docker", "Tool"),
            "mongodb": ("MongoDB", "Tool"),
            "fastapi": ("FastAPI", "Framework"),
            "machine learning": ("Machine Learning", "AI/ML")
        }
        for kw, (canon, cat) in common_fallback_cues.items():
            if kw in text_lower and canon not in detected_skills:
                detected_skills[canon] = {
                    "original_text": kw,
                    "normalized_skill": canon,
                    "category": cat,
                    "confidence": 0.80
                }

    # Format result list
    final_skills = list(detected_skills.values())
    final_skills.sort(key=lambda s: s["confidence"], reverse=True)
    return final_skills
