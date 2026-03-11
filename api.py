from fastapi import FastAPI, File, UploadFile
import shutil
from pdf_reader import extract_text_from_pdf
from skill_extractor import extract_skills
from experience_extractor import extract_experience
from education_extractor import extract_education
from role_extractor import predict_role
from resume_scorer import score_resume

app = FastAPI()

@app.post("/resume-analyze/")
async def analyze_resume(file: UploadFile = File(...)):
    file_path = f"temp_{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_pdf(file_path)
    skills = extract_skills(text)
    experience = extract_experience(text)
    education = extract_education(text)
    role = predict_role(text)
    score = score_resume(skills, experience)

    return {
        "skills": skills,
        "experience": experience,
        "education": education,
        "role": role,
        "score": score
    }

# @app.post("/extract-skills/")
# async def extract_skills_api(file: UploadFile = File(...)):

#     file_path = f"temp_{file.filename}"

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     text = extract_text_from_pdf(file_path)
#     skills = extract_skills(text)
#     return {"skills": skills}