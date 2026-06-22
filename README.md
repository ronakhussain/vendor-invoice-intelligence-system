````markdown
# Vendor Invoice Intelligence System using Python and Machine Learning

Predicting freight costs and automatically flagging risky invoices to improve financial control and procurement efficiency using Python, Scikit-Learn, SQLite, and Streamlit.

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
- [📈 Business Impact](#-business-impact)
- [📬 Contact](#-contact)

---

## 📌 Overview

This project is an end-to-end machine learning solution developed to support finance and procurement teams. It predicts expected freight costs and identifies high-risk invoices requiring manual review.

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

<details>
<summary><b>Click to expand</b></summary>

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

</details>

---

## 💡 Key Features

<details>
<summary><b>View Features</b></summary>

- Automated freight cost prediction.
- Invoice risk classification.
- Feature engineering and preprocessing.
- Exploratory Data Analysis (EDA).
- Statistical analysis using t-tests.
- Streamlit dashboard deployment.
- End-to-end machine learning pipeline.

</details>

---

## 📊 Exploratory Data Analysis

<details>
<summary><b>View EDA Components</b></summary>

- Distribution of invoice amounts.
- Freight cost analysis.
- Correlation analysis.
- Outlier detection.
- Delay pattern analysis.
- Statistical comparison between flagged and normal invoices.

</details>

---

## 🤖 Machine Learning Models

<details>
<summary><b>View Models</b></summary>

### Classification
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier ⭐

### Regression
- Random Forest Regressor

### Metrics

#### Classification
- Accuracy
- Precision
- Recall
- F1 Score

#### Regression
- R² Score
- MAE
- RMSE

</details>

---

## 🖥️ Application Screenshots

### Freight Cost Prediction

<p align="center">
  <img src="images/freight_cost_prediction.png" width="850">
</p>

### Invoice Risk Flagging

<p align="center">
  <img src="images/invoice_risk_flag.png" width="850">
</p>

---

## 🚀 How to Run

<details>
<summary><b>Setup Instructions</b></summary>

### Clone Repository

```bash
git clone https://github.com/ronakhussain/invoice-risk-flagging-and-cost-prediction.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Train Models

```bash
python invoice_flagging/train.py
python freight_cost_prediction/train.py
```

### Launch Application

```bash
streamlit run app.py
```

</details>

---

## 📁 Outputs

- ✅ Freight Cost Prediction Model
- ✅ Invoice Risk Classification Model
- ✅ Feature Engineered Dataset
- ✅ EDA Report
- ✅ Statistical Analysis
- ✅ Streamlit Dashboard

---

## 📈 Business Impact

- Reduced financial leakage.
- Improved freight cost estimation.
- Automated invoice anomaly detection.
- Reduced manual workload.
- Better procurement decisions.

---

## 📬 Contact

- **GitHub:** [ronakhussain](https://github.com/ronakhussain)
- **LinkedIn:** [ironak1010](https://www.linkedin.com/in/ironak1010)

---

⭐ **If you found this project useful, consider giving it a star!**
````
