# Data Preprocessing Decisions

## Project: Predicting Potential Hazards to Assets from Environmental Anomalies

### 1. Purpose

This document records the preprocessing decisions for the asset hazard prediction dataset. It distinguishes confirmed data-handling rules from decisions that require machine learning experiments.

### 2. Dataset Information

| Property | Details |
|---|---|
| Dataset | distribution_equipment_risk_dataset.csv |
| Records | 1,000 |
| Attributes | 19 |
| Target variable | risk_level |
| Target classes | Low, Medium, High |

### 3. Target Variable

The target variable is `risk_level`.

The original three classes will be retained:

- Low
- Medium
- High

The target will not be converted into a binary classification problem.

### 4. Columns Excluded from Model Input

The following columns will be retained in the dataset but excluded from predictive model inputs:

| Column | Reason |
|---|---|
| `equipment_id` | Unique equipment identifier, not a predictive measurement. |
| `risk_score` | Excluded to avoid potential target leakage when predicting risk_level. |

The `timestamp` column will also be excluded from the initial model input. Any timestamp-derived features must be justified and agreed upon before inclusion.

### 5. Missing-Value Handling

The `oil_temperature_C` column contains 821 missing values (82.1%).

Observations:
- Oil-temperature readings are available only for Transformers.
- All other equipment types have missing oil-temperature values.
- The reason for this missingness has not yet been independently confirmed.

Current decisions:
- Preserve missing values as NaN in the shared cleaned dataset.
- Do not replace missing values with zero.
- Do not delete rows because of missing oil-temperature values.
- Do not calculate imputation values using the entire dataset.

Pending ML experiments:
- Evaluate median imputation using training data only.
- Test whether a missingness indicator is useful.
- Compare model performance with and without `oil_temperature_C`.
- Use the same stratified train-test split and random seed for comparisons.

The final treatment will be decided based on experimental results and team discussion.

### 6. Class Imbalance

The target distribution is:

| Class | Records | Percentage |
|---|---:|---:|
| Medium | 691 | 69.1% |
| Low | 182 | 18.2% |
| High | 127 | 12.7% |

All three classes will be retained.

Potential techniques for experimentation:
- Class weighting
- Random oversampling
- SMOTE, if appropriate for the feature types and training data

Any resampling technique must be applied only to training data.

### 7. Feature Selection

The initial candidate feature set consists of the original dataset attributes, excluding:

- `equipment_id`
- `risk_score`
- `timestamp`

The remaining candidate features will be evaluated by the ML team.

The final feature list must be consistent across the three classification models.

### 8. Data Splitting and Leakage Prevention

- Use a stratified train-test split to preserve class proportions.
- Use a fixed random seed for reproducibility.
- Fit imputation, scaling and other preprocessing transformations using training data only.
- Apply the fitted transformations to test data.
- Do not use test data when fitting preprocessing transformations or performing resampling.

### 9. Model Evaluation Considerations

Because the target classes are imbalanced, model evaluation should consider:

- Accuracy
- Precision
- Recall
- Macro F1-score
- Confusion matrix
- High-risk class recall

Accuracy alone should not determine the final model.

### 10. Decisions Pending ML Experiments

The following decisions will be finalized after Member 2's experiments:

1. Whether to retain or exclude `oil_temperature_C`.
2. The final missing-value imputation strategy.
3. Whether a missingness indicator is required.
4. Whether class weighting or resampling improves model performance.
5. The final model-ready feature list.
6. The selected preprocessing configuration.

### 11. Finalization

The final preprocessing configuration will be agreed upon by the data preparation and ML team members after comparing experimental results.

All final decisions must be documented to ensure consistent preprocessing during model training and application inference.