
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from langchain_ollama import ChatOllama
from pathlib import Path
import shutil

app = FastAPI(
    title="REALTIME-RAG-QA",
    description="Real-Time RAG Application with AI Quality Testing",
    version="1.0.0"
)

# Project document storage folder
DOCUMENTS_DIR = Path(__file__).resolve().parent.parent / "documents"
DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)


# Root API
@app.get("/")
def root():
    return {
        "message": "Welcome to REALTIME-RAG-QA Backend",
        "status": "Running"
    }


# Health-check API
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "REALTIME-RAG-QA"
    }


# Question request model
class QuestionRequest(BaseModel):
    question: str


# Connect LangChain to Ollama
llm = ChatOllama(
    model="llama3.1:8b",
    temperature=0
)


# Question-answer API
@app.post("/ask")
def ask_question(request: QuestionRequest):
    response = llm.invoke(request.question)

    return {
        "question": request.question,
        "answer": response.content
    }


# PDF upload API
@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    safe_filename = Path(file.filename).name
    file_path = DOCUMENTS_DIR / safe_filename

    with file.file as source:
        with open(file_path, "wb") as destination:
            shutil.copyfileobj(source, destination)

    return {
        "filename": safe_filename,
        "status": "uploaded",
        "message": "PDF uploaded successfully"
    }
