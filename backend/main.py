from fastapi import FastAPI
from pydantic import BaseModel

from backend.rules import check

app = FastAPI(title="Scam Shield")


class CheckRequest(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/check")
def check_text(request: CheckRequest):
    return check(request.text)