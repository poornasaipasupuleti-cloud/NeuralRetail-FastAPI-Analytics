import pandas as pd
import plotly.express as px

df = pd.read_csv("data/Online_Retail.csv")

df = df.dropna(subset=["Description"])

df["Revenue"] = df["Quantity"] * df["UnitPrice"]
def top_selling_products():

    top_products = (
        df.groupby("Description")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    return top_products
def top_revenue_products():

    revenue_products = (
        df.groupby("Description")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    return revenue_products
def total_products():

    return df["Description"].nunique()
def total_product_revenue():

    return round(
        df["Revenue"].sum(),
        2
    )
def average_product_revenue():

    revenue = (
        df.groupby("Description")["Revenue"]
        .sum()
    )

    return round(
        revenue.mean(),
        2
    )
def product_revenue_chart():

    revenue_products = top_revenue_products()

    fig = px.bar(
        revenue_products,
        x="Description",
        y="Revenue",
        title="Top Revenue Products",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Product",
        yaxis_title="Revenue",
        xaxis_tickangle=-45
    )

    return fig.to_html(full_html=False)
def abc_analysis():

    product_rev = (
        df.groupby("Description")["Revenue"]
        .sum()
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )

    product_rev["CumulativeRevenue"] = (
        product_rev["Revenue"].cumsum()
    )

    total_rev = product_rev["Revenue"].sum()

    product_rev["CumulativePercent"] = (
        product_rev["CumulativeRevenue"] / total_rev * 100
    )

    def classify(x):

        if x <= 80:
            return "A"

        elif x <= 95:
            return "B"

        else:
            return "C"

    product_rev["Category"] = (
        product_rev["CumulativePercent"]
        .apply(classify)
    )

    return product_rev
def abc_counts():

    abc = abc_analysis()

    return (
        abc["Category"]
        .value_counts()
        .reset_index()
    )

