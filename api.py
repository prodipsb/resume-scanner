from fastapi import FastAPI, File, UploadFile, Form
import shutil
import os

from pdf_reader import extract_text_from_pdf
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_parser import parse_job_description
from ats_scorer import calculate_ats_score
from suggestion_engine import generate_suggestions

app = FastAPI()

@app.post("/scan-resume")

async def scan_resume(resume: UploadFile = File(...), job_description: str = Form(...)):

    folder_path = "resumes"
    # Create the folder if it doesn't exist
    os.makedirs(folder_path, exist_ok=True)

    # Save the uploaded resume to a temporary file
    file_path = f"{folder_path}/{resume.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)

    # Extract text from the PDF resume
    resume_text = extract_text_from_pdf(file_path)
    
    # Clean the extracted text
    cleaned_resume_text = clean_text(resume_text)
    
    # Extract skills from the resume
    resume_skills = extract_skills(cleaned_resume_text)
    
    # Parse the job description to get required skills
    job_skills = parse_job_description(job_description)
    
    # Calculate ATS score and get matched/missing skills
    ats_score, matched_skills, missing_skills = calculate_ats_score(resume_skills, job_skills)
    
    # Generate suggestions based on matched and missing skills
    suggestions = generate_suggestions(matched_skills, missing_skills)
    
    return {
        "ats_score": ats_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions
    }


# from fastapi import FastAPI, File, UploadFile
# import shutil
# from pdf_reader import extract_text_from_pdf
# from skill_extractor import extract_skills
# from experience_extractor import extract_experience
# from education_extractor import extract_education
# from role_extractor import predict_role
# from resume_scorer import score_resume

# app = FastAPI()

# @app.post("/resume-analyze/")
# async def analyze_resume(file: UploadFile = File(...)):
#     file_path = f"temp_{file.filename}"
#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     text = extract_text_from_pdf(file_path)
#     skills = extract_skills(text)
#     experience = extract_experience(text)
#     education = extract_education(text)
#     role = predict_role(text)
#     score = score_resume(skills, experience)

#     return {
#         "skills": skills,
#         "experience": experience,
#         "education": education,
#         "role": role,
#         "score": score
#     }

# @app.post("/extract-skills/")
# async def extract_skills_api(file: UploadFile = File(...)):

#     file_path = f"temp_{file.filename}"

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     text = extract_text_from_pdf(file_path)
#     skills = extract_skills(text)
#     return {"skills": skills}