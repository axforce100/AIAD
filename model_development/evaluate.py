# import joblib
# from pathlib import Path
# from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score


# def main():
#     project_root = Path(__file__).resolve().parents[1]
#     model_path = project_root / "model_output" / "best_model.joblib"

#     bundle = joblib.load(model_path)

#     model = bundle["model"]
#     X_test = bundle["X_test"]
#     y_test = bundle["y_test"]

#     y_pred = model.predict(X_test)
#     y_prob = model.predict_proba(X_test)[:, 1]

#     print("=== Classification Report ===")
#     print(classification_report(y_test, y_pred, digits=4))

#     print("=== Confusion Matrix ===")
#     print(confusion_matrix(y_test, y_pred))

#     print(f"ROC-AUC: {roc_auc_score(y_test, y_prob):.4f}")


# if __name__ == "__main__":
#     main()

import json
import joblib
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
)

from config_loader import load_config


def main():
    config = load_config()

    model_output = config["outputs"]["model"]
    metrics_output = config["outputs"]["metrics"]

    bundle = joblib.load(model_output)

    model = bundle["model"]
    X_test = bundle["X_test"]
    y_test = bundle["y_test"]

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
