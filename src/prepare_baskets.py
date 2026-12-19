
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
df = pd.read_csv(
    BASE_DIR / "dataset" / "Online_Retail_Cleaned.csv"
)

# Focus on UK transactions for the initial analysis
df = df[df["Country"] == "United Kingdom"].copy()

# Group invoice and product combinations
basket = (
    df.groupby(["InvoiceNo", "Description"])["Quantity"]
    .sum()
    .unstack(fill_value=0)
)

# Convert quantities into binary values
basket = (basket > 0).astype(int)

# Save basket matrix
output_file = BASE_DIR / "dataset" / "basket_matrix.csv"
basket.to_csv(output_file)

print("Basket matrix created successfully!")
print("Shape:", basket.shape)
print("\nFirst 5 rows:")
print(basket.head())

print("\nSaved to:", output_file)
