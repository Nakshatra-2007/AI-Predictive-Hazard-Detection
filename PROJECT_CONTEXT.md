# PROJECT CONTEXT

## Official Project Title
Predicting Potential Hazards to Assets from Environmental Anomalies

## Project Overview
This project is an AI and Machine Learning-based web application that analyses environmental and operational parameters associated with industrial assets to predict risk levels, identify unusual patterns, assess sensor data quality, and provide preventive maintenance suggestions.

## Problem Statement
Industrial assets are exposed to changing environmental and operational conditions. Unusual variations in these parameters may indicate abnormal operating conditions and potential risks. This project develops a Machine Learning-based system to analyse available readings and support risk assessment and preventive maintenance decisions.

## Technology Stack
- Python
- Pandas and NumPy
- Scikit-learn
- React.js with Vite
- Flask
- MySQL
- SQLAlchemy
- Chart.js
- Git and GitHub

## Machine Learning Algorithms
1. Logistic Regression
2. Decision Tree
3. Random Forest

All three models must be trained and evaluated. The best-performing model will be selected based on evaluation metrics and used for normal risk predictions.

## Additional Modules
- Isolation Forest-based anomaly detection
- Sensor data quality assessment
- Explainable predictions
- Rule-based preventive maintenance recommendations
- Prediction history

## Dataset
Initial dataset: distribution_equipment_risk_dataset.csv

- 1,000 records
- 19 columns
- Target variable: risk_level
- Classes: Low, Medium, High
- oil_temperature_C contains 821 missing values.

Important:
- Do not use risk_score as an input when predicting risk_level.
- Do not use equipment_id as a predictive feature.
- Do not invent anomaly labels or hazard-type labels.
- Do not fabricate dataset records.
- Verify dataset source and licence.

## Team Responsibilities

Member 1: Data Analysis and SQL Database

Member 2: Machine Learning Engineer

Member 3: React Frontend and Flask Application Development

## Development Rules
- Follow the official SRS.
- Do not change the project title.
- Do not change the target variable independently.
- Do not rename agreed feature columns.
- Do not add unapproved features.
- Keep anomaly detection separate from risk classification.
- Use the same approved dataset and preprocessing methodology for all three classifiers.
- Document important team decisions.
- Clearly label simulated data.

## Project Scope
The initial project is a software-based web application. No physical sensors, hardware installation, or industrial site visits are required.

## Important Instruction
Any AI assistant helping with this project must follow this PROJECT_CONTEXT.md and docs/SRS.md. It must not independently change the project title, problem statement, dataset, algorithms, technology stack, target variable, or agreed scope.
