from fastapi import FastAPI
from pydantic import BaseModel
from .model_development.inference import predict_single
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI(title="Predictive Maintenance API")

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


class PredictionInput(BaseModel):
    air_temp_c: float
    process_temp_c: float
    rotational_speed_rpm: float
    torque_nm: float
    tool_wear_min: float
    type_level: int

class PredictionOutput(BaseModel):
    prediction: int
    label: str
    failure_probability: float

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/")
def serve_ui():
    return FileResponse(FRONTEND_DIR / "index.html")

@app.get("/health")
def health():
    return {"status": "ok"}

# @app.post("/predict")
# def predict(data: PredictionInput):
#     result = predict_single(data.dict())
#     print("App started successfully")
#     return result

@app.post("/predict", response_model=PredictionOutput)
def predict(data: PredictionInput):
    print("App started successfully")
    return predict_single(data.dict())



