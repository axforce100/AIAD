import pandas as pd
from app.model_loader import load_model_bundle

# Order MUST match training
FEATURE_ORDER = [
    "rotational_speed_rpm",
    "torque_nm",
    "tool_wear_min",
    "air_temp_c",
    "process_temp_c",
    "temp_diff_c",
    "mechanical_power",
    "torque_speed_ratio",
    "type_level",
]

<<<<<<< HEAD
=======
TYPE_LEVEL_MAP = {
    "low": 0,
    "medium": 1,
    "high": 2
}

>>>>>>> upstream/jx_test

def build_model_input(data: dict) -> pd.DataFrame:
    df = pd.DataFrame([data])

    # Feature engineering (must match training)
    df["temp_diff_c"] = df["process_temp_c"] - df["air_temp_c"]
    df["mechanical_power"] = df["torque_nm"] * df["rotational_speed_rpm"]
    df["torque_speed_ratio"] = df["torque_nm"] / df["rotational_speed_rpm"]

    return df[FEATURE_ORDER]


def predict_single(data: dict) -> dict:
<<<<<<< HEAD
    # 🔥 Lazy-load model here
    bundle = load_model_bundle()
    model = bundle["model"]

    X = build_model_input(data)

    pred = int(model.predict(X)[0])
    proba = float(model.predict_proba(X)[0][1])

    return {
=======
     # Extract machine_id (metadata)
    machine_id = data.pop("machine_id")

    type_val = data["type_level"]

    if isinstance(type_val, str):
        type_key = type_val.lower()
        if type_key not in TYPE_LEVEL_MAP:
            raise ValueError("type_level must be 0, 1, 2 or Low/Medium/High")
        data["type_level"] = TYPE_LEVEL_MAP[type_key]

    # Lazy-load model here
    bundle = load_model_bundle()
    model = bundle["model"]

    # Build model input (ONLY features)
    X = build_model_input(data)

    X_np = X.to_numpy()

    # Predict
    pred = int(model.predict(X_np)[0])
    proba = float(model.predict_proba(X_np)[0][1])
    print("Prediction:", pred)
    print("Probability:", proba)

    return {
        "machine_id": machine_id,
        "type_level": data["type_level"],  # numeric, consistent
>>>>>>> upstream/jx_test
        "prediction": pred,
        "label": "Failure" if pred == 1 else "No Failure",
        "failure_probability": round(proba, 4),
    }
