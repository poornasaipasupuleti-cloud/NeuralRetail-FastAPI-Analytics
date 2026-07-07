import pandas as pd
import os
import plotly.express as px

# Load dataset once
df = pd.read_csv("data/Online_Retail.csv")

# Remove rows without CustomerID
df = df.dropna(subset=["CustomerID"])

# Convert date column
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Create Revenue column
df["Revenue"] = df["Quantity"] * df["UnitPrice"]


def total_customers():
    return df["CustomerID"].nunique()


def average_revenue_per_customer():

    customer_revenue = (
        df.groupby("CustomerID")["Revenue"]
        .sum()
    )

    return round(customer_revenue.mean(), 2)


def rfm_analysis():

    snapshot_date = df["InvoiceDate"].max()

    rfm = df.groupby("CustomerID").agg({
        "InvoiceDate": lambda x: (snapshot_date - x.max()).days,
        "InvoiceNo": "nunique",
        "Revenue": "sum"
    })

    rfm.columns = [
        "Recency",
        "Frequency",
        "Monetary"
    ]

    return rfm
def customer_segments():

    rfm = rfm_analysis()

    rfm['R_score'] = pd.qcut(
        rfm['Recency'].rank(method='first'),
        4,
        labels=[4, 3, 2, 1]
    )

    rfm['F_score'] = pd.qcut(
        rfm['Frequency'].rank(method='first'),
        4,
        labels=[1, 2, 3, 4]
    )

    rfm['M_score'] = pd.qcut(
        rfm['Monetary'].rank(method='first'),
        4,
        labels=[1, 2, 3, 4]
    )

    rfm['TotalScore'] = (
        rfm['R_score'].astype(int)
        + rfm['F_score'].astype(int)
        + rfm['M_score'].astype(int)
    )

    return rfm


def segment(score):

    if score >= 10:
        return "Champions"

    elif score >= 7:
        return "Loyal"

    elif score >= 4:
        return "Potential"

    else:
        return "At Risk"


def segment_counts():

    rfm = customer_segments()

    rfm['Segment'] = rfm['TotalScore'].apply(segment)

    return (
        rfm['Segment']
        .value_counts()
        .to_dict()
    )
def top_customers():

    top = (
        df.groupby("CustomerID")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    return top.reset_index()
def customer_lifetime_value():

    clv = (
        df.groupby("CustomerID")["Revenue"]
        .sum()
    )

    return round(clv.mean(), 2)
def top_clv_customers():

    return (
        df.groupby("CustomerID")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )
def segment_chart():

    segments = segment_counts()

    segment_df = pd.DataFrame({
        "Segment": list(segments.keys()),
        "Customers": list(segments.values())
    })

    fig = px.pie(
        segment_df,
        names="Segment",
        values="Customers",
        title="Customer Segment Distribution",
        hole=0.4
    )

    fig.update_traces(textinfo="percent+label")

    return fig.to_html(full_html=False)
def top_customer_chart():

    top = (
        df.groupby("CustomerID")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        top,
        x="CustomerID",
        y="Revenue",
        title="Top 10 Customers by Revenue",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Customer ID",
        yaxis_title="Revenue"
    )

    return fig.to_html(full_html=False)