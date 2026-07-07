import pandas as pd
import plotly.express as px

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

    fig = px.line(
        monthly,
        x="InvoiceDate",
        y="Revenue",
        title="Monthly Revenue Trend",
        markers=True
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Revenue"
    )

    return fig.to_html(full_html=False)
def daily_sales_chart():

    daily = daily_sales_trend()

    fig = px.line(
        daily,
        x="InvoiceDate",
        y="Revenue",
        title="Daily Sales Trend"
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Revenue"
    )

    return fig.to_html(full_html=False)
def customer_type_chart():

    repeat = repeat_customers()

    total = total_customers()

    one_time = total - repeat

    customer_df = pd.DataFrame({
        "Customer Type": ["Repeat", "One-Time"],
        "Customers": [repeat, one_time]
    })

    fig = px.pie(
        customer_df,
        names="Customer Type",
        values="Customers",
        title="Customer Type Distribution",
        hole=0.4
    )

    fig.update_traces(textinfo="percent+label")

    return fig.to_html(full_html=False)
