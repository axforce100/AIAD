from pydantic import BaseModel, Field
from typing import Union

class PredictionInput(BaseModel):
    machine_id: str = Field(example="M-001")
    air_temp_c: float
    process_temp_c: float
    rotational_speed_rpm: float
    torque_nm: float
    tool_wear_min: float
    type_level: int