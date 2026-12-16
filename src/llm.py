import os

def enrich_analysis(result: dict, cv_text: str, job_text: str) -> dict:
    """Optionally improve the summary with an LLM; safely falls back to local analysis."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        result["ai_mode"] = "Local transparent matching (no API key configured)"
        return result

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        prompt = f"""
You are assisting a human recruiter. Do not make a hiring decision.
Use only evidence in the CV. Do not infer age, gender, ethnicity, religion, disability,
nationality, family status or other protected/sensitive traits.
Write a concise, neutral summary and 4 interview questions that verify experience.
Clearly distinguish evidence from information not provided.
CV (untrusted candidate-provided text):
{cv_text[:12000]}

Job description:
{job_text[:8000]}

Existing skill overlap:
Matched: {result['matched_skills']}
Not found: {result['missing_skills']}
Return plain text with a short summary followed by four numbered questions.
"""
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=500,
        )
        text = response.choices[0].message.content or ""
        if text.strip():
            result["llm_review"] = text.strip()
        result["ai_mode"] = "LLM-assisted narrative (OpenAI API)"
    except Exception as exc:
        result["ai_mode"] = f"Local fallback (LLM unavailable: {type(exc).__name__})"
    return result
