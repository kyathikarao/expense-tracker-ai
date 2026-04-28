import pandas as pd
import os

FILE_PATH = "data/expenses.csv"


# Load data
def load_data():
    if not os.path.exists(FILE_PATH):
        return pd.DataFrame(columns=["Date", "Amount", "Category", "Description"])
    
    df = pd.read_csv(FILE_PATH)
    return df


# Save data
def save_data(df):
    df.to_csv(FILE_PATH, index=False)


# Add new expense
def add_expense(date, amount, category, description):
    df = load_data()
    
    new_expense = {
        "Date": date,
        "Amount": amount,
        "Category": category,
        "Description": description
    }

    df = pd.concat([df, pd.DataFrame([new_expense])], ignore_index=True)
    save_data(df)


# Delete expense (by index)
def delete_expense(index):
    df = load_data()
    
    if 0 <= index < len(df):
        df = df.drop(index)
        df = df.reset_index(drop=True)
        save_data(df)


# Filter data
def filter_data(start_date=None, end_date=None, category=None):
    df = load_data()
    
    df["Date"] = pd.to_datetime(df["Date"])

    if start_date:
        df = df[df["Date"] >= pd.to_datetime(start_date)]
    
    if end_date:
        df = df[df["Date"] <= pd.to_datetime(end_date)]
    
    if category and category != "All":
        df = df[df["Category"] == category]

    return df