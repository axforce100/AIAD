from fastapi import FastAPI
from pydantic import BaseModel
from model_development.inference import predict_single

app = FastAPI(title="Predictive Maintenance API")


class PredictionInput(BaseModel):
    air_temp_c: float
    process_temp_c: float
    rotational_speed_rpm: float
    torque_nm: float
    tool_wear_min: float
    type_level: int


@app.post("/predict")
def predict(data: PredictionInput):
    result = predict_single(data.dict())
    print("App started successfully")
    return result
