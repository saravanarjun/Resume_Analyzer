import os

from dotenv import load_dotenv

from google import genai

from models.schema import RecruiterFeedback

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def evaluate_candidate(

    resume_data,

    jd_data,

    score,

):

    prompt = f"""
You are an experienced technical recruiter.

Resume:

{resume_data.model_dump()}

Job Description:

{jd_data.model_dump()}

Overall Score:

{score["overall_score"]}

Generate:

1. Top strengths

2. Weaknesses

3. Recommendation

Choose only one:

- Hire

- Shortlist

- Reject

4. 5 technical interview questions
"""

    response = client.models.generate_content(

        model="gemini-2.5-flash",

        contents=prompt,

        config={

            "response_mime_type": "application/json",

            "response_schema": RecruiterFeedback,

        },

    )

    return response.parsed