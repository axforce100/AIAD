import os
import requests
from fastapi import FastAPI, HTTPException, UploadFile, File, Request
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import PredictionInput
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

# Internal service URL (Docker/K8s DNS)
AI_INFERENCE_URL = os.getenv(
    "AI_INFERENCE_URL",
    "http://ai-inference:8000/predict"
)

AI_INFERENCE_CSV_URL = os.getenv(
    "AI_INFERENCE_CSV_URL",
    "http://ai-inference:8000/predict-csv"
)


app = FastAPI(title="API Gateway")

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    print("❌ VALIDATION ERROR:", exc.errors())
    return JSONResponse(
        status_code=422,
        content={"detail": exc.errors()},
    )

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
    
@app.post("/predict-csv")
def predict_csv(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are supported"
        )

    try:
        files = {
            "file": (file.filename, file.file, "text/csv")
        }

        response = requests.post(
            AI_INFERENCE_CSV_URL,
            files=files,
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=503,
            detail="AI inference CSV service unavailable"
        )