
# Dataset Comparison – AssetGuard AI

## Purpose
Two experimental dataset versions were prepared
to evaluate whether oil_temperature_C contributes
to risk-level prediction.

## Dataset A: With Oil Temperature
- File: dataset_with_oil_temperature.csv
- Rows: 1000
- Columns: 19
- Missing oil_temperature_C values: 821
- Missing values preserved as NaN.
- No manual imputation performed.

## Dataset B: Without Oil Temperature
- File: dataset_without_oil_temperature.csv
- Rows: 1000
- Columns: 18
- oil_temperature_C removed.
- All other columns retained.

## Verification
- Both datasets contain 1000 records.
- Dataset A matches the original dataset.
- Dataset B matches the original except for
  the removal of oil_temperature_C.
- Original dataset remains unchanged.

## Experiments for Member 2
1. Compare model performance using both datasets.
2. Apply imputation inside the training pipeline
   for Dataset A.
3. Test a missingness indicator.
4. Compare class-balancing approaches.
5. Evaluate Logistic Regression, Decision Tree
   and Random Forest.
6. Compare Macro F1-score and High-risk recall.

## Important
No missing values were manually filled.
Final feature selection and preprocessing
decisions will be made after model evaluation.
