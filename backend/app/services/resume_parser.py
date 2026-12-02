import re
from typing import Dict, Any, List

def extract_email(text: str) -> str:
    match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
    return match.group(0) if match else ""

def extract_phone(text: str) -> str:
    # Matches international and standard phone formats
    match = re.search(r'(\+?\d{1,3}[\s-]?)?\(?\d{3}\)?[\s-]?\d{3}[\s-]?\d{4}', text)
    return match.group(0) if match else ""

def extract_links(text: str) -> Dict[str, str]:
    links = {"linkedin": "", "github": "", "portfolio": ""}
    
    linkedin_match = re.search(r'(https?://)?(www\.)?linkedin\.com/in/[a-zA-Z0-9_-]+/?', text, re.I)
    if linkedin_match:
        links["linkedin"] = linkedin_match.group(0)
        
    github_match = re.search(r'(https?://)?(www\.)?github\.com/[a-zA-Z0-9_-]+/?', text, re.I)
    if github_match:
        links["github"] = github_match.group(0)
        
    portfolio_match = re.search(r'(https?://)?(www\.)?[a-zA-Z0-9_-]+\.(io|me|dev|com|tech|portfolio)/?', text, re.I)
    if portfolio_match and not linkedin_match and not github_match:
        links["portfolio"] = portfolio_match.group(0)
        
    return links

def extract_name(text: str) -> str:
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    if not lines:
        return ""
    # Usually the first 1-3 lines contain the candidate name
    for line in lines[:3]:
        # Filter out lines that look like emails, phone numbers, or section headers
        if "@" in line or "resume" in line.lower() or "curriculum" in line.lower():
            continue
        if len(line.split()) <= 4 and re.match(r'^[a-zA-Z\s.-]+$', line):
            return line.title()
    return lines[0].title() if lines else ""

def extract_education(text: str) -> List[Dict[str, str]]:
    education = []
    degree_keywords = [
        "Bachelor", "Master", "Ph.D", "B.Tech", "M.Tech", "B.E.", "M.E.", "B.S.", "M.S.",
        "BSc", "MSc", "BCA", "MCA", "Diploma", "Associate"
    ]
    
    lines = text.split('\n')
    in_edu_section = False
    
    for line in lines:
        line_clean = line.strip()
        if re.search(r'\b(Education|Academic Background|Qualification)\b', line_clean, re.I):
            in_edu_section = True
            continue
        elif in_edu_section and re.search(r'\b(Experience|Projects|Skills|Certifications|Work)\b', line_clean, re.I):
            in_edu_section = False
            
        if in_edu_section or any(deg.lower() in line_clean.lower() for deg in degree_keywords):
            for deg in degree_keywords:
                if deg.lower() in line_clean.lower():
                    # Attempt to extract year
                    year_match = re.search(r'\b(19|20)\d{2}\b', line_clean)
                    year = year_match.group(0) if year_match else ""
                    education.append({
                        "degree": deg,
                        "details": line_clean,
                        "year": year
                    })
                    break
    return education[:3]

def extract_resume_info(text: str) -> Dict[str, Any]:
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "links": extract_links(text),
        "education": extract_education(text)
    }
