import os
from llama_index.core import SummaryIndex, SimpleDirectoryReader
from llama_index.llms.gemini import Gemini

def get_llm(api_key, model_name):
    # Standardizing the naming convention for Gemini
    return Gemini(model_name=f"models/{model_name}", api_key=api_key)

def process_files(uploaded_files):
    """
    Ingests uploaded files, creates temporary local copies for LlamaIndex,
    and returns a list of document objects.
    """
    documents = []
    for uploaded_file in uploaded_files:
        if uploaded_file:
            ext = os.path.splitext(uploaded_file.name)[1]
            temp_path = f"temp_{uploaded_file.name}"
            
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getvalue())
            
            # SimpleDirectoryReader handles .pdf, .docx, and .txt automatically
            reader = SimpleDirectoryReader(input_files=[temp_path])
            documents.extend(reader.load_data())
            
            if os.path.exists(temp_path):
                os.remove(temp_path)
    return documents

def run_verification(llm, documents):
    """
    Executes the RAG-based analysis using a SummaryIndex.
    """
    prompt = (
        "Act as a Senior Technical Hiring Manager. Analyze the Resume against the Job Requirement. "
        "Provide: 1. Verification Score (0-100), 2. High-Alignment Technical Areas, 3. Critical Gaps, "
        "and 4. The Bridge: Explain how their Senior Architect experience (Data Vault, Neo4J, Python/Polars) "
        "mitigates the identified gaps."
    )
    index = SummaryIndex.from_documents(documents)
    query_engine = index.as_query_engine(llm=llm)
    return query_engine.query(prompt)