# Customer Intelligence & Churn Prediction Platform

An end-to-end Machine Learning project that predicts customer churn, identifies high-risk customers, and supports data-driven customer retention strategies.

<p align="center">
  <a href="https://customer-churn-intelligence-platform-lrhwccqzheaknjfn6xjd5s.streamlit.app/">
    <strong>🚀 Live Interactive Dashboard</strong>
  </a>
</p>

## Project Overview

Customer churn is a major challenge for subscription-based businesses. Losing customers can reduce recurring revenue and increase customer acquisition costs.

This project uses machine learning to identify customers associated with higher churn risk and translates predictions into actionable retention insights through an interactive dashboard.

## Business Objectives

- Identify customers at risk of churn.
- Analyze customer behavior and churn patterns.
- Prioritize retention activities using customer risk categories.
- Explain important prediction patterns using SHAP.
- Provide an interactive customer intelligence dashboard.

## Dataset

- IBM Telco Customer Churn dataset
- 7,043 customer records
- 21 original dataset features
- Binary target: Churn (Yes/No)

## Machine Learning Workflow

1. Data cleaning and preprocessing
2. Exploratory Data Analysis
3. Feature engineering
4. Train-test split and preprocessing pipeline
5. Model comparison
6. XGBoost feature optimization
7. Classification threshold optimization
8. Model evaluation
9. SHAP explainability
10. Customer risk scoring

## Model Performance

**Selected Model:** Reduced-feature XGBoost

**Classification Threshold:** 0.16

| Metric | Score |
|---|---:|
| Accuracy | 69.48% |
| Precision | 46.08% |
| Recall | 87.97% |
| F1 Score | 60.48% |
| F2 Score | 74.43% |
| ROC-AUC | 84.14% |
| PR-AUC | 65.61% |

The model prioritizes recall to identify a larger proportion of customers who actually churned.

## Explainable AI — SHAP

SHAP was used to investigate feature contributions to model predictions.

Important patterns included:
- Contract type
- Customer tenure
- Monthly charges
- Online security
- Technical support

These are model associations and should not be interpreted as causal relationships.

## Interactive Dashboard Features

- Customer risk distribution
- Average churn probability analysis
- Low, Medium, and High Risk segmentation
- Numeric and full Customer ID search
- Customer-level intelligence profiles
- Recommended retention actions
- Filtered customer report export (CSV)

## Risk-Based Retention Strategy

| Risk Category | Recommended Action |
|---|---|
| Low Risk | Regular customer engagement |
| Medium Risk | Proactive retention campaign |
| High Risk | Priority human-reviewed retention intervention |

## Technology Stack

Python · Pandas · NumPy · Scikit-learn · XGBoost · SHAP · Plotly · Streamlit · GitHub

## Project Structure

```text
customer-churn-intelligence-platform/
│
├── app.py
├── final_reduced_model.joblib
├── customer_churn_dashboard_data.csv
├── requirements.txt
└── README.md
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/Mangesh127611/customer-churn-intelligence-platform.git
cd customer-churn-intelligence-platform
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

## Limitations & Validation

The test dataset was used during earlier model comparison and candidate selection. Therefore, reported test performance should not be interpreted as a completely independent final evaluation.

The dashboard contains predictions for historical training observations as well as test observations. Training-observation scores are in-sample predictions, not independent future forecasts.

Further validation should use an untouched holdout dataset, repeated stratified cross-validation, or new customer data.

Predictions should support business judgment rather than replace it.

## Project Links

- **Live Dashboard:** https://customer-churn-intelligence-platform-lrhwccqzheaknjfn6xjd5s.streamlit.app/
- **GitHub Repository:** https://github.com/Mangesh127611/customer-churn-intelligence-platform

---

**Developed as an end-to-end Data Science and Machine Learning portfolio project.**
