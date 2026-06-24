import os
import json

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def evaluate_candidates_batch(
    resumes,
    jd_data,
    scores,
):
    """
    Generate recruiter feedback for multiple candidates
    in a single Gemini API call.
    """

    prompt = f"""
You are an expert technical recruiter.

Below is the Job Description.

{jd_data.model_dump()}

You will also receive multiple candidate resumes.

For EACH candidate generate:

1. strengths (list)
2. weaknesses (list)
3. recommendation (short paragraph)
4. interview_questions (list)

Return ONLY a valid JSON ARRAY.

Example:

[
    {{
        "strengths": [
            "...",
            "..."
        ],
        "weaknesses": [
            "...",
            "..."
        ],
        "recommendation": "...",
        "interview_questions": [
            "...",
            "...",
            "..."
        ]
    }}
]

Do NOT return markdown.
Do NOT return explanations.
Do NOT wrap inside ```json.
Return ONLY valid JSON.
"""

    # ------------------------------------
    # Add all candidates
    # ------------------------------------

    for index, (resume, score) in enumerate(

        zip(resumes, scores),

        start=1,

    ):

        prompt += f"""

========================================
CANDIDATE {index}
========================================

Resume:

{resume.model_dump()}

Overall Score:

{score["overall_score"]}

"""

    # ------------------------------------
    # Gemini Call
    # ------------------------------------

    response = client.models.generate_content(

        model="gemini-2.5-flash",

        contents=prompt,

        config={

            "response_mime_type": "application/json",

        },

    )

    # ------------------------------------
    # Debug
    # ------------------------------------

    print("\n========== BATCH FEEDBACK ==========")

    print(response.text)

    print("====================================\n")

    # ------------------------------------
    # Empty Response Check
    # ------------------------------------

    if not response.text:

        raise Exception(

            "Gemini returned empty feedback response."

        )

    # ------------------------------------
    # Parse JSON
    # ------------------------------------

    try:

        parsed = json.loads(

            response.text

        )

    except Exception as e:

        raise Exception(

            f"Invalid JSON returned by Gemini:\n\n{response.text}"

        ) from e

    return parsed