from src.matcher import analyze_candidate

def test_matcher_detects_overlap_and_gaps():
    cv = "I build Python and React applications with SQL databases."
    job = "Looking for Python, React, AWS and SQL experience."
    result = analyze_candidate(cv, job)
    assert set(result["matched_skills"]) == {"python", "react", "sql"}
    assert result["missing_skills"] == ["aws"]
    assert result["match_score"] == 75

def test_no_detected_skills_is_safe():
    result = analyze_candidate("General experience", "Seeking a friendly team player.")
    assert result["match_score"] == 0
    assert result["required_skills"] == []
