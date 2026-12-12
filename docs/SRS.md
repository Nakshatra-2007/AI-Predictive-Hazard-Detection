# SOFTWARE REQUIREMENTS SPECIFICATION (SRS)

# Predicting Potential Hazards to Assets from Environmental Anomalies

**Project Type:** AI & Machine Learning-Based Full-Stack Application  
**Project Category:** Artificial Intelligence, Machine Learning, Predictive Risk Assessment  
**Team Size:** 3 Members  
**Initial Development Scope:** Capstone Prototype  
**Target Platform:** Web Application  
**Version:** 1.0

---

# TABLE OF CONTENTS

1. Project Overview
2. Problem Statement
3. Aim and Objectives
4. Scope of the Project
5. Existing System and Proposed System
6. Technology Stack
7. System Architecture
8. Project Structure
9. Dependencies and Configuration
10. Dataset Specifications
11. Data Analysis and Preprocessing
12. Database Configuration
13. Entity Models
14. Machine Learning Model Specifications
15. Model Training and Evaluation
16. Anomaly Detection Module
17. Sensor Data Quality Assessment
18. Explainable Prediction Module
19. Preventive Maintenance Recommendation Module
20. Backend Architecture and Service Layer
21. API Endpoints
22. Frontend Component Specifications
23. System Workflow
24. Team Responsibilities
25. GitHub Collaboration and Development Rules
26. Testing and Validation
27. Security and Error Handling
28. System Requirements
29. Project Limitations
30. Future Enhancements
31. Final Acceptance Criteria

---

# 1. PROJECT OVERVIEW

The project **Predicting Potential Hazards to Assets from Environmental Anomalies** is an AI and Machine Learning-based web application designed to analyse environmental and operational parameters associated with industrial assets.

Industrial assets such as electrical distribution equipment may be exposed to changing environmental conditions and operational stress. Unusual variations in these parameters may indicate abnormal operating conditions and potential risk.

The proposed system analyses the available asset data and uses Machine Learning techniques to classify asset risk levels, identify unusual patterns, assess input data quality, and provide understandable information about the prediction.

The application provides a centralized web dashboard where users can enter asset readings, view risk predictions, examine anomaly indicators, compare Machine Learning models, and access previous prediction records.

The system uses three supervised Machine Learning algorithms for risk classification:

- Logistic Regression
- Decision Tree
- Random Forest

The models are trained and evaluated using the same approved dataset and preprocessing methodology. The best-performing model is selected based on evaluation metrics rather than assuming a particular algorithm will perform best.

An Isolation Forest-based module is used separately for anomaly detection.

The system is developed as a software-based prototype. It does not require physical sensor installation, hardware integration, or industrial site visits.

## 1.1 Primary System Users

- **System Administrator / Project Team:** Manages the application, dataset, model files, and database.
- **Industrial Asset Analyst:** Enters asset readings and examines predicted risk levels.
- **Maintenance Personnel:** Reviews risk indicators and preventive maintenance suggestions.
- **Decision-Making Personnel:** Uses the dashboard to understand asset risk distribution and identify assets requiring attention.

These are intended user roles for the prototype. Separate login accounts and role-based authentication are not mandatory in the initial version.

---

# 2. PROBLEM STATEMENT

Industrial assets operate under different environmental and operational conditions. Changes in temperature, humidity, wind speed, precipitation, vibration, electrical load, voltage, and other parameters may indicate abnormal conditions.

When these parameters are not properly analysed, unusual patterns and potentially risky operating conditions may remain unnoticed.

Manual monitoring of multiple parameters can make it difficult to identify abnormal combinations and prioritize assets for further inspection.

Therefore, a system is required to analyse available environmental and operational data, identify unusual patterns, estimate asset risk levels, and provide understandable insights that can support preventive maintenance decisions.

The proposed system addresses this problem through Machine Learning-based risk classification, anomaly detection, sensor data quality assessment, and a centralized web dashboard.

---

# 3. AIM AND OBJECTIVES

## 3.1 Aim

To develop a Machine Learning-based web application that analyses environmental and operational anomalies associated with industrial assets and provides risk classification, anomaly indicators, and preventive maintenance insights.

## 3.2 Objectives

1. Analyse the available industrial asset dataset.
2. Identify missing values, duplicates, invalid values, and data inconsistencies.
3. Perform suitable data preprocessing and feature selection.
4. Train three Machine Learning classification algorithms.
5. Compare model performance using accuracy, precision, recall, F1-score, and confusion matrix.
6. Select the most suitable model for risk-level prediction.
7. Implement an independent anomaly detection module.
8. Assess the quality and completeness of incoming asset readings.
9. Explain the factors contributing to the predicted risk level.
10. Generate rule-based preventive maintenance suggestions.
11. Develop a React-based interactive dashboard.
12. Store prediction records and retrieve historical results using MySQL.

---

# 4. SCOPE OF THE PROJECT

## 4.1 Included Features

The following functionalities are included in the approved initial project scope:

1. Dataset analysis and preprocessing.
2. SQL database design and integration.
3. Training and comparison of three Machine Learning models.
4. Risk-level prediction.
5. Anomaly detection using Isolation Forest.
6. Sensor data quality assessment.
7. Explainable prediction results.
8. Preventive maintenance recommendations.
9. React-based dashboard.
10. Flask backend API.
11. Prediction history and database storage.
12. Model comparison dashboard.

## 4.2 Excluded Features

The following features are outside the initial project scope:

- Physical IoT sensor installation.
- Hardware development or sensor purchasing.
- Real-time industrial equipment integration.
- Mandatory industrial site visits.
- Mobile application development.
- Deep Learning-based prediction.
- LLM chatbot integration.
- Automatic control of industrial equipment.
- Automatic maintenance scheduling.
- Unsupported hazard-type classification.
- Guaranteed prediction of the exact future failure time.

## 4.3 Important Prediction Definition

The initial system predicts a risk category based on the available input parameters and the dataset's existing risk labels.

It does not claim to predict the exact date or time of a future equipment failure.

An anomaly flag indicates an unusual pattern according to the anomaly detection model. It does not independently prove that an asset is damaged or will fail.

