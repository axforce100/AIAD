from pathlib import Path
import joblib
import xgboost as xgb
from sklearn.model_selection import train_test_split

from config_loader import load_config
from preprocessing import load_and_clean
from feature_engineering import add_feature_engineering, target_col


def main():
    config = load_config()

    data_path = config["paths"]["data"]
    model_path = Path(config["outputs"]["model"])
    eval_data_path = Path(config["outputs"]["eval_data"])

    model_path.parent.mkdir(parents=True, exist_ok=True)

    # ---------------------------------
    # Load + preprocess + feature engineer
    # ---------------------------------
    df = load_and_clean(data_path)
    df = add_feature_engineering(df)

    # ---------------------------------
    # Prepare X / y
    # ---------------------------------
    X = df.drop(columns=[target_col, "failure_type"], errors="ignore")
    y = df[target_col]

    # ---------------------------------
    # Train / test split (stratified)
    # ---------------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.3,
        random_state=42,
        stratify=y
    )

    # ---------------------------------
    # Handle class imbalance
    # ---------------------------------
    scale_pos_weight = (y_train == 0).sum() / (y_train == 1).sum()

    # ---------------------------------
    # Train XGBoost model
    # ---------------------------------
    model = xgb.XGBClassifier(
        n_estimators=300,
        max_depth=5,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        objective="binary:logistic",
        eval_metric="logloss",
        scale_pos_weight=scale_pos_weight,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    # ---------------------------------
    # Save model + test set for evaluation
    # ---------------------------------
    joblib.dump(
        {
            "model": model,
            "feature_columns": X_train.columns.tolist()
        },
        model_path
    )

    joblib.dump(
        {
            "X_test": X_test,
            "y_test": y_test
        },
        eval_data_path
    )

    # print(f"XGBoost failure model saved to {model_output}")
    print(f"Model saved to {model_path}")
    print(f"Evaluation data saved to {eval_data_path}")

if __name__ == "__main__":
    main()

