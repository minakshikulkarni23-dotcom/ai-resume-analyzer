import streamlit as st
from PyPDF2 import PdfReader
import pandas as pd
import re
from io import BytesIO

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Professional ATS Resume Analyzer")
st.write("Upload your resume and optionally paste a job description to get a complete ATS score, visual skill breakdown, and downloadable report.")

# Predefined Skill Database
SKILL_DATABASE = {
    "Programming": ["python", "java", "c++", "sql", "html", "css", "javascript", "git"],
    "AI & Data Science": ["machine learning", "artificial intelligence", "data science", "pandas", "numpy", "streamlit", "tensorflow", "pytorch", "nlp"],
    "Soft Skills": ["communication", "teamwork", "leadership", "problem-solving", "time management"]
}

# Essential Resume Sections
ESSENTIAL_SECTIONS = ["education", "skills", "projects", "experience", "github", "linkedin"]

# Common words to ignore when extracting keywords from a Job Description
STOP_WORDS = {
    "and", "the", "to", "of", "in", "a", "for", "with", "on", "is", "are", "as", 
    "be", "at", "or", "from", "an", "by", "that", "this", "will", "we", "you", "your",
    "have", "has", "can", "all", "our", "work", "experience", "skills", "ability", "role"
}

# Two-column layout for inputs
col_input1, col_input2 = st.columns(2)

with col_input1:
    uploaded_file = st.file_uploader("1. Upload Resume (PDF)", type=["pdf"])

with col_input2:
    job_description = st.text_area(
        "2. Paste Target Job Description (Optional)", 
        height=130, 
        placeholder="Paste the job requirements here to calculate a custom match score..."
    )

if uploaded_file is not None:
    # Safely read PDF bytes
    bytes_data = uploaded_file.getvalue()
    pdf_stream = BytesIO(bytes_data)
    reader = PdfReader(pdf_stream)
    
    resume_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text.lower() + " "

    st.markdown("---")
    st.subheader("📊 ATS Analysis Overview")

    # 1. Skill Category Analysis
    detected_skills = []
    missing_skills = []
    category_counts = {}

    for category, skills in SKILL_DATABASE.items():
        found = [skill for skill in skills if skill in resume_text]
        missing = [skill for skill in skills if skill not in resume_text]
        detected_skills.extend(found)
        missing_skills.extend(missing)
        category_counts[category] = len(found)

    total_skills = sum(len(skills) for skills in SKILL_DATABASE.values())
    general_ats_score = int((len(detected_skills) / total_skills) * 100) if total_skills > 0 else 0

    # 2. Job Description Match Calculation
    jd_match_score = None
    jd_missing_keywords = []

    if job_description.strip():
        jd_words = set(re.findall(r'\b[a-z]{3,}\b', job_description.lower()))
        jd_keywords = jd_words - STOP_WORDS
        
        if jd_keywords:
            matched_jd = [word for word in jd_keywords if word in resume_text]
            jd_missing_keywords = sorted([word for word in jd_keywords if word not in resume_text])
            jd_match_score = int((len(matched_jd) / len(jd_keywords)) * 100)

    # Display Top Metrics
    m_col1, m_col2, m_col3, m_col4 = st.columns(4)
    with m_col1:
        st.metric("General ATS Score", f"{general_ats_score}%")
    with m_col2:
        st.metric("Skills Detected", f"{len(detected_skills)} / {total_skills}")
    with m_col3:
        if jd_match_score is not None:
            st.metric("Job Description Match", f"{jd_match_score}%")
        else:
            st.metric("Job Description Match", "N/A")
    with m_col4:
        found_sections = [sec for sec in ESSENTIAL_SECTIONS if sec in resume_text]
        st.metric("Sections Found", f"{len(found_sections)} / {len(ESSENTIAL_SECTIONS)}")

    st.progress(general_ats_score / 100)

    # 3. Visual Chart & Section Checker
    st.markdown("---")
    chart_col, sec_col = st.columns([3, 2])

    with chart_col:
        st.subheader("📈 Skill Category Breakdown")
        df_chart = pd.DataFrame({
            "Category": list(category_counts.keys()),
            "Skills Found": list(category_counts.values())
        }).set_index("Category")
        st.bar_chart(df_chart)

    with sec_col:
        st.subheader("📋 Resume Structure Check")
        for sec in ESSENTIAL_SECTIONS:
            if sec in resume_text:
                st.write(f"✅ **{sec.capitalize()}** section/link detected")
            else:
                st.write(f"⚠️ **{sec.capitalize()}** is missing")

    # 4. Detailed Skill Lists
    st.markdown("---")
    skill_col1, skill_col2 = st.columns(2)

    with skill_col1:
        st.success("✅ **Detected Skills**")
        if detected_skills:
            st.write(", ".join([s.title() for s in detected_skills]))
        else:
            st.write("No matching database skills found.")

    with skill_col2:
        st.error("❌ **Recommended Skills to Add**")
        if missing_skills:
            st.write(", ".join([s.title() for s in missing_skills]))
        else:
            st.write("All core skills detected!")

    if job_description.strip() and jd_missing_keywords:
        st.warning("🎯 **Missing Keywords from Job Description (Top 15):**")
        st.write(", ".join(jd_missing_keywords[:15]))

    # 5. Downloadable Analysis Report
    st.markdown("---")
    report_text = f"""ATS RESUME ANALYSIS REPORT
==========================
General ATS Score: {general_ats_score}%
Job Description Match: {f'{jd_match_score}%' if jd_match_score is not None else 'Not Provided'}
Skills Detected ({len(detected_skills)}/{total_skills}): {', '.join([s.title() for s in detected_skills])}
Recommended Skills to Add: {', '.join([s.title() for s in missing_skills])}
Sections Detected: {', '.join([s.title() for s in found_sections])}
Missing JD Keywords: {', '.join(jd_missing_keywords[:15]) if jd_missing_keywords else 'None'}
"""
    st.download_button(
        label="📥 Download Full Analysis Report (.txt)",
        data=report_text,
        file_name="ats_resume_report.txt",
        mime="text/plain"
    )