---

# 5. EXISTING SYSTEM AND PROPOSED SYSTEM

## 5.1 Existing System

Traditional monitoring approaches may depend on manual observation, individual parameter thresholds, or separate monitoring tools.

Such approaches may have limitations when several environmental and operational parameters must be analysed together.

## 5.2 Proposed System

The proposed application integrates:

- Dataset-based Machine Learning risk classification.
- Independent anomaly detection.
- Data quality assessment.
- Explainable prediction results.
- Preventive maintenance suggestions.
- Centralized prediction history.
- Interactive dashboard visualization.

## 5.3 Key Functional Difference

The application is not simply a data-entry or asset-monitoring dashboard.

It combines multiple analytical components to help users understand:

1. What risk category has been predicted?
2. Does the input contain unusual patterns?
3. Is the input data sufficiently complete and valid?
4. Which input factors contributed to the prediction?
5. What preventive action may be worth considering?

---

# 6. TECHNOLOGY STACK

The following technologies are selected for the initial implementation.

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Storage | Joblib |
| Frontend | React.js |
| Frontend Build Tool | Vite |
| Styling | CSS |
| Charts | Chart.js |
| Backend | Flask |
| Database | MySQL |
| Database Integration | SQLAlchemy |
| Development Environment | Visual Studio Code |
| Version Control | Git and GitHub |

The team must use these technologies consistently unless a change is discussed and approved by all members.

## 6.1 Python

Python is used for dataset analysis, preprocessing, model training, evaluation, anomaly detection, and prediction logic.

## 6.2 Pandas and NumPy

Pandas and NumPy are used for:

- Reading CSV datasets.
- Analysing dataset structure.
- Handling missing values.
- Data transformation.
- Feature preparation.
- Numerical operations.

## 6.3 Scikit-learn

Scikit-learn is used to implement classification algorithms, preprocessing pipelines, evaluation metrics, and anomaly detection.

## 6.4 React.js and Vite

React.js is used to create the interactive user interface. Vite is used as the frontend development and build tool.

## 6.5 Flask

Flask provides REST API endpoints and connects the frontend with Machine Learning services and database operations.

## 6.6 MySQL and SQLAlchemy

MySQL stores prediction records and relevant application data. SQLAlchemy manages database interaction through Python.

---

# 7. SYSTEM ARCHITECTURE

The application follows a modular three-layer architecture.

## 7.1 Presentation Layer

**Technology:** React.js, Vite, CSS, Chart.js

Responsibilities:

- Display dashboard information.
- Collect asset input parameters.
- Display predicted risk.
- Show anomaly and data quality results.
- Display model comparison metrics.
- Display prediction history.

## 7.2 Application and Machine Learning Layer

**Technology:** Flask, Python, Scikit-learn

Responsibilities:

- Receive frontend requests.
- Validate input data.
- Apply preprocessing.
- Load the selected trained model.
- Generate risk predictions.
- Execute anomaly detection.
- Calculate data quality.
- Generate explanations and recommendations.
- Return structured responses.

## 7.3 Database Layer

**Technology:** MySQL, SQLAlchemy

Responsibilities:

- Store prediction records.
- Store asset identifiers and timestamps.
- Maintain prediction history.
- Retrieve previous results.
- Support dashboard statistics.

## 7.4 Overall Architecture

React Frontend  
↓  
Flask REST API  
↓  
Input Validation and Preprocessing  
↓  
├── Selected ML Classification Model  
├── Isolation Forest Anomaly Detector  
├── Sensor Data Quality Module  
├── Explainability Module  
└── Recommendation Module  
↓  
MySQL Database  
↓  
Response returned to React Dashboard

---

# 8. PROJECT STRUCTURE

The GitHub repository must follow a common structure so that all three members can work independently without creating incompatible files.

```text
AI-Predictive-Hazard-Detection/
│
├── README.md
├── PROJECT_CONTEXT.md
├── requirements.txt
├── .gitignore
│
├── dataset/
│   └── README.md
│
├── data_analysis/
│   ├── eda.ipynb
│   ├── preprocessing.py
│   └── data_dictionary.md
│
├── database/
│   ├── db_config.py
│   ├── models.py
│   ├── schema.sql
│   └── db_operations.py
│
├── ml/
│   ├── train_models.py
│   ├── evaluate_models.py
│   ├── predict.py
│   ├── anomaly_detection.py
│   ├── data_quality.py
│   ├── explainability.py
│   ├── recommendations.py
│   │
│   └── saved_models/
│       └── README.md
│
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── routes/
│   │   ├── prediction_routes.py
│   │   ├── model_routes.py
│   │   └── history_routes.py
│   │
│   └── services/
│       ├── prediction_service.py
│       ├── model_service.py
│       └── history_service.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── charts/
│   │   ├── styles/
│   │   └── App.jsx
│   │
│   └── package.json
│
├── docs/
│   ├── SRS.md
│   ├── API_CONTRACT.md
│   ├── MODEL_COMPARISON.md
│   └── TEAM_DECISIONS.md
│
└── tests/
    ├── test_prediction.py
    ├── test_api.py
    └── test_data_quality.py
```

Files may be adjusted during development, but the responsibilities of each module must remain consistent.

---

# 9. DEPENDENCIES AND CONFIGURATION

## 9.1 Python Dependencies

The Python environment must include the following packages:

- pandas
- numpy
- scikit-learn
- matplotlib
- seaborn
- flask
- flask-cors
- sqlalchemy
- pymysql
- joblib

Additional packages may be included when required by the implementation.

## 9.2 Frontend Dependencies

The frontend must include:

- React
- React DOM
- Vite
- Chart.js
- React Chart.js 2
- Axios or Fetch API for backend communication

## 9.3 Configuration Requirements

1. The backend must read database connection details from environment variables.
2. Database passwords must not be committed to GitHub.
3. The frontend must use a configurable backend API base URL.
4. Model file paths must be configured centrally.
5. Python dependencies must be documented in requirements.txt.
6. Frontend dependencies must be maintained in package.json.

## 9.4 Environment Variables

Example configuration:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=hazard_prediction
DB_USER=root
DB_PASSWORD=your_password

