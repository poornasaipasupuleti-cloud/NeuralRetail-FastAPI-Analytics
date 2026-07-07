import pandas as pd
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

df = pd.read_csv("data/Online_Retail.csv")

df = df.dropna(subset=["CustomerID"])

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Revenue"] = df["Quantity"] * df["UnitPrice"]
def monthly_revenue_trend():

    monthly = (
        df.groupby(
            df["InvoiceDate"].dt.to_period("M")
        )["Revenue"]
        .sum()
        .reset_index()
    )

    monthly["InvoiceDate"] = (
        monthly["InvoiceDate"]
        .astype(str)
    )

    return monthly
def daily_sales_trend():

    daily = (
        df.groupby(
            df["InvoiceDate"].dt.date
        )["Revenue"]
        .sum()
        .reset_index()
    )

    return daily
def repeat_customers():

    repeat = (
        df.groupby("CustomerID")
        ["InvoiceNo"]
        .nunique()
    )

    return (repeat > 1).sum()
def total_customers():

    return df["CustomerID"].nunique()
def retention_rate():

    repeat = repeat_customers()

    total = total_customers()

    return round(
        repeat / total * 100,
        2
    )
def at_risk_customers():

    snapshot_date = df["InvoiceDate"].max()

    rfm = df.groupby("CustomerID").agg({
        "InvoiceDate":
            lambda x:
            (snapshot_date - x.max()).days,

        "InvoiceNo":
            "nunique",

        "Revenue":
            "sum"
    })

    rfm.columns = [
        "Recency",
        "Frequency",
        "Revenue"
    ]

    risk = rfm[
        (rfm["Recency"] > 100)
        &
        (rfm["Frequency"] < 3)
    ]

    return risk.sort_values(
        "Recency",
        ascending=False
    ).head(20)
def sales_monthly_chart():

    monthly = monthly_revenue_trend()

    plt.figure(figsize=(10,5))

    plt.plot(
        monthly["InvoiceDate"],
        monthly["Revenue"]
    )

    plt.title("Monthly Revenue Trend")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        "app/static/monthly_sales.png"
    )

    plt.close()

    return "/static/monthly_sales.png"
def daily_sales_chart():

    daily = daily_sales_trend()

    plt.figure(figsize=(12, 5))

    plt.plot(
        daily["InvoiceDate"],
        daily["Revenue"]
    )

    plt.title("Daily Sales Trend")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        "app/static/daily_sales.png"
    )

    plt.close()

    return "/static/daily_sales.png"
def customer_type_chart():

    repeat = repeat_customers()

    total = total_customers()

    one_time = total - repeat

    plt.figure(figsize=(6,6))

    plt.pie(
        [repeat, one_time],
        labels=[
            "Repeat",
            "One-Time"
        ],
        autopct="%1.1f%%"
    )

    plt.title(
        "Customer Type Distribution"
    )

    plt.savefig(
        "app/static/customer_type.png"
    )

    plt.close()

    return "/static/customer_type.png"
