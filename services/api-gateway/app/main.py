import os
import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import PredictionInput

# Internal service URL (Docker/K8s DNS)
AI_INFERENCE_URL = os.getenv(
    "AI_INFERENCE_URL",
    "http://ai-inference:8000/predict"
)

app = FastAPI(title="API Gateway")

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # OK for school project
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(data: PredictionInput):
    try:
        response = requests.post(
            AI_INFERENCE_URL,
            json=data.dict(),
            timeout=5
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=503,
            detail="AI inference service unavailable"
        )