FLASK_PORT=5000
```

The actual password must remain private and must never be included in committed source files.

---

# 10. DATASET SPECIFICATIONS

## 10.1 Dataset Description

The initial dataset used for development is:

`distribution_equipment_risk_dataset.csv`

The currently analysed dataset contains:

- 1,000 records.
- 19 columns.
- Environmental and operational parameters.
- Asset information.
- Existing risk score and risk-level labels.

The dataset source, licence, and real-versus-synthetic provenance must be verified and documented before final project claims are made.

## 10.2 Dataset Columns

| Column | Description |
|---|---|
| equipment_id | Unique equipment identifier |
| timestamp | Reading timestamp |
| equipment_type | Type of equipment |
| location_lat | Latitude information |
| location_long | Longitude information |
| ambient_temperature_C | Ambient temperature |
| humidity_percent | Humidity percentage |
| wind_speed_mps | Wind speed |
| precipitation_mm | Precipitation measurement |
| load_current_A | Electrical load current |
| voltage_kV | Voltage measurement |
| smart_meter_gasp_signal | Smart meter gasping signal |
| vibration_level_g | Vibration measurement |
| insulation_resistance_MOhm | Insulation resistance |
| oil_temperature_C | Oil temperature |
| historical_failures_count | Previous failure count |
| time_since_last_failure_days | Days since the previous failure |
| risk_score | Existing risk score |
| risk_level | Existing risk category |

## 10.3 Target Variable

The initial supervised classification target is:

`risk_level`

Expected classes:

- Low
- Medium
- High

The model learns to classify the risk category from the approved input features.

## 10.4 Important Dataset Restrictions

1. `risk_score` must not be used as an input feature when predicting `risk_level`, because it may directly determine the target label and cause target leakage.
2. `equipment_id` is an identifier and must not be treated as a normal predictive feature.
3. The dataset contains 821 missing values in `oil_temperature_C`. Member 1 must investigate the missingness before deciding how to handle this column.
4. Each equipment identifier currently appears only once. The dataset must not be treated as a verified time-series dataset.
5. Verified anomaly labels are not available in the current dataset.
6. Hazard-type labels and future-failure labels must not be fabricated.
7. No artificial rows or fabricated source columns may be added to increase the dataset size.

## 10.5 Dataset Extension Policy

Additional datasets may be considered only when their:

- Source is identifiable.
- Licence permits the intended use.
- Column definitions are understood.
- Units are compatible.
- Target labels are meaningful.
- Features can be mapped without introducing unsupported assumptions.

Any simulated data used for a live dashboard demonstration must be clearly identified as simulated.

---

# 11. DATA ANALYSIS AND PREPROCESSING

**Responsible Member: Member 1**

## 11.1 Exploratory Data Analysis

The dataset must be analysed before model training.

Required analysis:

1. Dataset dimensions.
2. Column names and data types.
3. Missing-value count and percentage.
4. Duplicate record identification.
5. Target class distribution.
6. Numerical feature distribution.
7. Outlier inspection.
8. Correlation analysis where appropriate.
9. Identification of invalid or inconsistent values.

## 11.2 Missing-Value Handling

Missing values must be investigated before applying any imputation technique.

Possible approaches include:

- Median imputation for suitable numerical features.
- Most-frequent imputation for suitable categorical features.
- Exclusion of a feature when its missingness makes it unsuitable.
- Retaining a missingness indicator when justified.

The final decision must be documented.

## 11.3 Duplicate Handling

Duplicate records must be identified and examined.

Only confirmed duplicate records should be removed. Similar readings must not automatically be treated as duplicates.

## 11.4 Outlier Analysis

Outliers must be examined using appropriate statistical and visualization techniques.

An unusual value must not automatically be deleted because it may represent a meaningful abnormal operating condition.

## 11.5 Feature Selection

The final feature list must be agreed upon after dataset analysis.

The feature list must:

- Exclude identifiers that do not provide valid predictive information.
- Exclude risk_score when risk_level is the target.
- Exclude unsupported labels.
- Use consistent units and data types.
- Be identical across the three classifier experiments.

Timestamp-derived features may be considered only when they have a defensible purpose.

## 11.6 Preprocessing Pipeline

The preprocessing implementation must:

1. Separate input features and target labels.
2. Split the dataset into training and testing sets.
3. Apply suitable numerical and categorical transformations.
4. Fit transformations using training data only.
5. Apply the fitted transformations to testing data.
6. Avoid target leakage.
7. Preserve reproducibility through a fixed random seed.

The preprocessing steps must be integrated with the model using a Scikit-learn Pipeline or equivalent controlled implementation.

## 11.7 Deliverables

Member 1 must provide:

- EDA notebook.
- Data dictionary.
- Missing-value analysis.
- Data cleaning script.
- Cleaned dataset.
- Final model-ready feature list.
- Preprocessing decisions.
- SQL database schema and setup scripts.

---

# 12. DATABASE CONFIGURATION

## 12.1 Database

**Database Name:** `hazard_prediction`

**Database:** MySQL

**ORM / Database Access:** SQLAlchemy

The database must store application prediction records and related metadata.

The original CSV dataset and the prediction-history database must be treated as separate data sources.

## 12.2 Proposed Database Tables

The initial database design contains the following tables.

### A. assets

Purpose: Stores asset identification information associated with prediction records.

Proposed fields:

- id
- equipment_id
- equipment_type
- location_lat
- location_long
- created_at

The exact asset-management requirements must be confirmed before implementing additional CRUD operations.

### B. predictions

Purpose: Stores individual prediction results.

Proposed fields:

- id
- asset_id
- predicted_risk
- anomaly_status
- data_quality_score
- model_name
- created_at

### C. prediction_inputs

Purpose: Stores the input readings associated with a prediction, so previous predictions can be understood and reviewed.

Proposed fields:

- id
- prediction_id
- input_data

The input_data field may use JSON storage where supported by the selected MySQL version.

### D. recommendations

Purpose: Stores the suggestions generated for a prediction.

Proposed fields:

- id
- prediction_id
- recommendation_text
- created_at

### E. model_evaluations

Purpose: Stores the evaluation information for the three trained models.

Proposed fields:

- id
- model_name
- accuracy
- precision_macro
- recall_macro
- f1_macro
- evaluation_date
- is_selected

The actual database schema may be adjusted after implementation planning. It must not store fabricated model metrics.

## 12.3 Database Relationships

- One asset may have multiple prediction records.
- One prediction may have one associated input record.
- One prediction may have multiple recommendations.
- Model evaluation records are maintained separately from individual predictions.

## 12.4 Database Operations

The backend must support:

- Creating prediction records.
- Retrieving individual prediction details.
- Retrieving prediction history.
- Retrieving dashboard statistics.
- Retrieving model comparison results.

Prediction history must not be deleted automatically when a new prediction is generated.

---

# 13. ENTITY MODELS

The following logical entities are proposed for SQLAlchemy implementation.

## 13.1 Asset Entity

Fields:

- id: Integer, Primary Key
- equipment_id: String
- equipment_type: String
- location_lat: Float, nullable
- location_long: Float, nullable
- created_at: DateTime

Purpose: Identifies the asset associated with the prediction.

## 13.2 Prediction Entity

Fields:

- id: Integer, Primary Key
- asset_id: Foreign Key
- predicted_risk: String
- anomaly_status: String
- data_quality_score: Float
- model_name: String
- created_at: DateTime

Purpose: Stores the analytical result.

## 13.3 Prediction Input Entity

Fields:

- id: Integer, Primary Key
- prediction_id: Foreign Key
- input_data: JSON or suitable serialized representation

Purpose: Preserves the input values used for a particular prediction.

## 13.4 Recommendation Entity

Fields:

- id: Integer, Primary Key
- prediction_id: Foreign Key
- recommendation_text: Text
- created_at: DateTime

Purpose: Stores recommendations associated with the prediction.

## 13.5 Model Evaluation Entity

Fields:

- id: Integer, Primary Key
- model_name: String
- accuracy: Float
- precision_macro: Float
- recall_macro: Float
- f1_macro: Float
- evaluation_date: DateTime
- is_selected: Boolean

Purpose: Stores the measured model comparison results.

---

# 14. MACHINE LEARNING MODEL SPECIFICATIONS

**Responsible Member: Member 2**

The project must train and compare three supervised Machine Learning classification algorithms.

## 14.1 Logistic Regression

Purpose: Establishes a baseline classification model.

Requirements:

- Supports multi-class classification.
- Uses the approved preprocessing pipeline.
- Predicts Low, Medium, or High risk.
- Uses suitable configuration for convergence and class handling.

## 14.2 Decision Tree Classifier

Purpose: Provides a tree-based classification approach.

Requirements:

- Learns decision rules from the training dataset.
- Supports multi-class classification.
- Uses controlled model complexity to reduce overfitting.
- Uses the same approved training and testing split.

## 14.3 Random Forest Classifier

Purpose: Provides an ensemble-based classification approach.

Requirements:

- Uses multiple decision trees.
- Combines tree predictions.
- Supports multi-class classification.
- Uses suitable hyperparameters and reproducible configuration.

## 14.4 Model Comparison Rules

All three algorithms must:

1. Use the same approved dataset.
2. Use the same target variable.
3. Use the same approved input features.
4. Use the same training and testing split.
5. Use the same preprocessing methodology.
6. Use the same evaluation metrics.

No model must receive an unfair advantage through different data preparation.

## 14.5 Selected Model

After evaluation, the team must select one model for normal risk prediction.

The selected model must be chosen using measured performance, with special attention to:

- High-risk recall.
- Macro-averaged F1-score.
- Class-wise precision and recall.
- Confusion matrix.
- Overall accuracy.

Random Forest must not automatically be selected just because it is an ensemble model.

## 14.6 Model Storage

The selected trained pipeline must be saved using Joblib.

Example:

`ml/saved_models/best_model.joblib`

The saved artifact must contain the required fitted preprocessing and classification components.

The model metadata must identify:

- Selected algorithm.
- Target variable.
- Approved feature order.
- Training configuration.
- Evaluation results.
- Model version or training date.

---

# 15. MODEL TRAINING AND EVALUATION

## 15.1 Data Splitting

A stratified train-test split must be used to preserve the distribution of Low, Medium, and High risk classes.

The random seed must be fixed to make the experiments reproducible.

The exact split ratio must be agreed upon before final model comparison.

## 15.2 Evaluation Metrics

The following metrics are mandatory:

### Accuracy

Measures the proportion of total predictions that are correct.

### Precision

Measures how many predictions of a particular class are correct.

### Recall

Measures how many actual instances of a class are correctly identified.

### F1-Score

Combines precision and recall using their harmonic mean.

### Confusion Matrix

Shows correct and incorrect predictions for each risk class.

## 15.3 Evaluation Priority

The High-risk class requires particular attention because failing to identify high-risk assets may be more consequential than misclassifying lower-risk assets.

The model comparison report must include:

- Overall accuracy.
- Macro precision.
- Macro recall.
- Macro F1-score.
- Class-wise precision.
- Class-wise recall.
- Class-wise F1-score.
- Confusion matrix.

## 15.4 Model Comparison Output

The Model Comparison page must display the measured results of all three algorithms.

Example table structure:

| Model | Accuracy | Precision | Recall | F1-score |
|---|---|---|---|---|
| Logistic Regression | Measured value | Measured value | Measured value | Measured value |
| Decision Tree | Measured value | Measured value | Measured value | Measured value |
| Random Forest | Measured value | Measured value | Measured value | Measured value |

These values must be populated from actual evaluation results.

## 15.5 Model Selection

The final selected model must be justified using the evaluation report.

The model comparison page must identify the selected model and explain the reason for selection.

Only the selected model is used for standard risk prediction after the comparison stage.

---

# 16. ANOMALY DETECTION MODULE

## 16.1 Purpose

The anomaly detection module identifies unusual combinations or patterns in the incoming environmental and operational readings.

It operates separately from the supervised risk classifier.

## 16.2 Algorithm

**Initial algorithm:** Isolation Forest.

Isolation Forest is an unsupervised anomaly detection algorithm that identifies observations that differ from the general data distribution.

## 16.3 Functional Requirements

1. Receive validated asset readings.
2. Apply the anomaly detector's required preprocessing.
3. Generate an anomaly indicator.
4. Return the anomaly result to the backend.
5. Display the result on the prediction page.

## 16.4 Output

Possible outputs:

- Normal Pattern
- Anomalous Pattern

The anomaly detection output must be treated as a separate analytical result.

## 16.5 Important Restrictions

- The anomaly detector must not change the supervised classifier's predicted risk category.
- No verified anomaly accuracy must be claimed without labelled validation data.
- An anomaly must not automatically be interpreted as equipment failure.
- Anomaly thresholds and model parameters must be documented.
- The anomaly detector must use the same compatible input schema expected by its fitted preprocessing pipeline.

---

# 17. SENSOR DATA QUALITY ASSESSMENT

## 17.1 Purpose

This module evaluates whether the incoming asset readings are sufficiently complete and valid for analysis.

A prediction can become misleading when important inputs are missing, invalid, or inconsistent.

## 17.2 Quality Checks

The system must examine:

1. Missing values.
2. Invalid data types.
3. Values outside documented plausible ranges.
4. Duplicate input fields or records where relevant.
5. Required feature completeness.
6. Input format consistency.

Sudden-change detection and cross-sensor consistency checks may be added only when the available readings support them.

## 17.3 Data Quality Score

A documented scoring method must be implemented to calculate a data quality score.

The score may be represented on a 0–100 scale.

The calculation must use documented rules and weights.

The final weights must be agreed upon during implementation.

## 17.4 Output

Example output:

- Data Quality Score: 90/100
- Missing Fields: 1
- Invalid Fields: 0
- Data Status: Review Required

The values above are illustrative only.

## 17.5 Important Distinction

The system must keep the following concepts separate:

- **Data Quality Score:** Measures the completeness and validity of the submitted data.
- **Model Prediction:** The predicted risk category.
- **Model Confidence:** A separate confidence measure, only if a valid method is implemented.

A data quality score of 90/100 does not mean the prediction is 90% accurate.

## 17.6 Input Validation

If mandatory fields are missing or invalid, the system must return an understandable validation message.

It must not silently produce a misleading prediction using invalid input.

---

# 18. EXPLAINABLE PREDICTION MODULE

## 18.1 Purpose

This module explains which input factors contributed to a particular prediction.

The objective is to make the prediction understandable rather than displaying only a risk label.

## 18.2 Functional Requirements

The module must:

1. Receive the prediction and corresponding input values.
2. Identify relevant contributing features using an appropriate explanation method.
3. Present the important factors in understandable language.
4. Display the explanation alongside the prediction result.

## 18.3 Explanation Method

The implementation may use:

- Model feature importance for suitable tree-based models.
- Permutation importance.
- Other model-compatible feature contribution methods.

The selected method must be documented.

Global feature importance must not be presented as though it were an exact explanation of an individual prediction.

## 18.4 Example Output

Predicted Risk: High

Possible contributing factors:

- Elevated vibration reading.
- Unusual operating temperature.
- High historical failure count.

The above is an illustrative display. Actual explanations must be generated from the submitted values and the selected explanation method.

## 18.5 Restrictions

The system must not invent explanations or claim that a feature caused a failure.

---

# 19. PREVENTIVE MAINTENANCE RECOMMENDATION MODULE

## 19.1 Purpose

This module generates understandable preventive maintenance suggestions based on the prediction, anomaly indicators, and relevant input conditions.

## 19.2 Recommendation Method

The initial implementation uses transparent rule-based recommendations.

The rules must be documented and linked to appropriate input conditions.

## 19.3 Example Recommendations

| Condition | Example Suggestion |
|---|---|
| Unusual vibration | Inspect the asset for abnormal vibration |
| Elevated temperature | Review the asset's temperature condition |
| Low insulation resistance | Arrange an insulation-condition inspection |
| High-risk prediction | Prioritize the asset for qualified maintenance review |
| Anomalous pattern | Review the unusual readings and verify their source |

These are illustrative suggestions. Final rules and thresholds must be validated and approved by the team.

## 19.4 Functional Requirements

1. Receive relevant analytical outputs.
2. Evaluate the approved recommendation rules.
3. Generate one or more applicable suggestions.
4. Return suggestions to the frontend.
5. Store recommendations with the associated prediction when required.

## 19.5 Restrictions

The recommendations are decision-support suggestions only.

The system must not automatically schedule maintenance, operate equipment, or guarantee that a suggested action will prevent failure.

---

# 20. BACKEND ARCHITECTURE AND SERVICE LAYER

**Technology:** Python and Flask.

The backend is responsible for connecting the React frontend, Machine Learning modules, and MySQL database.

## 20.1 Flask Application

File:

`backend/app.py`

Responsibilities:

- Initialize the Flask application.
- Register API routes.
- Configure CORS for the frontend origin.
- Initialize required services.
- Handle application-level errors.

## 20.2 Prediction Service

File:

`backend/services/prediction_service.py`

Responsibilities:

1. Receive validated input.
2. Check required fields.
3. Execute the selected preprocessing and classification pipeline.
4. Obtain the predicted risk category.
5. Execute the anomaly detection module.
6. Obtain the data quality result.
7. Obtain explanations and recommendations.
8. Return a structured prediction response.
9. Store the prediction record.

## 20.3 Model Service

File:

`backend/services/model_service.py`

Responsibilities:

- Load saved model artifacts.
- Verify model availability.
- Retrieve model metadata.
- Retrieve model evaluation metrics.
- Identify the selected model.

## 20.4 History Service

File:

`backend/services/history_service.py`

Responsibilities:

- Save prediction results.
- Retrieve historical predictions.
- Retrieve individual prediction details.
- Provide dashboard summary information.

## 20.5 Database Service

The database integration layer must:

- Establish SQLAlchemy connections.
- Create and manage database sessions.
- Perform database operations.
- Handle transaction failures.
- Close sessions appropriately.

---

# 21. API ENDPOINTS

The following is the initial API contract. Exact field names and response schemas must be finalized after the model feature list and database schema are approved.

Base URL:

`http://localhost:5000/api`

