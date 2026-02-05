from pydantic import BaseModel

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