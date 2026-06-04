import streamlit as st
from PyPDF2 import PdfReader

st.set_page_config(page_title="ResumeIQ", page_icon="📄")

st.title("📄 ResumeIQ")
st.write("Upload your resume and analyze it.")

uploaded_file = st.file_uploader(
    "Choose a Resume PDF",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description",
    height=200
)

if uploaded_file is not None:

    st.success("Resume uploaded successfully!")

    pdf = PdfReader(uploaded_file)

    text = ""

    for page in pdf.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    st.subheader("Resume Content")

    st.text_area(
        "Extracted Text",
        text,
        height=300
    )

    skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Deep Learning",
        "Pandas",
        "NumPy",
        "Matplotlib",
        "Scikit-learn",
        "TensorFlow",
        "Power BI",
        "Tableau",
        "Excel",
        "Java",
        "C++",
        "Data Analysis"
    ]

    found_skills = []

    for skill in skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    st.subheader("Detected Skills")

    if found_skills:
        for skill in found_skills:
            st.write("✅", skill)
    else:
        st.write("No skills detected.")

    st.subheader("ATS Score")

    ats_score = min(len(found_skills) * 10, 100)

    st.progress(ats_score / 100)

    st.success(f"ATS Score: {ats_score}/100")

    if job_description:

        jd_text = job_description.lower()

        jd_skills = []
        matched_jd_skills = []

        for skill in skills:

            if skill.lower() in jd_text:
                jd_skills.append(skill)

            if (
                skill.lower() in jd_text
                and skill in found_skills
            ):
                matched_jd_skills.append(skill)

        if len(jd_skills) > 0:
            match_score = int(
                (len(matched_jd_skills) / len(jd_skills)) * 100
            )
        else:
            match_score = 0

        st.subheader("Resume Match Score")

        st.progress(match_score / 100)

        st.success(
            f"Resume matches this job by {match_score}%"
        )

        st.subheader("Matching Skills")

        if matched_jd_skills:
            for skill in matched_jd_skills:
                st.write("✅", skill)
        else:
            st.write("No matching skills found.")

    missing_skills = []

    for skill in skills:
        if skill not in found_skills:
            missing_skills.append(skill)

    st.subheader("Missing Skills")

    for skill in missing_skills:
        st.write("❌", skill)