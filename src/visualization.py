import pandas as pd
import matplotlib.pyplot as plt


# Pie Chart - Category Distribution
def plot_category_distribution(df):
    category_sum = df.groupby("Category")["Amount"].sum()

    fig, ax = plt.subplots()
    ax.pie(category_sum, labels=category_sum.index, autopct='%1.1f%%')
    ax.set_title("Spending by Category")

    return fig


# Line Chart - Spending Over Time
def plot_spending_trend(df):
    df["Date"] = pd.to_datetime(df["Date"])
    daily_spending = df.groupby("Date")["Amount"].sum()

    fig, ax = plt.subplots()
    ax.plot(daily_spending.index, daily_spending.values)
    ax.set_title("Daily Spending Trend")
    ax.set_xlabel("Date")
    ax.set_ylabel("Amount")

    return fig


# Bar Chart - Category Comparison
def plot_category_comparison(df):
    category_sum = df.groupby("Category")["Amount"].sum()

    fig, ax = plt.subplots()
    ax.bar(category_sum.index, category_sum.values)
    ax.set_title("Category-wise Spending")
    ax.set_xlabel("Category")
    ax.set_ylabel("Amount")

    return fig