from pathlib import Path
import pandas as pd

# Rename raw columns → clean, code-friendly names
rename_map = {
    "Type": "type",
    "Air temperature [K]": "air_temp_k",
    "Process temperature [K]": "process_temp_k",
    "Rotational speed [rpm]": "rotational_speed_rpm",
    "Torque [Nm]": "torque_nm",
    "Tool wear [min]": "tool_wear_min",
    "Target": "target",
    "Failure Type": "failure_type",
    "Product ID": "product_id",
    "UDI": "udi",
}


def load_and_clean(csv_path: Path) -> pd.DataFrame:
    """
    Load predictive maintenance dataset and perform data cleaning:
    - Rename columns
    - Remove label inconsistencies
    - Drop identifier columns
    - Convert temperature from Kelvin to Celsius
    - Apply basic sanity checks
    """
    # Load
    df = pd.read_csv(csv_path)

    # Rename columns (only if present)
    df = df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns})

    # --------------------------------------------------
    # 2. Remove label inconsistencies (Target vs Failure Type)
    # --------------------------------------------------
    if {"target", "failure_type"}.issubset(df.columns):
        mismatch_mask = (
            ((df["target"] == 0) & (df["failure_type"] != "No Failure")) |
            ((df["target"] == 1) & (df["failure_type"] == "No Failure"))
        )
        df = df[~mismatch_mask].copy()

    # --------------------------------------------------
    # 3. Drop identifier columns (non-informative)
    # --------------------------------------------------
    df = df.drop(columns=["product_id", "udi"], errors="ignore")

    # --------------------------------------------------
    # 4. Convert temperature: Kelvin → Celsius
    # --------------------------------------------------
    if "air_temp_k" in df.columns:
        df["air_temp_c"] = df["air_temp_k"] - 273.15

    if "process_temp_k" in df.columns:
        df["process_temp_c"] = df["process_temp_k"] - 273.15

    # Drop original Kelvin columns
    df = df.drop(columns=["air_temp_k", "process_temp_k"], errors="ignore")

    # --------------------------------------------------
    # 5. Basic sanity checks (physical constraints)
    # --------------------------------------------------
    df = df[
        (df["rotational_speed_rpm"] > 0) &
        (df["torque_nm"] > 0) &
        (df["tool_wear_min"] >= 0)
    ]

    return df.reset_index(drop=True)
