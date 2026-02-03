from pathlib import Path

from preprocessing import load_and_clean
from feature_engineering import add_feature_engineering


def main():
    project_root = Path(__file__).resolve().parents[1]
    csv_path = project_root / "data" / "predictive_maintenance.csv"

    # Apply EXACT same steps as training
    df = load_and_clean(csv_path)
    df = add_feature_engineering(df)

    # -----------------------------
    # Basic checks
    # -----------------------------
    print("\n=== Dataset shape ===")
    print(df.shape)

    print("\n=== Columns ===")
    print(df.columns.tolist())

    print("\n=== First 5 rows ===")
    print(df.head())

    print("\n=== Target distribution ===")
    print(df["target"].value_counts())
    print(df["target"].value_counts(normalize=True) * 100)

    print("\n=== Missing values ===")
    print(df.isna().sum())

    print("\n=== Data types ===")
    print(df.dtypes)

    print("\n=== Numeric feature summary ===")
    print(df.describe())

    # -----------------------------
    # Optional sanity checks
    # -----------------------------
    print("\n=== Unique type values ===")
    print(df["type_level"].unique())

    print("\n=== Failure types (metadata only) ===")
    if "failure_type" in df.columns:
        print(df["failure_type"].value_counts())


if __name__ == "__main__":
    main()