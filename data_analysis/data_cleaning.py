
import pandas as pd
from pathlib import Path

# Locate project folders
BASE_DIR = Path(__file__).resolve().parent.parent

input_file = BASE_DIR / "dataset" / "distribution_equipment_risk_dataset.csv"
output_file = BASE_DIR / "dataset" / "cleaned_distribution_equipment_risk_dataset.csv"

# Load original dataset
df = pd.read_csv(input_file)

# Expected columns from the project SRS
expected_columns = [
    "equipment_id",
    "timestamp",
    "equipment_type",
    "location_lat",
    "location_long",
    "ambient_temperature_C",
    "humidity_percent",
    "wind_speed_mps",
    "precipitation_mm",
    "load_current_A",
    "voltage_kV",
    "smart_meter_gasp_signal",
    "vibration_level_g",
    "insulation_resistance_MOhm",
    "oil_temperature_C",
    "historical_failures_count",
    "time_since_last_failure_days",
    "risk_score",
    "risk_level"
]

# Validate dataset structure
assert list(df.columns) == expected_columns, "Column names or order do not match!"
assert df.shape == (1000, 19), "Unexpected dataset dimensions!"
assert df["equipment_id"].nunique() == 1000, "Check equipment IDs!"
assert df.duplicated().sum() == 0, "Duplicate rows found!"

# Validate target classes
expected_classes = {"Low", "Medium", "High"}
actual_classes = set(df["risk_level"].dropna().unique())

assert actual_classes == expected_classes, "Unexpected risk-level classes!"

# Validate timestamps without changing the original column
timestamps = pd.to_datetime(df["timestamp"], errors="coerce")
assert timestamps.notna().all(), "Invalid timestamps found!"

# Preserve missing values; do not impute or delete rows
assert df["oil_temperature_C"].isna().sum() == 821, \
    "Oil temperature missing-value count has changed!"

# Save validated copy with all original columns
df.to_csv(output_file, index=False)

# Verify saved dataset
cleaned_df = pd.read_csv(output_file)

pd.testing.assert_frame_equal(df, cleaned_df)

print("DATA VALIDATION SUCCESSFUL!")
print("Original shape:", df.shape)
print("Cleaned shape:", cleaned_df.shape)
print("Duplicate rows:", cleaned_df.duplicated().sum())
print("Missing oil temperature values:",
      cleaned_df["oil_temperature_C"].isna().sum())
print("\nRisk-level distribution:")
print(cleaned_df["risk_level"].value_counts())
print("\nSaved file:", output_file)
