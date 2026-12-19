
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs" / "charts"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(BASE_DIR / "dataset" / "Online_Retail_Cleaned.csv")

# Top 10 products by quantity sold
top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))
top_products.plot(kind="barh")
plt.title("Top 10 Best-Selling Products")
plt.xlabel("Total Quantity Sold")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_10_products.png", dpi=300)
plt.show()

# Top 10 countries by number of invoices
top_countries = (
    df.groupby("Country")["InvoiceNo"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))
top_countries.plot(kind="barh")
plt.title("Top 10 Countries by Number of Transactions")
plt.xlabel("Number of Invoices")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_10_countries.png", dpi=300)
plt.show()

print("Charts saved successfully in outputs/charts!")
