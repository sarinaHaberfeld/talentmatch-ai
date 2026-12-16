# TalentMatch AI — Recruitment Assistant

A working portfolio demonstration that compares a candidate CV with a job description, identifies skills evidenced in the CV, highlights skills not found, and suggests structured interview questions.

**Built from scratch as an independent portfolio project. It is not represented as prior employer work.**

## Features

- Upload CVs in PDF or DOCX format.
- Paste a job description.
- Extract text from uploaded documents.
- Compare detected skills using transparent, inspectable Python logic.
- Show matching skills and skills not found in the CV.
- Generate evidence-focused interview questions.
- Optional LLM-assisted narrative using the OpenAI API.
- Download the assessment as JSON.
- Automated tests for core matching logic.

## Tech stack

- Python 3
- Streamlit
- PyPDF
- python-docx
- OpenAI API (optional)
- Pytest

## Run locally

```bash
git clone https://github.com/YOUR_USERNAME/talentmatch-ai.git
cd talentmatch-ai

python -m venv .venv
# macOS / Linux:
source .venv/bin/activate
# Windows:
# .venv\Scripts\activate

pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit (usually `http://localhost:8501`).

## Optional LLM setup

The application works without an API key using its local, explainable matching engine.

To enable LLM-assisted summaries:
1. Copy `.env.example` to `.env`.
2. Add your own API key to `OPENAI_API_KEY`.
3. Export the variables in your shell before starting Streamlit, or configure them in your deployment's secrets manager.

Never commit `.env`, API keys, credentials or candidate CVs to GitHub.

## Run tests

```bash
pytest -q
```

## Architecture

```text
app.py
  ├── src/documents.py  # PDF/DOCX text extraction
  ├── src/matcher.py    # Transparent skill matching and questions
  └── src/llm.py        # Optional LLM narrative with local fallback
```

## Important limitations and responsible use

- The match score is a keyword-overlap indicator, not a measure of candidate quality or probability of success.
- A missing keyword does not mean a candidate lacks that skill.
- The tool must not make, rank or automate hiring decisions.
- Human reviewers must verify experience, context and candidate responses.
- Do not use protected or sensitive personal characteristics in screening.
- For a real deployment, add authentication, access controls, retention policies, encryption, audit logging and legal/privacy review.
- Uploaded CVs may contain personal data. Use synthetic/demo documents in public demos and do not upload real candidate data to an untrusted deployment.

## Demo walkthrough

1. Upload a sample PDF or DOCX CV.
2. Paste a job description containing skills such as Python, React, SQL and AWS.
3. Select **Analyze candidate**.
4. Review the match breakdown and follow-up questions.
5. Download the JSON assessment.

## Author

Sarah Berzon  
AI & Full Stack Developer  
GitHub: https://github.com/sarinaHaberfeld

---

This project is an independent demonstration created for learning and portfolio purposes.
