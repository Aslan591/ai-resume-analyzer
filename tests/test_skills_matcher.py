from app.skills_matcher import scorer_result


def test_scorer_result_returns_correct_match_data():
    resume_text = "Python SQL FastAPI Git"
    job_text = "Python SQL Docker"

    match_score, matched_skills, missing_skills, extra_skills = scorer_result(
        resume_text,
        job_text,
    )

    assert match_score == (2 / 3) * 100
    assert matched_skills == ["python", "sql"]
    assert missing_skills == ["docker"]
    assert extra_skills == ["fastapi", "git"]


def test_scorer_result_returns_zero_when_job_has_no_detected_skills():
    resume_text = "Python SQL FastAPI"
    job_text = "Motivated team player with strong communication skills"

    match_score, matched_skills, missing_skills, extra_skills = scorer_result(
        resume_text,
        job_text,
    )

    assert match_score == 0.0
    assert matched_skills == []
    assert missing_skills == []
    assert extra_skills == ["fastapi", "python", "sql"]


def test_scorer_result_returns_full_match_when_all_skills_match():
    resume_text = "Python SQL Docker"
    job_text = "Python SQL Docker"

    match_score, matched_skills, missing_skills, extra_skills = scorer_result(
        resume_text,
        job_text,
    )

    assert match_score == 100.0
    assert matched_skills == ["python", "sql", "docker"]
    assert missing_skills == []
    assert extra_skills == []