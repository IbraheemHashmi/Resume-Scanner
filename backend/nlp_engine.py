import io
import re
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extracts raw text from a PDF file byte stream."""
    try:
        reader = PdfReader(io.BytesIO(file_bytes))
        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + " "
        # Basic cleanup: remove extra newlines and spaces
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return ""

def rank_resumes(job_description: str, resumes: list[dict]) -> list[dict]:
    """
    Ranks resumes against a job description using TF-IDF and Cosine Similarity.
    resumes: [{'filename': 'resume1.pdf', 'text': '...'}, ...]
    """
    if not resumes or not job_description.strip():
        return resumes

    # Create a list of all documents: Index 0 is the Job Description
    documents = [job_description]
    for r in resumes:
        documents.append(r['text'])

    # Initialize TF-IDF Vectorizer with basic english stop words removed
    vectorizer = TfidfVectorizer(stop_words='english')
    
    # Fit and transform the documents into a TF-IDF matrix
    tfidf_matrix = vectorizer.fit_transform(documents)

    # Calculate cosine similarity of all documents against the Job Description (index 0)
    # tfidf_matrix[0:1] is the JD. tfidf_matrix[1:] are the resumes.
    similarity_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

    # Append scores to the resume dictionaries
    for i, r in enumerate(resumes):
        # Convert to percentage and round to 2 decimal places
        r['score'] = round(similarity_scores[i] * 100, 2)

    # Sort the resumes by score in descending order
    ranked_resumes = sorted(resumes, key=lambda x: x['score'], reverse=True)
    
    return ranked_resumes
