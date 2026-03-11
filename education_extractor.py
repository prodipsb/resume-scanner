
DEGREES = [
    "bsc",
    "msc",
    "phd",
    "bachelor",
    "master",
    "mba"
]

def extract_education(resume_text):
    education = []
    for degree in DEGREES:
        if degree in resume_text.lower():
            education.append(degree)
    
    return list(set(education))