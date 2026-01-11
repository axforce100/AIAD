import joblib
import pandas as pd
from .config_loader import load_config
from .feature_engineering import add_feature_engineering


def load_model():
    config = load_config()
    bundle = joblib.load(config["outputs"]["model"])
    return bundle


def predict_single(input_dict: dict) -> dict:
    bundle = load_model()
    model = bundle["model"]
    feature_columns = bundle["feature_columns"]

    df = pd.DataFrame([input_dict])
    df = add_feature_engineering(df)

    X = df[feature_columns]
    prob = model.predict_proba(X)[0, 1]
    pred = int(prob >= 0.5)

    return {
        "prediction": pred,
        "failure_probability": float(prob)
    }
