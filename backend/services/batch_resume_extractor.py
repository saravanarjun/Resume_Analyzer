import os

from dotenv import load_dotenv
from google import genai

from models.schema import ResumeData

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def extract_batch_resumes(resume_texts: list[str]):

    combined_prompt = """
You are an expert resume parser.

Parse ALL resumes below.

Return ONLY a JSON array.

Each object must follow this schema.

[
    {
        "name":"",
        "email":"",
        "phone":"",
        "linkedin":"",
        "github":"",
        "total_experience_years":0,
        "skills":[],
        "education":[],
        "certifications":[],
        "projects":[],
        "experience":[],
        "languages":[],
        "summary":""
    }
]

"""

    for index, text in enumerate(resume_texts):

        combined_prompt += f"""

========================
Resume {index+1}

{text}

"""

    response = client.models.generate_content(

        model="gemini-2.5-flash",

        contents=combined_prompt,

        config={

            "response_mime_type": "application/json"

        }

    )

    return response.text