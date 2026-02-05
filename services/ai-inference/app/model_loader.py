import joblib
import os
from pathlib import Path

# Default path inside container
MODEL_PATH = Path(os.getenv("MODEL_PATH", "/models/best_model.joblib"))


_bundle = None

def load_model_bundle():
    """
    Lazy-load trained model bundle.

    Expected bundle format:
    {
        "model": trained_model,
        "feature_columns": [...]
    }
    """
    global _bundle
    print("DEBUG MODEL_PATH =", MODEL_PATH)

    # Load only once, on first request
    if _bundle is None:
        if not MODEL_PATH.exists():
            raise RuntimeError(
                f"Model file not found at {MODEL_PATH}. "
                "Model training may not have completed yet."
            )

        _bundle = joblib.load(MODEL_PATH)

    return _bundle

