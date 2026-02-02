import pandas as pd
import numpy as np

base_columns = [
    "air_temp_c",
    "process_temp_c",
    "rotational_speed_rpm",
    "torque_nm",
    "tool_wear_min",
    "type",
]

target_col = "target"


def add_feature_engineering(df: pd.DataFrame) -> pd.DataFrame:
    """
    Feature engineering aligned with preprocessing.
    Removed:
    - wear-based threshold features
    - interaction features
    """

    df = df.copy()

    # --------------------------------------------------
    # 1. Temperature-based features
    # --------------------------------------------------
    df["temp_diff_c"] = df["process_temp_c"] - df["air_temp_c"]

    # --------------------------------------------------
    # 2. Mechanical load features
    # --------------------------------------------------
    df["mechanical_power"] = (
        df["rotational_speed_rpm"] * df["torque_nm"]
    )

    df["torque_speed_ratio"] = (
        df["torque_nm"] / df["rotational_speed_rpm"].replace(0, np.nan)
    )

    # --------------------------------------------------
    # 3. Encode product type (ordinal)
    # --------------------------------------------------
    type_map = {"L": 0, "M": 1, "H": 2}
    df["type_level"] = df["type"].map(type_map)
    df = df.drop(columns=["type"])

    return df
