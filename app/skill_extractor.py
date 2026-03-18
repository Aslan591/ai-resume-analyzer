import json
import re
from pathlib import Path
from functools import lru_cache

SKILLS_PATH = Path(__file__).resolve().parent.parent / "data" / "skills.json"

@lru_cache(maxsize=1)
def load_skills() -> dict[str, list[str]]:
    with open(SKILLS_PATH, "r", encoding="utf-8") as f:
        skills_data = json.load(f)
        return skills_data


def normalize_text(text: str) -> str:
    """
    Normalize text for skill matching:
    - lowercase
    - replace separators with spaces
    - remove punctuation
    - collapse extra whitespace
    """

    text = text.lower()
    text = text.replace("\n", " ")
    text = text.replace("\t", " ")
    text = text.replace("/", " ")
    text = text.replace("-", " ")

    text = re.sub(r"[.,;:()]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def remove_overlapping_skills(skills: list[str]) -> list[str]:
    """
    Remove shorter skills if they are fully contained
    inside a longer already matched skill.
    """

    sorted_skills = sorted(skills, key=len, reverse=True)
    filtered_skills = []

    for skill in sorted_skills:
        normalized_skill_tokens = normalize_text(skill).split()
        should_skip = False

        for kept_skill in filtered_skills:
            normalized_kept_tokens = normalize_text(kept_skill).split()

            for i in range(len(normalized_kept_tokens) - len(normalized_skill_tokens) + 1):
                if normalized_kept_tokens[i:i + len(normalized_skill_tokens)] == normalized_skill_tokens:
                    should_skip = True
                    break

            if should_skip:
                break

        if not should_skip:
            filtered_skills.append(skill)

    return filtered_skills


def extract_skills(text: str) -> list[str]:
    """
    Extract canonical skill names from raw text using aliases from skills.json.
    """

    if not text.strip():
        return []
    matched_skills = []
    skills: dict[str, list[str]] = load_skills()
    normalized_text = normalize_text(text)

    for canonical_skill, aliases in skills.items():
        for alias in aliases:
            normalized_alias = normalize_text(alias)
            # Use word boundaries for simple alphanumeric aliases,
            # otherwise use custom boundaries for special cases.
            if re.fullmatch(r"[a-z0-9 ]+", normalized_alias):
                pattern = r"\b" + re.escape(normalized_alias) + r"\b"
            else:
                pattern = r"(?<!\w)" + re.escape(normalized_alias) + r"(?!\w)"

            if re.search(pattern, normalized_text):
                matched_skills.append(canonical_skill)
                break

    matched_skills = remove_overlapping_skills(matched_skills)
    return sorted(matched_skills)
