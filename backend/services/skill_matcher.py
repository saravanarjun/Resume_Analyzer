import json
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def exact_match(resume_skills, jd_skills):

    resume_set = {
        skill.strip().lower()
        for skill in resume_skills
    }

    jd_set = {
        skill.strip().lower()
        for skill in jd_skills
    }

    matched = sorted(list(resume_set & jd_set))
    missing = sorted(list(jd_set - resume_set))
    extra = sorted(list(resume_set - jd_set))

    percentage = (
        round(len(matched) / len(jd_set) * 100, 2)
        if jd_set
        else 0
    )

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "extra_skills": extra,
        "match_percentage": percentage,
    }

def semantic_match(resume_skills, jd_skills):

    prompt = f"""
You are an expert recruiter.

Resume Skills:
{resume_skills}

Required Skills:
{jd_skills}

Treat equivalent technologies as same.

Examples:
- JS = JavaScript
- React = ReactJS
- Node = Node.js
- Postgres = PostgreSQL

Return ONLY valid JSON.

Format:

{{
    "matched_skills": [],
    "missing_skills": [],
    "extra_skills": [],
    "match_percentage": 0
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",

        contents=prompt,

        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)

def hybrid_match(resume_data, jd_data):

    exact = exact_match(
        resume_data.skills,
        jd_data.required_skills
    )

    if exact["match_percentage"] == 100:
        return exact

    semantic = semantic_match(
        resume_data.skills,
        jd_data.required_skills
    )

    return semantic