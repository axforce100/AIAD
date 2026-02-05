import json
import joblib
from pathlib import Path
from config_loader import load_config
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
)

def main():
    config = load_config()

    # model_output = config["outputs"]["model"]
    metrics_output = config["outputs"]["metrics"]
    model_path = Path(config["outputs"]["model"])
    eval_data_path = Path(config["outputs"]["eval_data"])

    model_bundle = joblib.load(model_path)
    eval_bundle = joblib.load(eval_data_path)

    model = model_bundle["model"]
    X_test = eval_bundle["X_test"]
    y_test = eval_bundle["y_test"]

    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred, zero_division=0),
        "recall": recall_score(y_test, y_pred, zero_division=0),
        "f1_score": f1_score(y_test, y_pred, zero_division=0),
        "roc_auc": roc_auc_score(y_test, y_prob),
        "confusion_matrix": confusion_matrix(y_test, y_pred).tolist(),
        "classification_report": classification_report(
            y_test, y_pred, output_dict=True
        ),
    }

    with open(metrics_output, "w") as f:
        json.dump(metrics, f, indent=4)

    print(f"Metrics saved to: {metrics_output}")


if __name__ == "__main__":
    main()
