
import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load original dataset
input_file = BASE_DIR / "dataset" / "Online Retail.xlsx"
df = pd.read_excel(input_file)

print("Original records:", len(df))

# Remove exact duplicate rows
df = df.drop_duplicates()

# Remove rows with missing product descriptions
df = df.dropna(subset=["Description"])

# Remove cancelled invoices
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

# Keep only valid purchases
df = df[df["Quantity"] > 0]
df = df[df["UnitPrice"] > 0]

# Save cleaned dataset
output_file = BASE_DIR / "dataset" / "Online_Retail_Cleaned.csv"
df.to_csv(output_file, index=False)

print("\nCleaning completed!")
print("Remaining records:", len(df))
print("Records removed:", 541909 - len(df))
print("Unique invoices:", df["InvoiceNo"].nunique())
print("Unique products:", df["StockCode"].nunique())
print("Saved to:", output_file)
