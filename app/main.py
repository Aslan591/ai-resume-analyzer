from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app import skills_matcher, recommender, semantic_matcher, ai_recommender
from app.schemas import AnalyzeRequest, AnalyzeResponse

app = FastAPI()
templates = Jinja2Templates(directory="templates")

SKILL_WEIGHT = 0.7
SEMANTIC_WEIGHT = 0.3


def run_analysis(data: AnalyzeRequest) -> AnalyzeResponse:
    """
    Run full resume-job analysis pipeline.
    """

    try:
        # Step 1: Skill matching
        skill_match_score, matched_skills, missing_skills, extra_skills = (
            skills_matcher.scorer_result(
                data.resume_text,
                data.job_text
            )
        )

        # Step 2: Semantic similarity
        semantic_match_score = semantic_matcher.calculate_semantic_similarity(
            data.resume_text,
            data.job_text
        )

        # Step 3: Final score
        final_match_score = round(
            SKILL_WEIGHT * skill_match_score +
            SEMANTIC_WEIGHT * semantic_match_score,
            2
        )

        # Step 4: AI recommendations
        recommendations_text = ai_recommender.generate_ai_recommendations(
            final_match_score,
            matched_skills,
            missing_skills,
            extra_skills
        )

        # Step 5: Fallback
        if recommendations_text == ai_recommender.FALLBACK_MESSAGE:
            recommendations_text = recommender.generate_recommendations(
                final_match_score,
                matched_skills,
                missing_skills,
                extra_skills
            )

        return AnalyzeResponse(
            skill_match_score=skill_match_score,
            semantic_match_score=semantic_match_score,
            final_match_score=final_match_score,
            matched_skills=matched_skills,
            missing_skills=missing_skills,
            extra_skills=extra_skills,
            recommendations=recommendations_text
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(data: AnalyzeRequest) -> AnalyzeResponse:
    return run_analysis(data)