# Vendor Invoice Intelligence System using Python and Machine Learning

Predicting freight costs and automatically flagging risky invoices to improve financial control and procurement efficiency using Python, SQLite, Scikit-Learn, and Streamlit.

## 📑 Table of Contents

- [📌 Overview](#-overview)
- [📂 Project Structure](#-project-structure)
- [🛠️ Tech Stack](#️-tech-stack)
- [💡 Key Features](#-key-features)
- [📊 Exploratory Data Analysis](#-exploratory-data-analysis)
- [🤖 Machine Learning Models](#-machine-learning-models)
- [🖥️ Application Screenshots](#️-application-screenshots)
- [🚀 How to Run](#-how-to-run)
- [📁 Outputs](#-outputs)
- [📌 Business Impact](#-business-impact)
- [📬 Contact](#-contact)

---

## 📌 Overview

This project is an end-to-end machine learning solution designed to support finance and procurement teams. It predicts freight costs and automatically identifies high-risk invoices that may require manual review.

The project includes data preprocessing, exploratory data analysis, statistical testing, machine learning model development, and deployment through a Streamlit web application.

---

## 📂 Project Structure

```text
Machine-Learning-Project/
│
├── app.py
├── README.md
│
├── data/
│   └── inventory.db
│
├── images/
│   ├── freight_cost_prediction.png
│   └── invoice_risk_flag.png
│
├── inference/
│   ├── predict_freight.py
│   └── predict_invoice_flag.py
│
├── freight_cost_prediction/
│   ├── data_processing.py
│   ├── model_evaluation.py
│   ├── train.py
│   ├── train_site_model.py
│   └── models/
│       └── predict_site_model.pkl
│
├── invoice_flagging/
│   ├── data_processing.py
│   ├── model_evaluation.py
│   └── train.py
│
├── models/
│   ├── predict_flag_invoice.pkl
│   ├── predict_site_model.pkl
│   └── scaler.pkl
│
└── notebooks/
    ├── invoice_flagging.ipynb
    └── predicting_site_cost.ipynb
```

---

## 🛠️ Tech Stack

### Programming

- Python

### Libraries

- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn
- SciPy
- Joblib

### Database

- SQLite
- SQL

### Deployment

- Streamlit

### Environment

- Jupyter Notebook

---

## 💡 Key Features

- Automated freight cost prediction.
- Invoice risk classification.
- Data cleaning and preprocessing.
- Feature engineering.
- Exploratory Data Analysis (EDA).
- Statistical analysis using hypothesis testing.
- Model evaluation and comparison.
- Streamlit web application deployment.
- End-to-end machine learning pipeline.

---

## 📊 Exploratory Data Analysis

The analysis includes:

- Distribution analysis of invoice amounts.
- Freight cost and quantity relationship.
- Correlation analysis among features.
- Outlier detection.
- Delay pattern analysis.
- Statistical comparison between flagged and normal invoices.
- Feature significance analysis using t-tests.

---

## 🤖 Machine Learning Models

### Classification (Invoice Risk Flagging)

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

### Regression (Freight Cost Prediction)

- Random Forest Regressor

### Evaluation Metrics

#### Classification Metrics

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

#### Regression Metrics

- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

---

## 🖥️ Application Screenshots

### Freight Cost Prediction

<p align="center">
  <img src="images/Freight cost prediction.png" width="900">
</p>

### Invoice Risk Flagging

<p align="center">
  <img src="images/invoice risk flag.png" width="900">
</p>

---

## 🚀 How to Run

### 1. Clone Repository

```bash
git clone https://github.com/ronakhussain/invoice-risk-flagging-and-cost-prediction.git
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Train Models

```bash
python invoice_flagging/train.py
python freight_cost_prediction/train.py
```

### 4. Run Streamlit Application

```bash
streamlit run app.py
```

---

## 📁 Outputs

- ✅ Freight Cost Prediction Model
- ✅ Invoice Risk Classification Model
- ✅ Feature Engineered Dataset
- ✅ Exploratory Data Analysis
- ✅ Statistical Analysis
- ✅ Streamlit Dashboard
- ✅ Automated Invoice Decision Support System

---

## 📌 Business Impact

- Reduces financial leakage in vendor payments.
- Improves freight cost estimation accuracy.
- Detects abnormal invoices automatically.
- Reduces manual workload in finance operations.
- Improves procurement decision-making.
- Enhances operational efficiency.

---

## 📬 Contact

For queries, suggestions, or collaboration, feel free to connect:

- **LinkedIn:** [linkedin.com/in/ironak1010](https://www.linkedin.com/in/ironak1010)
- **GitHub:** [ronakhussain](https://github.com/ronakhussain)

---

⭐ If you found this project useful, consider giving it a star!