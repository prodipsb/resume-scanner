from rapidfuzz import fuzz
from skills_db import SKILLS

def extract_skills(resume_text):
    skills = []
    for skill in SKILLS:
        if fuzz.partial_ratio(skill.lower(), resume_text.lower()) > 80:
            skills.append(skill)
            
    return list(set(skills))