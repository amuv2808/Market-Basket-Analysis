
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "dataset" / "Online_Retail_Cleaned.csv")

# Top 10 products by quantity sold
top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("TOP 10 BEST-SELLING PRODUCTS")
print(top_products)

# Top 10 products by number of invoices
top_invoices = (
    df.groupby("Description")["InvoiceNo"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 MOST FREQUENTLY PURCHASED PRODUCTS")
print(top_invoices)

# Top 10 countries by number of invoices
top_countries = (
    df.groupby("Country")["InvoiceNo"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 COUNTRIES BY TRANSACTIONS")
print(top_countries)
