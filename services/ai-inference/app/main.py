from fastapi import FastAPI
from app.schemas import PredictionInput, PredictionOutput
from app.inference import predict_single

app = FastAPI(title="AI Inference Service")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict", response_model=PredictionOutput)
def predict(data: PredictionInput):
    return predict_single(data.dict())
