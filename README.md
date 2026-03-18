# AI Resume Analyzer

🇬🇧 English version below

---

# 🇷🇺 Русская версия

## Описание

Backend-проект для анализа резюме относительно вакансии.

Проект оценивает, насколько кандидат подходит под требования, и даёт рекомендации по улучшению.

---

## Что делает проект

Пользователь отправляет:

* текст резюме
* текст вакансии

Система:

1. Выделяет навыки
2. Сравнивает их с требованиями из вакансии
3. Считает semantic similarity
4. Объединяет всё в итоговый score
5. Генерирует рекомендации (через AI или fallback)

---

## Как это работает

Pipeline:

* **Skill Matching**
  Проверяем пересечение навыков между резюме и вакансией

* **Semantic Matching**
  Считаем смысловую близость текстов

* **Final Score**
  Итоговая формула:

  ```
  final_score = 0.7 * skill_score + 0.3 * semantic_score
  ```

* **AI Recommendations (LLM)**
  Используется локальная модель через Ollama (LLaMA)

* **Fallback система**
  Если AI не отвечает — используется обычный алгоритм рекомендаций

---

## Технологии

* Python
* FastAPI
* Pydantic
* Ollama (LLM)
* Jinja2 (шаблоны)

---

## API

### POST /analyze

**Request:**

```json
{
  "resume_text": "...",
  "job_text": "..."
}
```

**Response:**

```json
{
  "skill_match_score": 75,
  "semantic_match_score": 68,
  "final_match_score": 72,
  "matched_skills": ["Python", "SQL"],
  "missing_skills": ["Docker"],
  "extra_skills": ["HTML"],
  "recommendations": "..."
}
```

---

## Запуск проекта

```bash
pip install -r requirements.txt
```

```bash
uvicorn app.main:app --reload
```

Открыть:

```
http://127.0.0.1:8000
```

---

## AI часть

Используется локальная модель через Ollama:

```bash
ollama run llama3.2
```

Важно:

* AI не придумывает навыки
* работает только с тем, что передано

---

## Особенности

* Валидация через Pydantic
* Fallback при падении AI
* Минимальный frontend
* Готово для расширения

---

## Идея проекта

Сделал как pet-проект, чтобы:

* разобраться с FastAPI
* поработать с LLM локально
* собрать что-то ближе к реальному продукту

---

## Возможные улучшения

* хранение истории анализов
* UI (React / Vue)
* более точный semantic matching
* обучение модели на реальных данных

---

## Автор

Аслан Якупов

---

# 🇬🇧 English version

## Description

Backend project for analyzing a resume relative to a job description.

The project evaluates how well a candidate matches the requirements and provides recommendations for improvement.

---

## What the project does

The user sends:

* resume text
* job description text

The system:

1. Extracts skills
2. Compares them with job requirements
3. Calculates semantic similarity
4. Combines everything into a final score
5. Generates recommendations (via AI or fallback)

---

## How it works

Pipeline:

* **Skill Matching**
  Checks overlap between resume skills and job requirements

* **Semantic Matching**
  Measures how similar the texts are in meaning

* **Final Score**
  Final formula:

  ```
  final_score = 0.7 * skill_score + 0.3 * semantic_score
  ```

* **AI Recommendations (LLM)**
  Uses a local model via Ollama (LLaMA)

* **Fallback system**
  If AI fails — a basic recommendation system is used instead

---

## Technologies

* Python
* FastAPI
* Pydantic
* Ollama (LLM)
* Jinja2 (templates)

---

## API

### POST /analyze

**Request:**

```json
{
  "resume_text": "...",
  "job_text": "..."
}
```

**Response:**

```json
{
  "skill_match_score": 75,
  "semantic_match_score": 68,
  "final_match_score": 72,
  "matched_skills": ["Python", "SQL"],
  "missing_skills": ["Docker"],
  "extra_skills": ["HTML"],
  "recommendations": "..."
}
```

---

## Run the project

```bash
pip install -r requirements.txt
```

```bash
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000
```

---

## AI part

Uses a local model via Ollama:

```bash
ollama run llama3.2
```

Important:

* AI does not invent skills
* it works only with the provided input

---

## Features

* Pydantic validation
* AI fallback system
* Simple frontend
* Easy to extend

---

## Project idea

Built as a pet project to:

* learn FastAPI
* work with local LLMs
* build something closer to a real product

---

## Possible improvements

* store analysis history
* build full UI (React / Vue)
* improve semantic matching
* train on real datasets

---

## Author

Aslan Iakupov
