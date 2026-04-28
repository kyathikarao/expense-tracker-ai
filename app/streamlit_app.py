import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd

from src.data_handler import *
from src.visualization import *
from src.model import *
from src.insights import *

# Page config
st.set_page_config(page_title="Expense Tracker AI", layout="wide")

# Title
st.title("💰 AI Expense Tracker")
st.caption("Track. Analyze. Predict.")

# Sidebar Navigation
menu = st.sidebar.radio("Navigation", ["Add Expense", "Dashboard", "Insights"])

# Load data once
df = load_data()

# -------------------------------
# ➕ ADD EXPENSE PAGE
# -------------------------------
if menu == "Add Expense":
    st.header("Add New Expense")

    col1, col2 = st.columns(2)

    with col1:
        date = st.date_input("Date")
        amount = st.number_input("Amount", min_value=0.0)

    with col2:
        category = st.selectbox("Category", ["Food", "Travel", "Shopping", "Bills", "Other"])
        description = st.text_input("Description")

    if st.button("Add Expense"):
        add_expense(str(date), amount, category, description)
        st.success("Expense added successfully!")
        st.rerun()

# -------------------------------
# 📊 DASHBOARD PAGE
# -------------------------------
elif menu == "Dashboard":
    st.header("📊 Dashboard")

    if not df.empty:
        st.subheader("All Expenses")
        st.dataframe(df)

        # Delete option
        st.subheader("Delete Expense")
        index_to_delete = st.number_input("Enter index to delete", min_value=0, step=1)

        if st.button("Delete"):
            delete_expense(int(index_to_delete))
            st.warning("Expense deleted.")
            st.rerun()

        # Charts
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Category Distribution")
            fig1 = plot_category_distribution(df)
            st.pyplot(fig1)

        with col2:
            st.subheader("Spending Trend")
            fig2 = plot_spending_trend(df)
            st.pyplot(fig2)

        st.subheader("Category Comparison")
        fig3 = plot_category_comparison(df)
        st.pyplot(fig3)

        # Prediction
        st.subheader("🔮 Future Prediction")
        prediction = predict_future_expense(df)

        if prediction:
            st.success(f"Estimated expense after 30 days: ₹ {prediction}")
        else:
            st.info("Add at least 5 entries for prediction.")

    else:
        st.info("No expenses available. Add some data first.")

# -------------------------------
# 🧠 INSIGHTS PAGE
# -------------------------------
elif menu == "Insights":
    st.header("🧠 Smart Insights")

    if not df.empty:
        insights = generate_insights(df)

        for insight in insights:
            st.write(insight)
    else:
        st.info("No data available to generate insights.")