## 21.1 Prediction API

### POST /predictions

Purpose: Generate a complete asset analysis.

Request body:

```json
{
  "equipment_id": "EQ001",
  "equipment_type": "Transformer",
  "ambient_temperature_C": 35.0,
  "humidity_percent": 65.0,
  "wind_speed_mps": 4.0,
  "precipitation_mm": 2.0,
  "load_current_A": 120.0,
  "voltage_kV": 11.0,
  "smart_meter_gasp_signal": 0,
  "vibration_level_g": 0.3,
  "insulation_resistance_MOhm": 100.0,
  "oil_temperature_C": 55.0,
  "historical_failures_count": 1,
  "time_since_last_failure_days": 250
}
```

The example is illustrative. The final request must contain exactly the approved model input features and required metadata.

Expected response structure:

```json
{
  "prediction_id": 1,
  "predicted_risk": "Medium",
  "anomaly_status": "Normal Pattern",
  "data_quality_score": 95,
  "model_name": "Selected Model",
  "contributing_factors": [],
  "recommendations": []
}
```

### Possible Responses

- 200 OK: Prediction generated successfully.
- 400 Bad Request: Invalid or incomplete input.
- 422 Unprocessable Entity: Input cannot be processed according to validation rules.
- 500 Internal Server Error: Unexpected processing failure.

