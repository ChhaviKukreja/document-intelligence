from fastapi import FastAPI
from pydantic import BaseModel

from src.analyzer import analyze_document


class DocumentText(BaseModel):
    text: str


app = FastAPI()


@app.get("/health")
def healthcheck():
    return {"status": "ok"}


@app.post("/analyze")
def analyze_document_api(request: DocumentText) -> dict:
    return analyze_document(request.text)
