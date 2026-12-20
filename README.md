
# Customer Churn Intelligence Platform

An end-to-end Machine Learning project that predicts customer churn,
segments customers by risk, explains model predictions, and provides
an interactive Streamlit dashboard.

## Project Overview

This project uses the IBM Telco Customer Churn dataset to identify
customers who are likely to discontinue their services.

The platform combines machine learning, explainable AI, customer
risk segmentation, and business recommendations.

## Key Features

- Data cleaning and exploratory data analysis
- Feature engineering
- Multiple machine learning model comparison
- XGBoost churn prediction
- Threshold optimization
- SHAP model explainability
- Customer-level churn probability scoring
- Low, Medium, and High risk segmentation
- Interactive Streamlit dashboard
- Numeric Customer ID search
- CSV export functionality

## Model Performance

Final Reduced-Feature XGBoost Model:

| Metric | Score |
|---|---:|
| Accuracy | 69.48% |
| Precision | 46.08% |
| Recall | 87.97% |
| F1 Score | 60.48% |
| F2 Score | 74.43% |
| ROC-AUC | 84.14% |
| PR-AUC | 65.61% |

Classification threshold: 0.16

Note: The test dataset was used during earlier model comparison
and candidate selection. Therefore, these results should not be
considered a completely independent final evaluation.

## Dashboard

The dashboard provides customer risk analysis for 7,043 customers.

Risk categories:
- Low Risk
- Medium Risk
- High Risk

It also provides customer search, individual customer profiles,
risk filters, and downloadable CSV reports.

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- SHAP
- Matplotlib
- Seaborn
- Streamlit
- Joblib

## Project Files

- app.py - Streamlit dashboard
- final_reduced_model.joblib - Trained reduced-feature model
- customer_churn_dashboard_data.csv - Customer scoring data
- requirements.txt - Python dependencies

## Run Locally

Clone the repository:

```bash
git clone https://github.com/Mangesh127611/customer-churn-intelligence-platform.git
cd customer-churn-intelligence-platform
```
