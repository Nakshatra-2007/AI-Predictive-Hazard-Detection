# Exploratory Data Analysis (EDA) Report

## Project: Predicting Potential Hazards to Assets from Environmental Anomalies

### 1. Dataset Overview

The dataset used for this project is `distribution_equipment_risk_dataset.csv`.

| Property | Details |
|---|---|
| Total records | 1,000 |
| Total columns | 19 |
| Target variable | `risk_level` |
| Target classes | Low, Medium, High |
| Duplicate rows | 0 |
| Unique equipment IDs | 1,000 |

The dataset contains environmental and operational parameters associated with industrial equipment.

### 2. Dataset Attributes

The dataset contains the following categories of information:

- **Equipment information:** `equipment_id`, `equipment_type`
- **Location information:** `location_lat`, `location_long`
- **Environmental parameters:** `ambient_temperature_C`, `humidity_percent`, `wind_speed_mps`, `precipitation_mm`
- **Operational parameters:** `load_current_A`, `voltage_kV`, `smart_meter_gasp_signal`, `vibration_level_g`, `insulation_resistance_MOhm`, `oil_temperature_C`
- **Historical information:** `historical_failures_count`, `time_since_last_failure_days`
- **Risk information:** `risk_score`, `risk_level`
- **Time information:** `timestamp`

The timestamp column was stored as a string in the original dataset. All timestamps passed the basic datetime validity check.

### 3. Data Types and Missing Values

The dataset contains numerical and categorical attributes.

The missing-value analysis identified:

| Column | Missing values | Missing percentage |
|---|---:|---:|
| `oil_temperature_C` | 821 | 82.1% |
| All other columns | 0 | 0% |

The `oil_temperature_C` column has a significant amount of missing data.

#### Missingness by Equipment Type

| Equipment type | Missing values | Missing percentage |
|---|---:|---:|
| Cable | 198/198 | 100% |
| CircuitBreaker | 209/209 | 100% |
| Relay | 208/208 | 100% |
| Switch | 206/206 | 100% |
| Transformer | 0/179 | 0% |

Oil-temperature values are available only for Transformer records in this dataset.

This is an observed pattern. The reason for the missing values has not yet been independently established.

#### Missingness by Risk Level

| Risk level | Missing values | Missing percentage |
|---|---:|---:|
| High | 102/127 | 80.31% |
| Low | 142/182 | 78.02% |
| Medium | 577/691 | 83.50% |

#### Missingness by Smart Meter Signal

| Signal | Missing values | Missing percentage |
|---|---:|---:|
| 0 | 402/495 | 81.21% |
| 1 | 419/505 | 82.97% |

### 4. Risk-Level Distribution

The target variable is `risk_level`, which contains three classes.

| Risk level | Records | Percentage |
|---|---:|---:|
| Medium | 691 | 69.1% |
| Low | 182 | 18.2% |
| High | 127 | 12.7% |
| **Total** | **1,000** | **100%** |

The dataset has an imbalanced class distribution, with Medium representing the majority class.

Model evaluation should therefore consider metrics such as macro F1-score and recall for the High-risk class, in addition to accuracy.

### 5. Numerical Attribute Analysis

Selected numerical statistics are shown below.

| Attribute | Mean | Minimum | Maximum |
|---|---:|---:|---:|
| Ambient temperature (°C) | 35.02 | 15.06 | 54.97 |
| Humidity (%) | 59.86 | 20.00 | 99.96 |
| Wind speed (m/s) | 7.48 | 0.01 | 14.98 |
| Precipitation (mm) | 9.66 | 0.06 | 19.90 |
| Load current (A) | 227.12 | 50.09 | 399.85 |
| Voltage (kV) | 19.26 | 6.00 | 32.99 |
| Vibration level (g) | 0.75 | 0.05 | 1.50 |
| Insulation resistance (MΩ) | 5.47 | 1.01 | 9.99 |
| Historical failures | 2.58 | 0 | 5 |
| Time since last failure (days) | 252.83 | 0 | 500 |
| Risk score | 0.534 | 0.163 | 0.921 |

For `oil_temperature_C`, the available 179 values have:
- Mean: 67.22 °C
- Median: 67.97 °C
- Minimum: 40.04 °C
- Maximum: 94.76 °C

### 6. Outlier Analysis

An Interquartile Range (IQR)-based check was performed on the numerical attributes.

No potential outliers were identified by this check.

This does not prove that all observations are normal or error-free. No records were deleted based on outlier analysis.

### 7. Correlation Analysis

The correlation heatmap showed the following relationships with `risk_score`:

| Attribute | Correlation with risk_score |
|---|---:|
| Smart meter gas signal | +0.69 |
| Ambient temperature | +0.41 |
| Insulation resistance | -0.36 |
| Vibration level | +0.33 |
| Historical failures count | +0.27 |

These values describe associations with `risk_score`; they should not be interpreted as correlations with the target `risk_level`.

The `risk_score` column must be excluded from the model input features when predicting `risk_level`, to avoid potential target leakage.

### 8. Data Quality Checks

The following basic validation checks were performed:

| Validation | Result |
|---|---|
| Duplicate rows | None found |
| Unique equipment IDs | 1,000 |
| Invalid risk labels | None found |
| Humidity outside 0–100% | None found |
| Negative values in checked non-negative measurement columns | None found |
| Invalid timestamps | None found |

### 9. Important Observations

1. The dataset contains 1,000 records and 19 attributes.
2. The target variable has three classes: Low, Medium and High.
3. Medium is the majority class, accounting for 69.1% of records.
4. Oil temperature has 82.1% missing values.
5. Available oil-temperature readings occur only for Transformers.
6. No duplicate rows or potential IQR outliers were identified.
7. The dataset contains 1,000 unique equipment IDs, with each ID appearing once.
8. The timestamps range from January 1 to February 11, 2024. The dataset has not been established as a verified time-series dataset.

### 10. Preliminary Data Preparation Decisions

- Preserve all original records and columns in the shared validated dataset.
- Preserve missing oil-temperature values rather than replacing them with zero or a manually calculated statistic.
- Investigate and document the missingness pattern before finalizing its treatment.
- Exclude `equipment_id` from predictive features because it is an identifier.
- Exclude `risk_score` from predictive features because of potential target leakage.
- Retain the original three target classes.
- Evaluate class imbalance during model experimentation.
- Finalize the treatment of missing values and the model-ready feature list in coordination with the ML team.
- Fit preprocessing transformations using training data only.

### 11. Conclusion

The exploratory data analysis provided an overview of the dataset structure, missing values, class distribution, numerical attributes, outliers, correlations and basic data quality.

The most important findings are the high percentage of missing oil-temperature values and the imbalance in the target classes.

The dataset has been validated and a separate cleaned copy has been prepared while preserving the original records, columns and missing values. Further preprocessing decisions will be finalized in coordination with the machine learning experiments.