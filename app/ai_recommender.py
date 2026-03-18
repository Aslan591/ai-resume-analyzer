from ollama import chat
import logging
import os

logger = logging.getLogger(__name__)

MODEL_NAME = os.getenv("MODEL_NAME", "llama3.2")
FALLBACK_MESSAGE = "AI service temporarily unavailable. Showing basic analysis."


def format_skills(skills: list[str]) -> str:
    if not skills:
        return "None"
    return ", ".join(sorted(set(skills)))


def build_system_prompt() -> str:
    """Return system prompt for LLM."""

    return (
        "You are an expert resume reviewer and career assistant. "
        "Your job is to explain resume-job fit clearly, honestly, and professionally. "
        "Use only the provided data. "
        "Do not invent skills, experience, tools, or achievements. "
        "Keep the response concise, practical, and supportive."
    )


def build_user_prompt(
    final_match_score: float,
    matched_skills: list[str],
    missing_skills: list[str],
    extra_skills: list[str],
) -> str:
    """Build user prompt with structured instructions."""

    return f"""
Analyze the candidate using the data below.

Match score: {final_match_score:.2f}

Matched skills: {format_skills(matched_skills)}
Missing skills: {format_skills(missing_skills)}
Extra skills: {format_skills(extra_skills)}

Write the answer in exactly 4 parts:

1. Overall evaluation
2. Strengths
3. Missing skills
4. Practical suggestions

Rules:
- Mention only skills from the input
- Be specific and short
- Keep the total answer under 160 words
- Do not repeat the same point twice
""".strip()


def generate_ai_recommendations(
    final_match_score: float,
    matched_skills: list[str],
    missing_skills: list[str],
    extra_skills: list[str],
) -> str:
    """
    Generate AI-based recommendations using LLM (Ollama).

    Returns:
        str: Structured feedback or fallback message
    """

    try:
        response = chat(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": build_system_prompt()},
                {"role": "user", "content": build_user_prompt(
                    final_match_score,
                    matched_skills,
                    missing_skills,
                    extra_skills
                )},
            ],
            stream=False,
            options={"temperature": 0.2},
        )

        content = response.get("message", {}).get("content", "").strip()

        return content if content else FALLBACK_MESSAGE

    except Exception as e:
        logger.error(f"AI recommender error: {e}")
        return FALLBACK_MESSAGE