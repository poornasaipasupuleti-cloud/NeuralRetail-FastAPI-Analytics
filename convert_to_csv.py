import pandas as pd

print("Loading Excel file...")

df = pd.read_excel(
    "data/OnlineRetail.xlsx"
)

print("Rows loaded:", len(df))

df.to_csv(
    "data/Online_Retail.csv",
    index=False
)

print("CSV created successfully!")