from pydantic import BaseModel
from typing import Optional

class PredictionCreate(BaseModel):
    machine_id: str
    air_temp_c: float
    process_temp_c: float
    rotational_speed_rpm: float
    torque_nm: float
    tool_wear_min: float
    type_level: int
    prediction: Optional[int] = None
    failure_probability: Optional[float] = None 

class PredictionOut(PredictionCreate):
    id: int

    class Config:
        from_attributes = True