## 21.2 Model Comparison API

### GET /models/comparison

Purpose: Retrieve the evaluation results of the three trained models.

Expected response:

```json
{
  "models": [
    {
      "name": "Logistic Regression",
      "accuracy": 0.0,
      "precision_macro": 0.0,
      "recall_macro": 0.0,
      "f1_macro": 0.0
    }
  ],
  "selected_model": "Model selected after evaluation"
}
```

The values must be populated using actual model evaluation results.

## 21.3 Dashboard Summary API

### GET /dashboard/summary

Purpose: Retrieve summary information for the main dashboard.

Possible response fields:

- total_assets
- total_predictions
- low_risk_count
- medium_risk_count
- high_risk_count
- recent_predictions

The dashboard must distinguish between unique assets and prediction records.

## 21.4 Prediction History API

### GET /predictions

Purpose: Retrieve stored prediction records.

Optional query parameters:

- page
- limit
- risk_level

The API must support pagination if the number of records increases.

### GET /predictions/{id}

Purpose: Retrieve the details of an individual prediction.

Expected information:

- Prediction identifier.
- Asset identifier.
- Original submitted inputs.
- Predicted risk.
- Anomaly status.
- Data quality score.
- Model used.
- Contributing factors.
- Recommendations.
- Prediction timestamp.

