import streamlit as st
from modules.engine import get_llm, process_files, run_verification

st.set_page_config(page_title="Candidate Verifier", page_icon="🕵️‍♂️", layout="wide")

st.title("🕵️‍♂️ Candidate Verifier")
st.subheader("AI-Driven Technical Alignment & Gap Analysis")

# Sidebar Configuration
with st.sidebar:
    st.header("Authentication")
    api_key = st.text_input("Enter Gemini API Key", type="password")
    model_choice = st.selectbox("Select Intelligence Level", ["gemini-flash-latest", "gemini-pro-latest"])
    st.divider()
    st.info("This tool uses RAG (Retrieval-Augmented Generation) to verify candidate suitability.")

# Main Interface
col1, col2 = st.columns(2)
with col1:
    job_file = st.file_uploader("Step 1: Upload Job Requirement (pdf, docx, txt)", type=["pdf", "docx", "txt"])
with col2:
    resume_file = st.file_uploader("Step 2: Upload Candidate Resume (pdf, docx, txt)", type=["pdf", "docx", "txt"])

if st.button("Run Verification Analysis"):
    if not api_key:
        st.error("Please provide an API key.")
    elif not job_file or not resume_file:
        st.warning("Please upload both required documents.")
    else:
        with st.spinner("Synthesizing data and verifying alignment..."):
            try:
                llm = get_llm(api_key, model_choice)
                docs = process_files([job_file, resume_file])
                response = run_verification(llm, docs)
                
                st.divider()
                st.markdown(response.response)
            except Exception as e:
                st.error(f"Analysis Failed: {e}")