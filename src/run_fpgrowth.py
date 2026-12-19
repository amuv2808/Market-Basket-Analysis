
import pandas as pd
import time
from pathlib import Path
from mlxtend.frequent_patterns import fpgrowth

BASE_DIR = Path(__file__).resolve().parent.parent

# Load basket matrix
basket = pd.read_csv(
    BASE_DIR / "dataset" / "basket_matrix.csv",
    index_col=0,
    low_memory=False
)

basket = basket.astype(bool)

print("Basket loaded:", basket.shape)

# Run FP-Growth
start_time = time.time()

frequent_itemsets = fpgrowth(
    basket,
    min_support=0.01,
    use_colnames=True
)

end_time = time.time()

# Sort by support
frequent_itemsets = frequent_itemsets.sort_values(
    by="support",
    ascending=False
)

# Save results
output_file = BASE_DIR / "outputs" / "frequent_itemsets_fpgrowth.csv"
frequent_itemsets.to_csv(output_file, index=False)

print("\nFP-Growth completed!")
print("Minimum support: 0.01")
print("Frequent itemsets found:", len(frequent_itemsets))
print("Execution time:", round(end_time - start_time, 2), "seconds")

print("\nTop 10 frequent itemsets:")
print(frequent_itemsets.head(10))

print("\nResults saved to:", output_file)
