from app.skill_extractor import extract_skills, normalize_text, remove_overlapping_skills


def test_normalize_text_converts_to_lowercase_and_removes_separators():
    text = "Python,\nFastAPI / SQL\tDocker"
    result = normalize_text(text)

    assert result == "python fastapi sql docker"


def test_extract_skills_returns_empty_list_for_blank_text():
    assert extract_skills("") == []
    assert extract_skills("   ") == []


def test_extract_skills_finds_expected_skills():
    text = """
    Python developer with FastAPI, SQL, Git, Docker and PostgreSQL experience.
    """

    result = extract_skills(text)

    assert "python" in result
    assert "fastapi" in result
    assert "sql" in result
    assert "git" in result
    assert "docker" in result
    assert "postgresql" in result


def test_extract_skills_returns_unique_skills():
    text = "Python python PYTHON SQL sql FastAPI fastapi"
    result = extract_skills(text)

    assert result.count("python") == 1
    assert result.count("sql") == 1
    assert result.count("fastapi") == 1


def test_remove_overlapping_skills_keeps_longer_skill():
    skills = ["api", "rest api", "sql"]
    result = remove_overlapping_skills(skills)

    assert "rest api" in result
    assert "sql" in result
    assert "api" not in result


def test_extract_skills_handles_overlapping_aliases():
    text = "Experience with REST API design and SQL."
    result = extract_skills(text)

    assert "rest api" in result
    assert "sql" in result
    assert "api" not in result