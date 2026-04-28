import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np


def train_model(df):
    if len(df) < 5:
        return None  # Not enough data

    df["Date"] = pd.to_datetime(df["Date"])

    # Convert date to ordinal (number format)
    df["Date_ordinal"] = df["Date"].map(pd.Timestamp.toordinal)

    X = df[["Date_ordinal"]]
    y = df["Amount"]

    model = LinearRegression()
    model.fit(X, y)

    return model


def predict_future_expense(df, days_ahead=30):
    model = train_model(df)

    if model is None:
        return None

    last_date = pd.to_datetime(df["Date"]).max()
    future_date = last_date + pd.Timedelta(days=days_ahead)

    future_ordinal = np.array([[future_date.toordinal()]])

    prediction = model.predict(future_ordinal)[0]

    return round(prediction, 2)