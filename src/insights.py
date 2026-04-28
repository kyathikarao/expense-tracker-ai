import pandas as pd


def generate_insights(df):
    insights = []

    if df.empty:
        return ["No data available."]

    # Convert date
    df["Date"] = pd.to_datetime(df["Date"])

    # -------------------------------
    # 1. Highest Spending Category
    # -------------------------------
    category_sum = df.groupby("Category")["Amount"].sum()
    top_category = category_sum.idxmax()
    top_amount = category_sum.max()

    insights.append(f"💸 Highest spending is on '{top_category}' (₹ {top_amount})")

    # -------------------------------
    # 2. Average Daily Spending
    # -------------------------------
    daily_spending = df.groupby("Date")["Amount"].sum()
    avg_spending = daily_spending.mean()

    insights.append(f"📊 Average daily spending is ₹ {round(avg_spending, 2)}")

    # -------------------------------
    # 3. Unusual Spending Detection
    # -------------------------------
    threshold = avg_spending * 2
    high_spending_days = daily_spending[daily_spending > threshold]

    if not high_spending_days.empty:
        insights.append("⚠️ Unusual high spending detected on:")
        for date, amount in high_spending_days.items():
            insights.append(f"   - {date.date()} (₹ {amount})")
    else:
        insights.append("✅ No unusual spending patterns detected")

    # -------------------------------
    # 4. Budget Warning (Simple Rule)
    # -------------------------------
    total_spending = df["Amount"].sum()

    if total_spending > 5000:
        insights.append("🚨 You have crossed ₹5000 total spending. Consider reviewing expenses.")
    else:
        insights.append("👍 Spending is within a healthy range.")

    return insights