## 21.5 API Consistency

All APIs must:

- Return JSON responses.
- Use consistent field names.
- Validate input.
- Return appropriate HTTP status codes.
- Handle errors with understandable messages.

The frontend must not directly access the MySQL database.

---

# 22. FRONTEND COMPONENT SPECIFICATIONS

**Technology:** React.js, Vite, CSS, Chart.js.

The frontend must provide a simple and understandable interface.

The design must prioritize clarity of prediction results and dashboard information.

## 22.1 Main Dashboard

Purpose: Provides an overview of the asset risk analysis.

Components:

- Total Assets Card.
- Total Predictions Card.
- Low Risk Card.
- Medium Risk Card.
- High Risk Card.
- Risk Distribution Chart.
- Recent Prediction Table.
- Navigation Bar.

Data must be retrieved through the Flask API.

## 22.2 Asset Input Page

Purpose: Collects the asset readings required for prediction.

Components:

- Equipment Identifier.
- Equipment Type.
- Environmental Input Fields.
- Operational Input Fields.
- Submit for Analysis Button.
- Input Validation Messages.

The form fields must be dynamically aligned with the final approved feature schema.

The frontend must not request features that the backend model does not support.

## 22.3 Prediction Results Page

Purpose: Displays the analytical output for a submitted asset.

Components:

- Predicted Risk Level.
- Anomaly Status.
- Data Quality Score.
- Selected Model Name.
- Contributing Factors.
- Preventive Maintenance Suggestions.
- Prediction Timestamp.

The result must clearly distinguish classification output from anomaly detection output.

## 22.4 Model Comparison Page

Purpose: Displays the performance of the three trained models.

Components:

- Logistic Regression Metrics.
- Decision Tree Metrics.
- Random Forest Metrics.
- Accuracy Comparison Chart.
- Precision, Recall, and F1-score Comparison.
- Confusion Matrix Display.
- Selected Model Indicator.

The page must display actual evaluation values and not manually entered sample metrics.

## 22.5 Prediction History Page

Purpose: Allows users to review previous prediction records.

Components:

- Prediction ID.
- Equipment ID.
- Predicted Risk.
- Anomaly Status.
- Data Quality Score.
- Model Name.
- Prediction Date and Time.
- View Details Action.

## 22.6 Frontend Service Configuration

The frontend must contain a centralized API service module.

Example:

`frontend/src/services/api.js`

Responsibilities:

- Store the backend base URL.
- Send API requests.
- Handle successful responses.
- Handle API errors.
- Avoid duplicating API request logic across components.

---

# 23. SYSTEM WORKFLOW

## 23.1 Model Development Workflow

1. Member 1 verifies the dataset and performs EDA.
2. Member 1 investigates missing values and data inconsistencies.
3. Member 1 prepares the cleaned dataset and final feature list.
4. Member 2 implements the common preprocessing pipeline.
5. Member 2 trains Logistic Regression.
6. Member 2 trains Decision Tree.
7. Member 2 trains Random Forest.
8. Member 2 evaluates all three models.
9. The team reviews and selects the best model.
10. Member 2 saves the selected pipeline.
11. Member 2 implements anomaly detection, data quality assessment, explainability, and recommendations.
12. Member 3 integrates the analytical services into Flask.
13. Member 3 connects the frontend to the backend.

## 23.2 User Prediction Workflow

