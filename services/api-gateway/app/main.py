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

DATABASE_SERVICE_URL = os.getenv(
    "DATABASE_SERVICE_URL",
    "http://data-service:8001/records"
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
        ai_response = requests.post(
            AI_INFERENCE_URL,
            json=data.dict(),
            timeout=5
        )
        ai_response.raise_for_status()

        ai_result = ai_response.json()
        print("AI RESULT:", ai_result)

        # Merge input + AI Output 
        record_payload = {
            **data.dict(),
            "prediction": ai_result.get("prediction"),
            "failure_probability": ai_result.get("failure_probability")
        }

        print("PAYLOAD TO DB:", record_payload)
        # Save to Database Service
        db_response = requests.post(
            DATABASE_SERVICE_URL,
            json=record_payload,
            timeout=5
        )
        db_response.raise_for_status()

        return ai_result

    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=503,
            detail="AI inference service unavailable"
        )
    
# @app.post("/predict-csv")
# def predict_csv(file: UploadFile = File(...)):
#     if not file.filename.endswith(".csv"):
#         raise HTTPException(
#             status_code=400,
#             detail="Only CSV files are supported"
#         )

#     try:
#         # Forward file to AI
#         files = {
#             "file": (file.filename, file.file, "text/csv")
#         }

#         ai_response = requests.post(
#             AI_INFERENCE_CSV_URL,
#             files=files,
#             timeout=20
#         )

#         ai_response.raise_for_status()
#         predictions = ai_response.json()

#         # Save each prediction into DB
#         for record in predictions:
#             try:
#                 requests.post(
#                     DATABASE_SERVICE_URL,
#                     json=record,
#                     timeout=5
#                 )
#             except:
#                 print("⚠️ Failed to save one record")

#         # Return predictions to client
#         return predictions



    # except requests.exceptions.RequestException:
    #     raise HTTPException(
    #         status_code=503,
    #         detail="AI inference CSV service unavailable"
    #     )

@app.post("/predict-csv")
def predict_csv(file: UploadFile = File(...)):

    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are supported"
        )

    try:
        # Forward file to AI service
        files = {
            "file": (file.filename, file.file, "text/csv")
        }

        ai_response = requests.post(
            AI_INFERENCE_CSV_URL,
            files=files,
            timeout=20
        )

        ai_response.raise_for_status()
        predictions = ai_response.json()

        # Extract actual list
        records_list = predictions["results"]

        for record in records_list:
            cleaned_record = {
                "machine_id": record["machine_id"],
                "air_temp_c": record["air_temp_c"],
                "process_temp_c": record["process_temp_c"],
                "rotational_speed_rpm": record["rotational_speed_rpm"],
                "torque_nm": record["torque_nm"],
                "tool_wear_min": record["tool_wear_min"],
                "type_level": record["type_level"],
                "prediction": record["prediction"],
                "failure_probability": record["failure_probability"]
            }
        
            db_response = requests.post(
                DATABASE_SERVICE_URL,
                json=cleaned_record,
                timeout=5
            )

            if db_response.status_code != 200:
                print(" DB ERROR:", db_response.text)

        # Return predictions to frontend
        return predictions

    except requests.exceptions.RequestException as e:
        print("CSV ERROR:", str(e))
        raise HTTPException(
            status_code=503,
            detail="AI inference CSV service unavailable"
        )
