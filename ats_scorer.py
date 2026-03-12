def calculate_ats_score(resume_skills, job_skills):
    if not job_skills:
        return 0.0  # Avoid division by zero

    matched_skills = list(set(resume_skills) & set(job_skills))
    missing_skills = list(set(job_skills) - set(resume_skills))
    score = (len(matched_skills) / len(job_skills)) * 100
    return round(score, 2), matched_skills, missing_skills