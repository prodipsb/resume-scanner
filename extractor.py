import spacy
from skills_db import SKILLS


nlp = spacy.load("en_core_web_sm")

def extract_skills(text):
    
    doc = nlp(text.lower())

    found_skills = []
    for token in doc:
        if token.text in SKILLS:
            found_skills.append(token.text)
    
    return list(set(found_skills))