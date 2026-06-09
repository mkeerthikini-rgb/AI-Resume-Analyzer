import streamlit as st

st.set_page_config(page_title="AI Resume Analyzer")

st.title("🧠 AI Resume Analyzer")

st.write("Upload your resume and get basic analysis.")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)", 
    type=["pdf"]
)

if uploaded_file is not None:
    st.success("✅ Resume uploaded successfully!")

    st.write("File Name:", uploaded_file.name)
    st.write("File Size:", uploaded_file.size, "bytes")

    st.info("Resume analysis feature will be added in the next version.")
