import streamlit as st
import pandas as pd

from inference.predict_freight import predict_freight_cost
from inference.predict_invoice_flag import predict_invoice_flag


# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Vendor Invoice Intelligence Portal",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# Header
# -----------------------------
st.markdown("""
# 📊 Vendor Invoice Intelligence Portal
### AI-Driven Freight Cost Prediction & Invoice Risk Flagging

This portal helps:
- 🚚 Predict freight cost
- ⚠️ Detect risky invoices
- 📉 Reduce financial leakage
""")

st.divider()

# -----------------------------
# Sidebar
# -----------------------------
selected_model = st.sidebar.radio(
    "Choose Prediction Module",
    ["Freight Cost Prediction", "Invoice Risk Flag"]
)

st.sidebar.markdown("""
### Business Impact
- Improved cost forecasting  
- Reduced invoice fraud  
- Faster finance operations  
""")


# =========================================================
# Freight Cost Prediction
# =========================================================
if selected_model == "Freight Cost Prediction":

    st.subheader("🚚 Freight Cost Prediction")

    with st.form("freight_form"):
        col1, col2 = st.columns(2)

        with col1:
            quantity = st.number_input("Quantity", min_value=1, value=100)

        with col2:
            dollars = st.number_input("Invoice Dollars", min_value=1.0, value=18500.0)

        submit_freight = st.form_submit_button("Predict Freight Cost")

    if submit_freight:

        input_data = {
            "Dollars": [dollars]
        }

        result = predict_freight_cost(input_data)
        prediction = result["Predicted_Freight"].values[0]

        st.success("Prediction completed successfully")

        st.metric(
            label="Estimated Freight Cost",
            value=f"{prediction:,.2f}"
        )


# =========================================================
# Invoice Flag Prediction
# =========================================================
else:

    st.subheader("⚠️ Invoice Risk Prediction")

    with st.form("invoice_form"):
        col1, col2, col3 = st.columns(3)

        with col1:
            invoice_quantity = st.number_input("Invoice Quantity", min_value=1, value=50)
            freight = st.number_input("Freight Cost", min_value=0.0, value=120.0)

        with col2:
            invoice_dollars = st.number_input("Invoice Dollars", min_value=1.0, value=5000.0)
            total_item_quantity = st.number_input("Total Item Quantity", min_value=1, value=40)

        with col3:
            total_item_dollars = st.number_input("Total Item Dollars", min_value=1.0, value=4800.0)

        submit_flag = st.form_submit_button("Evaluate Invoice Risk")

    if submit_flag:

        input_data = {
            "invoice_quantity": [invoice_quantity],
            "invoice_dollars": [invoice_dollars],
            "Freight": [freight],
            "total_item_quantity": [total_item_quantity],
            "total_item_dollars": [total_item_dollars]
        }

        result = predict_invoice_flag(input_data)
        flag = result["Predicted_Flag"].values[0]

        if flag == 1:
            st.error("⚠️ Invoice requires MANUAL APPROVAL")
        else:
            st.success("✅ Invoice is SAFE for Auto-Approval")