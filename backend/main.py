from fastapi import FastAPI

app = FastAPI(title="Scam Shield")


@app.get("/health")
def health():
    return {"status": "ok"}