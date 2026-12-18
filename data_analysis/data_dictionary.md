# Data Dictionary – AssetGuard AI

**Dataset:** `distribution_equipment_risk_dataset.csv`  
**Total records:** 1,000  
**Total columns:** 19  
**Target variable:** `risk_level`

## 1. Dataset column descriptions

| No. | Column name | Description | Data type | ML role |
|---:|---|---|---|---|
| 1 | `equipment_id` | Unique equipment identifier | String | Identifier – exclude |
| 2 | `timestamp` | Date and time of the recorded reading | Datetime (currently stored as string) | Exclude initially; derived features only if justified |
| 3 | `equipment_type` | Type of industrial equipment | Categorical | Candidate feature |
| 4 | `location_lat` | Latitude information of the equipment location | Float | Candidate feature |
| 5 | `location_long` | Longitude information of the equipment location | Float | Candidate feature |
| 6 | `ambient_temperature_C` | Ambient environmental temperature in degrees Celsius | Float | Candidate feature |
| 7 | `humidity_percent` | Environmental humidity percentage | Float | Candidate feature |
| 8 | `wind_speed_mps` | Wind speed in metres per second | Float | Candidate feature |
| 9 | `precipitation_mm` | Precipitation measurement in millimetres | Float | Candidate feature |
| 10 | `load_current_A` | Electrical load current in amperes | Float | Candidate feature |
| 11 | `voltage_kV` | Electrical voltage in kilovolts | Float | Candidate feature |
| 12 | `smart_meter_gasp_signal` | Smart meter gasping signal | Integer / Binary (0 or 1) | Candidate feature |
| 13 | `vibration_level_g` | Equipment vibration measurement | Float | Candidate feature |
| 14 | `insulation_resistance_MOhm` | Electrical insulation resistance in megaohms | Float | Candidate feature |
| 15 | `oil_temperature_C` | Oil temperature in degrees Celsius | Float | Candidate feature; missing-value treatment under evaluation |
| 16 | `historical_failures_count` | Number of previous equipment failures | Integer | Candidate feature |
| 17 | `time_since_last_failure_days` | Number of days since the previous failure | Numeric | Candidate feature |
| 18 | `risk_score` | Existing risk score in the dataset | Float | Exclude – potential target leakage |
| 19 | `risk_level` | Existing equipment risk category | Categorical | Target variable |

## 2. Target variable

The supervised machine learning target is `risk_level`.

The expected categories are:

- Low
- Medium
- High

The classification models will learn to predict the risk category using the approved input features.

## 3. Important preprocessing considerations

1. `equipment_id` is an identifier and must not be used as a normal predictive feature.
2. `risk_score` must be excluded when predicting `risk_level` because it may cause target leakage.
3. `timestamp` is currently stored as a string. Timestamp-derived features should only be considered if they have a defensible purpose.
4. `oil_temperature_C` contains 821 missing values (82.1%). Its inclusion and missing-value treatment are being evaluated.
5. The final model feature list must be agreed upon after the model experiments.
6. All three classification models must use a consistent approved feature set.
7. Preprocessing transformations must be fitted using training data only.

## 4. Dataset versions prepared for experimentation

| Dataset | Rows | Columns | Description |
|---|---:|---:|---|
| `dataset_with_oil_temperature.csv` | 1,000 | 19 | Retains oil temperature and its original missing values |
| `dataset_without_oil_temperature.csv` | 1,000 | 18 | Removes only the oil temperature column |

The final feature selection will be documented after model evaluation and team agreement.

## 5. Notes

- The original dataset is preserved.
- Missing values have not been manually imputed in either experimental dataset.
- The final preprocessing decisions will be documented separately.
- This data dictionary describes the original dataset and provisional ML roles; candidate features are not yet the final approved feature list.