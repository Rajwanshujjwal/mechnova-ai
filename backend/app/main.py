import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Engineering core (D:\MECHNOVA-AI\engineering) ko import karne ke liye
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "engineering"))

from app.api.shaft import router as shaft_router
from app.api.materials import router as materials_router
from app.api.report import router as report_router

app = FastAPI(title="MECHNOVA AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(shaft_router)
app.include_router(materials_router)
app.include_router(report_router)


@app.get("/")
def root():
    return {
        "project": "MECHNOVA AI",
        "status": "running",
        "message": "Intelligent Engineering. Faster Innovation.",
    }


@app.get("/health")
def health():
    return {"health": "ok"}