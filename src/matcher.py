import re

# Curated skill vocabulary for the demo. Extend this list for a specific role/domain.
SKILL_VOCABULARY = [
    "python", "javascript", "typescript", "react", "angular", "streamlit",
    "django", "flask", "node.js", "c#", ".net", "sql", "sql server",
    "mysql", "postgresql", "mongodb", "aws", "azure", "docker", "kubernetes",
    "rest api", "rest apis", "microservices", "git", "github", "pytest",
    "machine learning", "natural language processing", "llm", "llms",
    "langchain", "prompt engineering", "openai", "ollama", "ci/cd",
    "html", "css", "agile", "authentication", "oauth"
]

def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower())

def _contains_term(text: str, term: str) -> bool:
    escaped = re.escape(term.lower())
    # Avoid matching "sql" inside unrelated longer words.
    return bool(re.search(r"(?<![a-z0-9])" + escaped + r"(?![a-z0-9])", text))

def analyze_candidate(cv_text: str, job_text: str) -> dict:
    """Create a transparent skills-overlap assessment; not a hiring decision."""
    cv = _normalize(cv_text)
    job = _normalize(job_text)
    required = [s for s in SKILL_VOCABULARY if _contains_term(job, s)]
    matched = [s for s in required if _contains_term(cv, s)]
    missing = [s for s in required if s not in matched]
    score = round((len(matched) / len(required)) * 100) if required else 0

    if not required:
        summary = ("No skills from the demo vocabulary were detected in the job description. "
                   "Add role-specific skills to the vocabulary or review the documents manually.")
    else:
        summary = (f"The CV contains evidence of {len(matched)} out of {len(required)} "
                   f"skills detected in the job description. The strongest next step is to "
                   "verify the candidate's practical depth and recent use of each matching skill.")
    questions = []
    for skill in matched[:3]:
        questions.append(f"Tell me about a project where you used {skill}. What did you personally design, implement and deliver?")
    for skill in missing[:3]:
        questions.append(f"Have you worked with {skill}, or with a comparable technology? Please describe a concrete example.")
    if not questions:
        questions = [
            "Walk me through a recent project and explain your individual contribution.",
            "Describe a difficult technical problem you solved and how you validated the solution.",
            "How do you test, monitor and maintain software after release?"
        ]

    return {
        "match_score": score,
        "required_skills": required,
        "matched_skills": matched,
        "missing_skills": missing,
        "summary": summary,
        "interview_questions": questions,
        "methodology": "Transparent keyword overlap against a curated skill vocabulary. No demographic or protected attributes are used.",
        "disclaimer": "Decision-support demonstration only. A human reviewer must assess context, evidence and candidate responses."
    }
