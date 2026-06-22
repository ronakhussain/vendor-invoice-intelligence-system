# Vendor Invoice Intelligence System  
### Freight Cost Prediction & Invoice Risk Flagging

---

## 📌 Table of Contents

- [Project Overview](#project-overview)
- [Business Objectives](#business-objectives)
- [Data Sources](#data-sources)
- [Exploratory Data Analysis](#eda)
- [Models Used](#models-used)
- [Evaluation Metrics](#metrics)
- [Application](#application)
- [Project Structure](#project-structure)
- [How to Run This Project](#how-to-run-this-project)
- [Author & Contact](#author-contact)

---

## 📊 Project Overview

This project is an end-to-end machine learning system designed to support finance and procurement teams.

It solves two major problems:

1. Predicting expected freight cost for vendor invoices  
2. Flagging high-risk invoices that may require manual approval due to abnormal cost, freight, or operational patterns  

---

## 🎯 Business Objectives

- Reduce financial leakage in vendor payments  
- Improve freight cost estimation accuracy  
- Detect invoice anomalies automatically  
- Reduce manual workload in finance operations  
- Improve decision-making in procurement workflows  

---

## 📁 Data Sources

The project uses a SQLite database containing:

- Vendor invoice data  
- Purchase order data  
- Freight and cost details  

### Engineered Features:
- Invoice quantity  
- Invoice dollars  
- Freight cost  
- Total item quantity  
- Total item dollars  
- Delivery delay metrics  

---

## 📈 Exploratory Data Analysis (EDA)

- Distribution of invoice amounts  
- Relationship between freight and invoice value  
- Delay patterns in delivery and payment  
- Outlier detection in vendor transactions  
- Correlation analysis of features  

---

## 🤖 Models Used

### Classification (Invoice Flagging)
- Logistic Regression  
- Decision Tree Classifier  
- Random Forest Classifier (Best Model)  

### Regression (Freight Prediction)
- Random Forest Regressor  

---

## 📊 Evaluation Metrics

### Classification Metrics:
- Accuracy  
- Precision  
- Recall  
- F1-score  
- Confusion Matrix  

### Regression Metrics:
- R² Score  
- Mean Absolute Error (MAE)  
- Root Mean Squared Error (RMSE)  

---

## 🖥 Application

The system is deployed using a **Streamlit dashboard** with two modules:

### 1. Freight Cost Prediction
- Input: Invoice Quantity, Invoice Dollars  
- Output: Predicted Freight Cost  

### 2. Invoice Risk Flagging
- Input: Invoice features  
- Output:  
  - SAFE invoice  
  - MANUAL REVIEW required  

---

## 📂 Project Structure
Machine Learning Project/
│
├── data/
├── freight_cost_prediction/
├── invoice_flagging/
├── inference/
├── models/
├── notebooks/
├── app.py
├── README.md

---

## 🚀 How to Run This Project

### 1. Install dependencies
```bash
pip install -r requirements.txt

Train models
python invoice_flagging/train.py
python freight_cost_prediction/train_freight_model.py

Run Streamlit app
streamlit run app.py


## 👨‍💻 Author & Contact

**Name:** Ronak Hussain  
**Role:** M.Tech CSE | Machine Learning | Data Science Enthusiast  

### 🔗 Links
- GitHub: https://github.com/ronakhussain  
- LinkedIn: https://www.linkedin.com/in/ironak1010/  

---

⭐ If you like this project, consider giving it a star!


