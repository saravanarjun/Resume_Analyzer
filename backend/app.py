from fastapi import FastAPI, UploadFile, File
from typing import List
import shutil
import os
from fastapi.middleware.cors import CORSMiddleware

from services.resume_parser import extract_text
from services.resume_extractor import extract_resume_details
from services.jd_parser import extract_jd_details
from services.skill_matcher import hybrid_match
from services.score import calculate_overall_score
from services.llm_evaluator import evaluate_candidate
from services.ranking import process_multiple_resumes

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "backend/uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


# ==========================================================
# Single Resume Screening
# ==========================================================

@app.post("/screen-resume")
async def screen_resume(

    resume: UploadFile = File(...),

    jd: UploadFile = File(...)

):

    # -------------------------
    # Save Resume
    # -------------------------

    resume_path = os.path.join(

        UPLOAD_FOLDER,

        resume.filename,

    )

    with open(

        resume_path,

        "wb",

    ) as buffer:

        shutil.copyfileobj(

            resume.file,

            buffer,

        )

    # -------------------------
    # Save JD
    # -------------------------

    jd_path = os.path.join(

        UPLOAD_FOLDER,

        jd.filename,

    )

    with open(

        jd_path,

        "wb",

    ) as buffer:

        shutil.copyfileobj(

            jd.file,

            buffer,

        )

    # -------------------------
    # Extract Resume Text
    # -------------------------

    resume_text = extract_text(

        resume_path

    )

    # -------------------------
    # Read JD Text
    # -------------------------

    with open(

        jd_path,

        "r",

        encoding="utf-8",

    ) as f:

        jd_text = f.read()

    # -------------------------
    # Gemini Parsing
    # -------------------------

    resume_data = extract_resume_details(

        resume_text

    )

    jd_data = extract_jd_details(

        jd_text

    )

    # -------------------------
    # Skill Matching
    # -------------------------

    matching = hybrid_match(

        resume_data,

        jd_data,

    )

    # -------------------------
    # Score Calculation
    # -------------------------

    score_result = calculate_overall_score(

        resume_data=resume_data,

        jd_data=jd_data,

        skill_match_result=matching,

    )

    # -------------------------
    # AI Recruiter Feedback
    # -------------------------

    feedback = evaluate_candidate(

        resume_data=resume_data,

        jd_data=jd_data,

        score=score_result,

    )

    # -------------------------
    # Response
    # -------------------------

    return {

        "resume": resume_data.model_dump(),

        "job_description": jd_data.model_dump(),

        "matching": matching,

        "score": score_result,

        "feedback": feedback.model_dump(),

    }


# ==========================================================
# Multiple Resume Ranking
# ==========================================================

@app.post("/rank-resumes")
async def rank_resumes(

    resumes: List[UploadFile] = File(...),

    jd: UploadFile = File(...),

):

    # -------------------------
    # Save JD
    # -------------------------

    jd_path = os.path.join(

        UPLOAD_FOLDER,

        jd.filename,

    )

    with open(

        jd_path,

        "wb",

    ) as buffer:

        shutil.copyfileobj(

            jd.file,

            buffer,

        )

    # -------------------------
    # Read JD
    # -------------------------

    with open(

        jd_path,

        "r",

        encoding="utf-8",

    ) as f:

        jd_text = f.read()

    # -------------------------
    # Parse JD (Only Once)
    # -------------------------

    jd_data = extract_jd_details(

        jd_text

    )

    # -------------------------
    # Process All Resumes
    # -------------------------

    ranked_candidates = process_multiple_resumes(

        resume_files=resumes,

        upload_folder=UPLOAD_FOLDER,

        jd_data=jd_data,

    )

    # -------------------------
    # Final Response
    # -------------------------

    return {

        "total_candidates": len(

            ranked_candidates

        ),

        "rankings": ranked_candidates,

    }