# 🕵️‍♂️ Candidate Verifier

A professional-grade **RAG (Retrieval-Augmented Generation)** application designed to verify technical alignment between complex job requirements and senior-level engineering profiles.

## 🚀 Overview
Candidate Verifier goes beyond simple keyword matching. It utilizes **LlamaIndex** and **Google Gemini 1.5** to perform deep semantic analysis, identifying how foundational architectural experience (e.g., Data Vault 2.0, Graph Databases, distributed systems) can "bridge" specific requirement gaps.

## 🛠️ Tech Stack
* **Language:** Python 3.11+
* **Orchestration:** LlamaIndex (RAG Framework)
* **LLM:** Google Gemini 1.5 Pro / Flash
* **UI:** Streamlit
* **Document Parsing:** PyPDF, Docx2txt

## 🏗️ Architecture & Security
* **Modular Design:** Decoupled UI (`app.py`) from the analysis engine (`modules/engine.py`) to support unit testing and scalability.
* **Privacy-First:** Utilizes zero-storage temporary processing. Documents are processed in RAM and temporary files are purged immediately after ingestion.
* **Intelligent Bridging:** Custom prompt engineering focused on "The Bridge"—identifying transferable senior-level competencies that mitigate specific technical gaps.

## 📥 Installation & Setup
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/candidate-verifier.git](https://github.com/YOUR_USERNAME/candidate-verifier.git)
   cd candidate-verifier