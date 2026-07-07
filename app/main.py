from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from app.analytics import (
    executive_dashboard,
    country_revenue,
    monthly_revenue,
    country_revenue_chart,
    monthly_revenue_chart
)

from app.customer_analytics import *
from app.product_analytics import *
from app.sales_analytics import (
    total_customers,
    repeat_customers,
    retention_rate,
    at_risk_customers,
    sales_monthly_chart,
    daily_sales_chart,
    customer_type_chart
)

app = FastAPI()
app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

templates = Jinja2Templates(directory="app/templates")


@app.get("/")
def dashboard(request: Request):

    data = executive_dashboard()

    country_chart = country_revenue_chart()

    monthly_chart = monthly_revenue_chart()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "data": data,
            "country_chart": country_chart,
            "monthly_chart": monthly_chart
        }
    )


@app.get("/country")
def country():
    return country_revenue()


@app.get("/monthly")
def monthly():
    return monthly_revenue()


@app.get("/customers")
def customers(request: Request):

    customers_count = total_customers()

    avg_revenue = average_revenue_per_customer()

    segments = segment_counts()

    top = top_customers()

    clv = customer_lifetime_value()

    top_clv = top_clv_customers()

    segment_img = segment_chart()

    top_chart = top_customer_chart()

    return templates.TemplateResponse(
        request=request,
        name="customer.html",
        context={
            "customers_count": customers_count,
            "avg_revenue": avg_revenue,
            "segments": segments,
            "top_customers": top.to_dict(orient="records"),
            "clv": clv,
            "top_clv": top_clv.to_dict(orient="records"),
            "segment_img": segment_img,
            "top_chart": top_chart
        }
    )
@app.get("/products")
def products(request: Request):

    total_prod = total_products()

    total_rev = total_product_revenue()

    avg_rev = average_product_revenue()

    top_products = top_selling_products()

    revenue_products = top_revenue_products()

    revenue_chart = product_revenue_chart()

    abc = abc_counts()

    return templates.TemplateResponse(
        request=request,
        name="product.html",
        context={
            "total_prod": total_prod,
            "total_rev": total_rev,
            "avg_rev": avg_rev,
            "top_products": top_products.to_dict(orient="records"),
            "revenue_products": revenue_products.to_dict(orient="records"),
            "revenue_chart": revenue_chart,
            "abc": abc.to_dict(orient="records")

        }
    )
@app.get("/sales")
def sales(request: Request):

    total = total_customers()

    repeat = repeat_customers()

    retention = retention_rate()

    risk = at_risk_customers()

    monthly_chart = sales_monthly_chart()

    daily_chart = daily_sales_chart()

    customer_chart = customer_type_chart()

    return templates.TemplateResponse(
        request=request,
        name="sales.html",
        context={
            "total": total,
            "repeat": repeat,
            "retention": retention,
            "risk": risk.reset_index().to_dict(orient="records"),
            "monthly_chart": monthly_chart,
             "daily_chart": daily_chart,
             "customer_chart": customer_chart
        }
    )








