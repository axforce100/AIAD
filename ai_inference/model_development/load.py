from pathlib import Path
from .feature_engineering import add_feature_engineering
from .preprocessing import load_and_clean

input_path = Path("data/predictive_maintenance.csv")
output_path = Path("data/cleaned_predictive_maintenance.csv")

# Make sure output directory exists
output_path.parent.mkdir(parents=True, exist_ok=True)

# Run cleaning
df_clean = load_and_clean(input_path)

df_clean = add_feature_engineering(df_clean)

# Save for viewing
df_clean.to_csv(output_path, index=False)