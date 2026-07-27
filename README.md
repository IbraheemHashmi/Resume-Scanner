# Neural Resume Scanner 🚀

A high-performance, 100% local, algorithm-based Automated Resume Screening Tool. Built to solve the problem of API rate limits and data privacy by operating entirely without external AI APIs (like OpenAI or Gemini). 

This tool parses PDF resumes and uses raw Machine Learning mathematics (**TF-IDF Vectorization** and **Cosine Similarity**) to rank candidates against a target Job Description.

## Features
- **100% Local Execution**: Zero API calls. Zero quotas. Complete data privacy.
- **Advanced NLP**: Uses `scikit-learn` to calculate mathematical TF-IDF document vectors.
- **Asynchronous API**: Built with `FastAPI` for lightning-fast concurrent PDF processing.
- **Developer Aesthetic UI**: A gorgeous, monochromatic, hacker-inspired web interface built with vanilla HTML/CSS/JS (no heavy frontend frameworks).

## Tech Stack
- **Backend**: Python, FastAPI, Uvicorn, scikit-learn, PyPDF2
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla), JetBrains Mono font

## How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/IbraheemHashmi/Resume-Scanner.git
cd Resume-Scanner
```

### 2. Set up the Python Environment
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
# source venv/bin/activate    # On Mac/Linux

pip install -r requirements.txt
```

### 3. Run the Server
```bash
cd backend
uvicorn main:app --reload --port 8000
```

### 4. Access the UI
Open your browser and navigate to `http://localhost:8000`

---
*Built by Ibraheem Hashmi*
