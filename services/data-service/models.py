from sqlalchemy import Column, Integer, Float, String, DateTime
from sqlalchemy.sql import func
from database import Base

class PredictionRecord(Base):
    __tablename__ = "prediction_records"

    id = Column(Integer, primary_key = True, index = True)

    machine_id = Column(String(100), nullable = False)
    air_temp_c = Column(Float, nullable = False)
    process_temp_c = Column(Float, nullable = False)
    rotational_speed_rpm = Column(Float, nullable = False)
    torque_nm = Column(Float, nullable = False)
    tool_wear_min = Column(Float, nullable = False)
    type_level = Column(Integer, nullable = False)

    prediction = Column(Integer, nullable = True)
    failure_probability = Column(Float, nullable = True)

    created_at = Column(DateTime(timezone = True), server_default = func.now())