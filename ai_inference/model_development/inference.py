import joblib
import pandas as pd
from .config_loader import load_config
from .feature_engineering import add_feature_engineering

feature_order = [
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


def load_model():
    config = load_config()
    bundle = joblib.load(config["outputs"]["model"])
    return bundle


def build_model_input(data: dict) -> pd.DataFrame:
    df = pd.DataFrame([data])

    # Feature engineering (MUST match training)
    df["temp_diff_c"] = df["process_temp_c"] - df["air_temp_c"]
    df["mechanical_power"] = df["torque_nm"] * df["rotational_speed_rpm"]
    df["torque_speed_ratio"] = df["torque_nm"] / df["rotational_speed_rpm"]

    return df[feature_order]

def predict_single(data: dict):
    bundle = load_model()
    model = bundle["model"]

    # Build model input
    X = build_model_input(data)

    # Predict class (0 or 1)
    pred = model.predict(X)[0]

    # Predict probability of failure (class = 1)
    proba = model.predict_proba(X)[0][1]

    # Human-readable label
    label = "Failure" if pred == 1 else "No Failure"

    return {
        "prediction": int(pred),
        "label": label,
        "failure_probability": round(float(proba), 4)
    }


# def predict_single(input_dict: dict) -> dict:
#     bundle = load_model()
#     model = bundle["model"]
#     feature_columns = bundle["feature_columns"]

#     df = pd.DataFrame([input_dict])
#     df = add_feature_engineering(df)

#     X = df[feature_columns]
#     prob = model.predict_proba(X)[0, 1]
#     pred = int(prob >= 0.5)

#     return {
#         "prediction": pred,
#         "failure_probability": float(prob)
#     }
