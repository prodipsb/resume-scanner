import re

def extract_experience(resume_text):

    pattern = r'(\d+)\+?\s*(years|yrs)'

    matches = re.findall(pattern, resume_text.lower())

    years = [int(match[0]) for match in matches]
    return max(years) if years else 0