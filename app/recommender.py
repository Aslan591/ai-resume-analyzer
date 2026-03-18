EXCELLENT_THRESHOLD = 99
GOOD_THRESHOLD = 80
AVERAGE_THRESHOLD = 60

def generate_recommendations(
    match_score: float,
    matched_skills: list[str],
    missing_skills: list[str],
    extra_skills: list[str]
) -> str:
    """
    Generate human-readable recommendations based on skill matching results.

    Args:
        match_score (float): Overall match percentage (0–100)
        matched_skills (list[str]): Skills found in both resume and job
        missing_skills (list[str]): Skills required but not found
        extra_skills (list[str]): Additional skills not required

    Returns:
        str: Formatted recommendation text
    """

    recommendations = []

    if match_score >= EXCELLENT_THRESHOLD:
        recommendations.append("You are an excellent match for this position.")
    elif match_score >= GOOD_THRESHOLD:
        recommendations.append("Good match, but improving missing skills will strengthen your profile.")
    elif match_score >= AVERAGE_THRESHOLD:
        recommendations.append("Decent match, but several important skills are missing.")
    else:
        recommendations.append("Low match. Consider improving your skills to better fit the job requirements.")

    if matched_skills:
        recommendations.append("Your relevant skills: " + ", ".join(matched_skills))

    if missing_skills:
        recommendations.append("Skills to improve: " + ", ".join(missing_skills))

    if extra_skills:
        recommendations.append("Additional skills: " + ", ".join(extra_skills))

    return "\n".join(recommendations)
