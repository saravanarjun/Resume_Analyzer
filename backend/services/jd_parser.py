import os

from dotenv import load_dotenv
from google import genai

from models.schema import JDData

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def extract_jd_details(jd_text: str):

    prompt = f"""
You are an expert job description parser.

Extract:

- role
- required skills
- preferred skills
- minimum experience years
- education

Return missing values as empty string, 0 or [].

Job Description:

{jd_text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": JDData,
        },
    )

    return response.parsed