1. User opens the web dashboard.
2. User navigates to the Asset Input page.
3. User enters asset information and readings.
4. Frontend validates basic input formats.
5. Frontend sends the request to Flask.
6. Backend validates required features and input values.
7. Data quality module evaluates the submitted data.
8. If the input is acceptable, the selected classifier generates a risk prediction.
9. Isolation Forest independently evaluates the input for unusual patterns.
10. Explainability module generates contributing-factor information.
11. Recommendation module generates applicable suggestions.
12. Backend stores the prediction and related details in MySQL.
13. Backend returns the result to React.
14. React displays the prediction result.
15. User can view the saved result in Prediction History.

## 23.3 Model Comparison Workflow

1. The three algorithms are trained using the same approved training data.
2. Evaluation metrics are calculated.
3. Results are stored in the model evaluation output.
4. The team selects the best model based on the agreed evaluation criteria.
5. The comparison page retrieves and displays the measured results.
6. Only the selected model is used for normal risk prediction.

---

# 24. TEAM RESPONSIBILITIES

The project has three members. Each member owns a separate module, while all members must follow the same SRS and shared technical decisions.

## MEMBER 1 — DATA ANALYSIS AND DATABASE

### Responsibilities

1. Verify dataset source and usage licence.
2. Understand all dataset columns.
3. Perform exploratory data analysis.
4. Identify missing values.
5. Identify duplicate records.
6. Analyse outliers.
7. Analyse risk-level distribution.
8. Decide suitable preprocessing methods.
9. Prepare the cleaned dataset.
10. Finalize the feature list with Member 2.
11. Create the MySQL database.
12. Design tables and relationships.
13. Prepare SQL scripts.
14. Support backend database integration.

### Deliverables

- EDA notebook.
- Data dictionary.
- Data cleaning script.
- Cleaned dataset.
- Final feature list.
- Preprocessing report.
- Database schema.
- SQL scripts.

## MEMBER 2 — MACHINE LEARNING ENGINEER

### Responsibilities

1. Understand the dataset and coordinate with Member 1.
2. Implement preprocessing pipelines.
3. Train Logistic Regression.
4. Train Decision Tree.
5. Train Random Forest.
6. Evaluate all three models.
7. Compare model metrics.
8. Select the best-performing model with the team.
9. Save the selected model pipeline.
10. Implement Isolation Forest.
11. Implement sensor data quality assessment.
12. Implement explainability.
13. Implement preventive maintenance recommendations.
14. Provide a common prediction interface for backend integration.
15. Document model performance and limitations.

### Deliverables

- Model training scripts.
- Evaluation scripts.
- Model comparison report.
- Confusion matrices.
- Selected model artifact.
- Anomaly detection module.
- Data quality module.
- Explainability module.
- Recommendation module.
- Prediction interface documentation.

## MEMBER 3 — FRONTEND AND APPLICATION DEVELOPMENT

### Responsibilities

1. Create React project using Vite.
2. Develop dashboard layout.
3. Develop asset input form.
4. Develop prediction results page.
5. Develop model comparison page.
6. Develop prediction history page.
7. Integrate Chart.js visualizations.
8. Create Flask backend structure and API routes.
9. Integrate Member 2's prediction interface.
10. Connect the application with the MySQL database with Member 1's support.
11. Connect frontend pages with backend APIs.
12. Perform application integration and UI testing.

### Deliverables

- React frontend.
- Flask backend.
- API routes.
- Frontend service modules.
- Dashboard visualizations.
- Integrated application.
- API documentation.

## 24.1 Shared Responsibilities

All three members must:

- Understand the complete project.
- Follow the same SRS.
- Attend integration discussions.
- Review important technical decisions.
- Test their modules.
- Update documentation.
- Avoid changing agreed requirements independently.
- Support final integration and presentation.

---

# 25. GITHUB COLLABORATION AND DEVELOPMENT RULES

Repository:

`AI-Predictive-Hazard-Detection`

## 25.1 Branch Structure

- main — Stable integrated project.
- member-1-data — Data analysis and database work.
- member-2-ml — Machine Learning work.
- member-3-application — Frontend and backend application work.

## 25.2 Git Rules

1. All members must work on the same GitHub repository.
2. Each member must clone the common repository.
3. Each member must work on their assigned branch.
4. Members must commit and push completed changes regularly.
5. Members must pull the latest changes before beginning integration.
6. Changes must be reviewed before merging into main.
7. The main branch must contain stable working code.
8. Important project decisions must be recorded in TEAM_DECISIONS.md.

## 25.3 File and Integration Rules

1. Do not rename shared files without informing the team.
2. Do not independently change agreed input feature names.
3. Do not create duplicate versions of the same module.
4. Do not overwrite another member's completed work.
5. Use mock responses only for temporary frontend development.
6. Clearly label simulated or mock data.
7. Replace mock data with actual API responses during integration.
8. Never commit `.env`, database passwords, virtual environments, or `node_modules`.

## 25.4 Parallel Development

All three members can begin work in parallel.

- Member 1 starts dataset verification, EDA, and database planning.
- Member 2 starts algorithm preparation and ML pipeline structure using the existing dataset.
- Member 3 starts React pages and Flask API structure using clearly labelled mock responses.

Final model training and API integration must wait for the approved feature schema and interface contract, but initial development must not wait for all other modules to finish.

---

# 26. TESTING AND VALIDATION

Testing must be performed at the individual module level and after full integration.

## 26.1 Dataset Testing

- Verify dataset dimensions.
- Verify expected columns.
- Verify data types.
- Verify missing-value handling.
- Verify target labels.
- Verify no target leakage.
- Verify reproducible preprocessing.

## 26.2 Machine Learning Testing

- Confirm all three algorithms train successfully.
- Confirm the same train-test split is used.
- Confirm the target variable is correct.
- Confirm the saved model can be loaded.
- Confirm predictions belong to the expected classes.
- Confirm evaluation metrics are generated.
- Confirm the selected model is correctly identified.

## 26.3 Anomaly Detection Testing

- Confirm the anomaly detector loads successfully.
- Confirm valid input is processed.
- Confirm an anomaly indicator is returned.
- Confirm the anomaly result is separate from risk classification.
- Confirm no unsupported accuracy claim is displayed.

