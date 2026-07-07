from app.data_loader import load_data
import pandas as pd
import plotly.express as px


def clean_data():

    df = load_data()

    # Remove missing customers
    df = df.dropna(subset=["CustomerID"])

    # Remove cancelled orders
    df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

    # Remove negative quantities
    df = df[df["Quantity"] > 0]

    # Remove negative prices
    df = df[df["UnitPrice"] > 0]

    # Revenue column
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    return df


def executive_dashboard():

    df = clean_data()

    return {
        "total_revenue": round(df["Revenue"].sum(), 2),
        "total_orders": df["InvoiceNo"].nunique(),
        "total_customers": df["CustomerID"].nunique(),
        "total_products": df["StockCode"].nunique()
    }


def country_revenue():

    df = clean_data()

    country = (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    return country.to_dict()


def monthly_revenue():

    df = clean_data()

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    df["Month"] = (
        df["InvoiceDate"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly = (
        df.groupby("Month")["Revenue"]
        .sum()
    )

    return monthly.to_dict()


def country_revenue_chart():

    df = clean_data()

    country = (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        country,
        x="Country",
        y="Revenue",
        title="Top 10 Countries by Revenue"
    )

    return fig.to_html(full_html=False)


def monthly_revenue_chart():

    df = clean_data()

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    df["Month"] = (
        df["InvoiceDate"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly = (
        df.groupby("Month")["Revenue"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        monthly,
        x="Month",
        y="Revenue",
        title="Monthly Revenue Trend"
    )

    return fig.to_html(full_html=False)