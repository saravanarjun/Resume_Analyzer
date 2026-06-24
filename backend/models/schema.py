from pydantic import BaseModel


class ResumeData(BaseModel):
    name: str
    email: str
    phone: str
    linkedin: str
    github: str
    total_experience_years: float
    skills: list[str]
    education: list[str]
    certifications: list[str]
    projects: list[str]
    experience: list[str]
    languages: list[str]
    summary: str


class JDData(BaseModel):
    role: str
    required_skills: list[str]
    preferred_skills: list[str]
    minimum_experience_years: float
    education: list[str]

class RecruiterFeedback(BaseModel):

    strengths: list[str]

    weaknesses: list[str]

    recommendation: str

    interview_questions: list[str]