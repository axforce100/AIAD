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


def build_model_input(data: dict) -> pd.DataFrame:
    df = pd.DataFrame([data])

    # Feature engineering (must match training)
    df["temp_diff_c"] = df["process_temp_c"] - df["air_temp_c"]
    df["mechanical_power"] = df["torque_nm"] * df["rotational_speed_rpm"]
    df["torque_speed_ratio"] = df["torque_nm"] / df["rotational_speed_rpm"]

    return df[FEATURE_ORDER]


def predict_single(data: dict) -> dict:
    # 🔥 Lazy-load model here
    bundle = load_model_bundle()
    model = bundle["model"]

    X = build_model_input(data)

    pred = int(model.predict(X)[0])
    proba = float(model.predict_proba(X)[0][1])

    return {
        "prediction": pred,
        "label": "Failure" if pred == 1 else "No Failure",
        "failure_probability": round(proba, 4),
    }
