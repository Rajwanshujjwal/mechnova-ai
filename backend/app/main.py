from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="MECHNOVA AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "project": "MECHNOVA AI",
        "status": "running",
        "message": "Intelligent Engineering. Faster Innovation."
    }


@app.get("/health")
def health():
    return {"health": "ok"}
