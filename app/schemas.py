"""Pydantic schemas for request and response validation in the resume analyzer API."""

from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    resume_text: str = Field(..., min_length=1, description="Candidate resume text")
    job_text: str = Field(..., min_length=1, description="Job description text")

    model_config = {
        "json_schema_extra": {
            "example": {
                "resume_text": "Python developer with FastAPI, PostgreSQL, Docker",
                "job_text": "Looking for a backend developer with Python, SQL, and API experience"
            }
        }
    }


class AnalyzeResponse(BaseModel):
    skill_match_score: float = Field(..., ge=0, le=100)
    semantic_match_score: float = Field(..., ge=0, le=100)
    final_match_score: float = Field(..., ge=0, le=100)
    matched_skills: list[str] = Field(..., description="Skills found both in resume and job description")
    missing_skills: list[str] = Field(..., description="Skills required by the job but missing in the resume")
    extra_skills: list[str] = Field(..., description="Skills present in resume but not required by the job")
    recommendations: str = Field(..., description="AI-generated recommendations for improving the resume")
    model_config = {
        "json_schema_extra": {
            "example": {
                "skill_match_score": 75.0,
                "semantic_match_score": 68.5,
                "final_match_score": 72.0,
                "matched_skills": ["Python", "SQL"],
                "missing_skills": ["Docker", "Kubernetes"],
                "extra_skills": ["HTML", "CSS"],
                "recommendations": "Improve your knowledge of Docker and cloud technologies."
            }
        }
    }