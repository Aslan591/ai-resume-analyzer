from fastapi.testclient import TestClient

from app.main import app
from app.ai_recommender import FALLBACK_MESSAGE


client = TestClient(app)


def test_run_analysis_success_with_ai_response(monkeypatch):
    from app.main import run_analysis
    from app.schemas import AnalyzeRequest

    monkeypatch.setattr(
        "app.main.skills_matcher.scorer_result",
        lambda resume_text, job_text: (
            80.0,
            ["python", "sql"],
            ["docker"],
            ["fastapi"],
        ),
    )

    monkeypatch.setattr(
        "app.main.semantic_matcher.calculate_semantic_similarity",
        lambda resume_text, job_text: 70.0,
    )

    monkeypatch.setattr(
        "app.main.ai_recommender.generate_ai_recommendations",
        lambda final_score, matched, missing, extra: "Strong profile. Improve Docker.",
    )

    request = AnalyzeRequest(
        resume_text="Python SQL FastAPI",
        job_text="Python SQL Docker",
    )

    result = run_analysis(request)

    assert result.skill_match_score == 80.0
    assert result.semantic_match_score == 70.0
    assert result.final_match_score == 77.0
    assert result.matched_skills == ["python", "sql"]
    assert result.missing_skills == ["docker"]
    assert result.extra_skills == ["fastapi"]
    assert result.recommendations == "Strong profile. Improve Docker."


def test_run_analysis_uses_fallback_when_ai_is_unavailable(monkeypatch):
    from app.main import run_analysis
    from app.schemas import AnalyzeRequest

    monkeypatch.setattr(
        "app.main.skills_matcher.scorer_result",
        lambda resume_text, job_text: (
            60.0,
            ["python"],
            ["sql"],
            ["git"],
        ),
    )

    monkeypatch.setattr(
        "app.main.semantic_matcher.calculate_semantic_similarity",
        lambda resume_text, job_text: 50.0,
    )

    monkeypatch.setattr(
        "app.main.ai_recommender.generate_ai_recommendations",
        lambda final_score, matched, missing, extra: FALLBACK_MESSAGE,
    )

    monkeypatch.setattr(
        "app.main.recommender.generate_recommendations",
        lambda final_score, matched, missing, extra: "Fallback recommendation text.",
    )

    request = AnalyzeRequest(
        resume_text="Python Git",
        job_text="Python SQL",
    )

    result = run_analysis(request)

    assert result.skill_match_score == 60.0
    assert result.semantic_match_score == 50.0
    assert result.final_match_score == 57.0
    assert result.recommendations == "Fallback recommendation text."


def test_post_analyze_returns_expected_response(monkeypatch):
    monkeypatch.setattr(
        "app.main.skills_matcher.scorer_result",
        lambda resume_text, job_text: (
            75.0,
            ["python", "sql"],
            ["docker"],
            ["git"],
        ),
    )

    monkeypatch.setattr(
        "app.main.semantic_matcher.calculate_semantic_similarity",
        lambda resume_text, job_text: 65.0,
    )

    monkeypatch.setattr(
        "app.main.ai_recommender.generate_ai_recommendations",
        lambda final_score, matched, missing, extra: "AI recommendation text.",
    )

    response = client.post(
        "/analyze",
        json={
            "resume_text": "Python SQL Git",
            "job_text": "Python SQL Docker",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["skill_match_score"] == 75.0
    assert data["semantic_match_score"] == 65.0
    assert data["final_match_score"] == 72.0
    assert data["matched_skills"] == ["python", "sql"]
    assert data["missing_skills"] == ["docker"]
    assert data["extra_skills"] == ["git"]
    assert data["recommendations"] == "AI recommendation text."


def test_post_analyze_returns_422_for_empty_input():
    response = client.post(
        "/analyze",
        json={
            "resume_text": "",
            "job_text": "",
        },
    )

    assert response.status_code == 422


def test_home_page_returns_html():
    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]