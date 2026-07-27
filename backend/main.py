from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import os

from nlp_engine import extract_text_from_pdf, rank_resumes

app = FastAPI(title="Automated Resume Scanner")

# Allow CORS if needed
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Get absolute path for frontend static files
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")

@app.post("/api/rank")
async def api_rank_resumes(
    job_description: str = Form(...),
    files: List[UploadFile] = File(...)
):
    resumes_data = []
    
    for file in files:
        if file.filename.endswith(".pdf"):
            content = await file.read()
            text = extract_text_from_pdf(content)
            resumes_data.append({
                "filename": file.filename,
                "text": text
            })
            
    # Rank the resumes using our NLP Engine
    ranked_results = rank_resumes(job_description, resumes_data)
    
    # We don't need to send the full parsed text back to the frontend, just filename & score
    clean_results = [{"filename": r["filename"], "score": r["score"]} for r in ranked_results]
    
    return {"status": "success", "results": clean_results}

# Mount the static frontend files. 
# It serves index.html at the root automatically if named correctly,
# but we explicitly create a root route just in case.
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

@app.get("/")
def read_root():
    index_path = os.path.join(FRONTEND_DIR, "index.html")
    with open(index_path, "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())
