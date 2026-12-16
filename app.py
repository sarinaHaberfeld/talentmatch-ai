import streamlit as st
from pathlib import Path
from src.documents import extract_text
from src.matcher import analyze_candidate
from src.llm import enrich_analysis

st.set_page_config(page_title="TalentMatch AI", page_icon="🎯", layout="wide")

st.markdown("""
<style>
.block-container {max-width: 1180px; padding-top: 2rem;}
.hero {padding: 1.5rem 1.8rem; border-radius: 16px; background: linear-gradient(120deg,#172554,#334155); color: white; margin-bottom: 1.5rem;}
.hero h1 {color:white; margin:0 0 .4rem 0;}
.hero p {color:#dbeafe; margin:0;}
.metric-card {padding:1rem; border:1px solid #e2e8f0; border-radius:12px;}
.small-muted {color:#64748b; font-size:.88rem;}
</style>
<div class="hero">
<h1>TalentMatch AI</h1>
<p>Evidence-based candidate screening and interview preparation</p>
</div>
""", unsafe_allow_html=True)

st.caption("A portfolio demonstration built with Python and Streamlit. It assists human reviewers; it does not make hiring decisions.")

with st.sidebar:
    st.header("About this demo")
    st.write("Upload a CV and compare it with a job description. The analysis highlights evidence, gaps and follow-up questions.")
    st.info("Privacy: files are processed in the running app session. Do not upload sensitive personal data to a public deployment.")
    st.markdown("**AI mode**")
    st.write("If OPENAI_API_KEY is configured, an LLM can improve the narrative summary. Otherwise, transparent local matching is used.")

left, right = st.columns([1, 1], gap="large")
with left:
    st.subheader("1. Candidate CV")
    uploaded = st.file_uploader("Upload PDF or DOCX", type=["pdf", "docx"])
    cv_text = ""
    if uploaded:
        try:
            cv_text = extract_text(uploaded.getvalue(), uploaded.name)
            st.success(f"Extracted {len(cv_text.split())} words.")
            with st.expander("Preview extracted text"):
                st.text(cv_text[:5000] or "No text could be extracted.")
        except Exception as exc:
            st.error(f"Could not read this document: {exc}")

with right:
    st.subheader("2. Job description")
    job_text = st.text_area(
        "Paste the role requirements",
        height=270,
        placeholder="Example: We are looking for a Python developer with experience in REST APIs, SQL, AWS..."
    )

st.divider()
run = st.button("Analyze candidate", type="primary", use_container_width=True, disabled=not (cv_text.strip() and job_text.strip()))

if run:
    with st.spinner("Analyzing skills and evidence..."):
        result = analyze_candidate(cv_text, job_text)
        result = enrich_analysis(result, cv_text, job_text)
    st.session_state["analysis"] = result

result = st.session_state.get("analysis")
if result:
    st.subheader("3. Candidate assessment")
    score_col, level_col, evidence_col = st.columns(3)
    score_col.metric("Skills match", f"{result['match_score']}%")
    level_col.metric("Evidence found", str(len(result["matched_skills"])))
    evidence_col.metric("Skills to explore", str(len(result["missing_skills"])))

    st.progress(result["match_score"] / 100)
    st.caption("This score reflects keyword/skill overlap only. It is not a prediction of job performance or a hiring recommendation.")

    a, b = st.columns(2)
    with a:
        st.markdown("#### Matching skills")
        if result["matched_skills"]:
            for skill in result["matched_skills"]:
                st.markdown(f"- ✅ **{skill}**")
        else:
            st.write("No direct skill matches detected.")
    with b:
        st.markdown("#### Skills not found in the CV")
        if result["missing_skills"]:
            for skill in result["missing_skills"]:
                st.markdown(f"- ◻️ {skill}")
        else:
            st.write("No gaps detected in the selected skill list.")

    st.markdown("#### Evidence-based summary")
    st.write(result["summary"])

    st.markdown("#### Suggested interview questions")
    for idx, question in enumerate(result["interview_questions"], start=1):
        st.markdown(f"{idx}. {question}")

    st.markdown("#### Reviewer checklist")
    st.write("Use the interview to verify depth, recency and practical ownership. A missing keyword does not prove a candidate lacks a skill.")
    st.download_button(
        "Download assessment (JSON)",
        data=__import__("json").dumps(result, indent=2, ensure_ascii=False),
        file_name="candidate_assessment.json",
        mime="application/json",
        use_container_width=True
    )

st.divider()
st.markdown('<p class="small-muted">TalentMatch AI · Demonstration project · Human review required</p>', unsafe_allow_html=True)