## 26.4 Data Quality Testing

- Test complete input.
- Test missing input.
- Test invalid numerical values.
- Test invalid data types.
- Test out-of-range values.
- Confirm the data quality score follows documented rules.

## 26.5 Backend Testing

- Test prediction API.
- Test model comparison API.
- Test dashboard summary API.
- Test prediction history API.
- Test invalid requests.
- Test unavailable model files.
- Test database connection errors.

## 26.6 Frontend Testing

- Test navigation.
- Test form validation.
- Test API integration.
- Test prediction display.
- Test chart rendering.
- Test history retrieval.
- Test error messages.
- Test different screen sizes.

## 26.7 Integration Testing

The complete application must be tested from input submission to final result display and database storage.

---

# 27. SECURITY AND ERROR HANDLING

## 27.1 Security Requirements

1. Database credentials must be stored in environment variables.
2. SQL queries must use safe parameterized or ORM operations.
3. Frontend must communicate with the backend through defined APIs.
4. Input must be validated before model execution.
5. Sensitive configuration files must not be pushed to GitHub.
6. CORS must be configured for the required frontend origin.
7. Database errors must not expose credentials or sensitive configuration.

A separate login and authentication system is not part of the mandatory initial scope.

## 27.2 Error Handling

The backend must handle:

- Missing input fields.
- Invalid input values.
- Unsupported equipment type.
- Missing model file.
- Model prediction failure.
- Database connection failure.
- Prediction record storage failure.
- Unexpected server errors.

## 27.3 Error Response Format

A consistent JSON structure should be used.

Example:

```json
{
  "error": "Required input field is missing",
  "status": 400
}
```

The frontend must display user-friendly messages rather than raw Python errors or stack traces.

---

# 28. SYSTEM REQUIREMENTS

## 28.1 Hardware Requirements

The application is designed to run on a standard development laptop.

Suggested minimum development configuration:

- 8 GB RAM.
- Dual-core or better processor.
- Sufficient disk space for the dataset, dependencies, and model files.
- Internet connection for development tools and GitHub collaboration.

No external hardware sensors are required.

## 28.2 Software Requirements

- Windows, Linux, or macOS.
- Python.
- Node.js and npm.
- Visual Studio Code.
- MySQL Server.
- Git.
- GitHub account.
- Modern web browser.

## 28.3 Operational Requirements

- Python backend must run successfully.
- MySQL database must be accessible.
- React frontend must connect to the Flask API.
- Saved model files must be available before prediction.
- All team members must use the agreed project configuration.

---

# 29. PROJECT LIMITATIONS

1. The initial dataset contains only 1,000 records.
2. The current dataset has substantial missingness in the oil temperature feature.
3. The available dataset does not establish a verified time-series history for each asset.
4. Verified anomaly labels are not available.
5. The model predicts existing risk categories and does not guarantee future failure prediction.
6. Model performance depends on dataset quality and representativeness.
7. Rule-based recommendations are decision-support suggestions.
8. The application is a prototype and is not certified for direct industrial safety decisions.
9. Simulated readings must not be presented as genuine live sensor data.
10. Model outputs must be reviewed by qualified personnel before any real-world maintenance decision.

---

# 30. FUTURE ENHANCEMENTS

The following improvements may be considered after the initial prototype is completed:

1. Integration with real IoT sensors.
2. Continuous monitoring of asset readings.
3. Collection of larger verified industrial datasets.
4. Time-series-based anomaly detection.
5. Historical asset trend visualization.
6. More advanced explainable AI techniques.
7. Additional model experiments.
8. Maintenance alert notifications.
9. User authentication and role-based access.
10. Deployment to a cloud platform.
11. Integration with industrial maintenance management systems.

These enhancements are not mandatory for the initial capstone implementation.

---

# 31. FINAL ACCEPTANCE CRITERIA

The project will be considered complete when the following requirements are satisfied.

## Dataset and Database

- [ ] Dataset source and licence are documented.
- [ ] Dataset analysis is completed.
- [ ] Missing values and preprocessing decisions are documented.
- [ ] Final feature list is approved.
- [ ] MySQL database is created.
- [ ] Prediction records can be stored and retrieved.

## Machine Learning

- [ ] Logistic Regression is trained and evaluated.
- [ ] Decision Tree is trained and evaluated.
- [ ] Random Forest is trained and evaluated.
- [ ] All three models use the same approved dataset split and features.
- [ ] Evaluation metrics and confusion matrices are generated.
- [ ] Best model is selected based on measured results.
- [ ] Selected model pipeline is saved and can be loaded.

## Analytical Modules

- [ ] Anomaly detection works independently.
- [ ] Data quality assessment works.
- [ ] Prediction explanations are generated using a documented method.
- [ ] Preventive maintenance suggestions are generated using documented rules.

## Backend

- [ ] Flask application runs successfully.
- [ ] Prediction API works.
- [ ] Model comparison API works.
- [ ] Dashboard summary API works.
- [ ] Prediction history APIs work.
- [ ] Input validation and error handling work.

## Frontend

- [ ] Main dashboard is functional.
- [ ] Asset input form is functional.
- [ ] Prediction results page displays all analytical outputs.
- [ ] Model comparison page displays actual evaluation results.
- [ ] Prediction history page retrieves stored records.
- [ ] Frontend and backend integration is successful.

## Final Integration

- [ ] A user can submit asset readings.
- [ ] The system validates the input.
- [ ] The selected ML model generates a risk prediction.
- [ ] The anomaly detector returns an independent result.
- [ ] The data quality module returns its assessment.
- [ ] The explanation and recommendation modules return their outputs.
- [ ] The prediction is saved in MySQL.
- [ ] The frontend displays the complete result.
- [ ] Previous predictions can be retrieved.
- [ ] The complete application runs without critical errors.

---

# END OF SOFTWARE REQUIREMENTS SPECIFICATION

**Project Title:** Predicting Potential Hazards to Assets from Environmental Anomalies.

**Development Principle:** All three team members must follow this document as the common project specification. Any modification to the agreed project scope, dataset, feature schema, model target, technology stack, or API contract must be discussed and documented before implementation.
