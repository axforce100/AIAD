from fastapi import FastAPI, UploadFile, File, HTTPException
from app.schemas import PredictionInput, PredictionOutput
from app.inference import predict_single
import pandas as pd

app = FastAPI(title="AI Inference Service")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict", response_model=PredictionOutput)
def predict(data: PredictionInput):
    return predict_single(data.dict())

# CSV batch prediction endpoint
@app.post("/predict-csv")
async def predict_csv(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are supported")

    df = pd.read_csv(file.file)

    results = []

    for _, row in df.iterrows():
        result = predict_single(row.to_dict())
        results.append(result)

    return {
        "source": "csv_upload",
        "total_records": len(results),
        "results": results
    }