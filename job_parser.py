from skill_extractor import extract_skills

def parse_job_description(job_description):
    skills = extract_skills(job_description)
    return skills