# Missing Value Analysis

## 1. Dataset Overview
- Total records: 1,000
- Total columns: 19
- Column containing missing values: `oil_temperature_C`
- Missing values: 821
- Missing percentage: 82.1%

## 2. Missingness by Equipment Type

| Equipment Type | Total Records | Missing Values | Missing Percentage |
|---|---:|---:|---:|
| Transformer | 179 | 0 | 0% |
| CircuitBreaker | 209 | 209 | 100% |
| Relay | 208 | 208 | 100% |
| Switch | 206 | 206 | 100% |
| Cable | 198 | 198 | 100% |

All available oil temperature readings belong to Transformers.

## 3. Missingness by Risk Level

| Risk Level | Total Records | Missing Values | Missing Percentage |
|---|---:|---:|---:|
| High | 127 | 102 | 80.31% |
| Low | 182 | 142 | 78.02% |
| Medium | 691 | 577 | 83.50% |

Missingness is high across all three risk categories.

## 4. Missingness by Smart Meter Signal

| Signal | Total Records | Missing Values | Missing Percentage |
|---|---:|---:|---:|
| 0 | 495 | 402 | 81.21% |
| 1 | 505 | 419 | 82.97% |

The missing percentages are similar across both signal groups.

## 5. Missingness by Month

| Month | Total Records | Missing Values | Missing Percentage |
|---|---:|---:|---:|
| January | 744 | 615 | 82.66% |
| February | 256 | 206 | 80.47% |

Missingness remains consistently high across both months.

## 6. Observations and Preprocessing Considerations

- Oil temperature has 82.1% missing values.
- Missingness is completely associated with equipment type in the observed dataset.
- All Transformer records contain oil temperature readings.
- The other four equipment types have no available readings.
- The missingness pattern should be verified against the dataset documentation and source.
- Median imputation across all equipment types is not recommended without further investigation.
- No missing values have been imputed or records deleted during this analysis.

## 7. Pending Decision

The final treatment of `oil_temperature_C` will be decided after verifying the dataset documentation and discussing feature handling with the ML team.