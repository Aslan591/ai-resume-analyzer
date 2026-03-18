from typing import List, Tuple

from app import skill_extractor


def scorer_result(
    resume_text: str,
    job_requirements: str
) -> Tuple[float, List[str], List[str], List[str]]:
    """
    Compare candidate skills with job requirements.

    Args:
        resume_text (str): Raw resume text.
        job_requirements (str): Job description text.

    Returns:
        Tuple containing:
            - match_score (float): percentage match (0–100)
            - matched_skills (List[str])
            - missing_skills (List[str])
            - extra_skills (List[str])
    """

    candidate_skills = skill_extractor.extract_skills(resume_text)
    job_skills = skill_extractor.extract_skills(job_requirements)

    matched_skills = _get_matched_skills(candidate_skills, job_skills)
    missing_skills = _get_missing_skills(candidate_skills, job_skills)
    extra_skills = _get_extra_skills(candidate_skills, job_skills)

    match_score = _calculate_match_score(matched_skills, job_skills)

    return match_score, matched_skills, missing_skills, extra_skills



# Helper functions
def _get_matched_skills(
    candidate_skills: List[str],
    job_skills: List[str]
) -> List[str]:
    return [skill for skill in job_skills if skill in candidate_skills]


def _get_missing_skills(
    candidate_skills: List[str],
    job_skills: List[str]
) -> List[str]:
    return [skill for skill in job_skills if skill not in candidate_skills]


def _get_extra_skills(
    candidate_skills: List[str],
    job_skills: List[str]
) -> List[str]:
    return [skill for skill in candidate_skills if skill not in job_skills]


def _calculate_match_score(
    matched_skills: List[str],
    job_skills: List[str]
) -> float:
    if not job_skills:
        return 0.0

    return len(matched_skills) / len(job_skills) * 100