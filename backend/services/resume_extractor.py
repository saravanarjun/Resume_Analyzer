import os
import json

from dotenv import load_dotenv
from google import genai

from models.schema import ResumeData

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("Calling Gemini...")

# =====================================================
# Single Resume Parser
# =====================================================

def extract_resume_details(
    resume_text: str,
):

    prompt = f"""
You are an expert resume parser.

Extract all information from this resume.

If a field is missing,
return empty string, 0 or empty list.

Resume:

{resume_text}
"""

    try:

        response = client.models.generate_content(

            model="gemini-2.5-flash",

            contents=prompt,

            config={

                "response_mime_type": "application/json",

                "response_schema": ResumeData,

            },

        )

        return response.parsed

    except Exception as e:

        print("\n========== GEMINI ERROR ==========")
        print(str(e))
        print("==================================\n")

        return ResumeData(
            name="Gemini API Unavailable",
            email="",
            phone="",
            linkedin="",
            github="",
            total_experience_years=0,
            skills=[],
            education=[],
            certifications=[],
            projects=[],
            experience=[],
            languages=[],
            summary=f"Gemini Error: {str(e)}"
        )


# =====================================================
# Batch Resume Parser
# =====================================================

def extract_resume_details_batch(
    resume_texts: list[str],
):

    prompt = """
You are an expert resume parser.

You will receive multiple resumes.

Extract ALL resumes.

Return ONLY a valid JSON ARRAY.

Each object MUST have this structure:

{
    "name": "",
    "email": "",
    "phone": "",
    "linkedin": "",
    "github": "",
    "total_experience_years": 0,
    "skills": [],
    "education": [],
    "certifications": [],
    "projects": [],
    "experience": [],
    "languages": [],
    "summary": ""
}

IMPORTANT:

- education MUST be a list of STRINGS.
- projects MUST be a list of STRINGS.
- experience MUST be a list of STRINGS.

Do NOT return nested objects.
Do NOT return dictionaries.
Do NOT return markdown.
Do NOT return explanations.

Return ONLY valid JSON.
Do not include trailing commas.
Do not include extra quotes.
Do not include malformed arrays.
Output must be parseable by Python json.loads().
"""

    for index, text in enumerate(
        resume_texts,
        start=1,
    ):

        prompt += f"""

========================
RESUME {index}
========================

{text}

"""

    response = client.models.generate_content(

        model="gemini-2.5-flash",

        contents=prompt,

        config={

            "response_mime_type": "application/json",

        },

    )

    print("\n========== GEMINI RESPONSE ==========")
    print(response.text)
    print("=====================================\n")

    if not response.text:

        raise Exception(
            "Gemini returned empty response."
        )

    parsed_json = json.loads(
        response.text
    )

    parsed_resumes = []

    for item in parsed_json:

        # -------------------------
        # Normalize education
        # -------------------------

        if "education" in item:

            item["education"] = [

                value

                if isinstance(value, str)

                else " | ".join(

                    str(v)

                    for v in value.values()

                )

                for value in item["education"]

            ]

        # -------------------------
        # Normalize projects
        # -------------------------

        if "projects" in item:

            item["projects"] = [

                value

                if isinstance(value, str)

                else " | ".join(

                    str(v)

                    for v in value.values()

                )

                for value in item["projects"]

            ]

        # -------------------------
        # Normalize experience
        # -------------------------

        if "experience" in item:

            item["experience"] = [

                value

                if isinstance(value, str)

                else " | ".join(

                    str(v)

                    for v in value.values()

                )

                for value in item["experience"]

            ]

        parsed_resumes.append(

            ResumeData.model_validate(

                item

            )

        )

    return parsed_resumes