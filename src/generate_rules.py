
import pandas as pd
from pathlib import Path
from mlxtend.frequent_patterns import fpgrowth, association_rules

BASE_DIR = Path(__file__).resolve().parent.parent

# Load basket matrix
basket = pd.read_csv(
    BASE_DIR / "dataset" / "basket_matrix.csv",
    index_col=0,
    low_memory=False
).astype(bool)

# Generate frequent itemsets
frequent_itemsets = fpgrowth(
    basket,
    min_support=0.01,
    use_colnames=True
)

print("Frequent itemsets:", len(frequent_itemsets))

# Generate association rules
rules = association_rules(
    frequent_itemsets,
    metric="confidence",
    min_threshold=0.6
)

# Keep rules with lift greater than 1.2
rules = rules[rules["lift"] > 1.2]

# Sort by lift
rules = rules.sort_values(
    by="lift",
    ascending=False
)

# Save rules
output_file = BASE_DIR / "outputs" / "association_rules.csv"
rules.to_csv(output_file, index=False)

print("\nAssociation rules generated!")
print("Rules found:", len(rules))

print("\nTop 10 association rules:")
print(
    rules[
        ["antecedents", "consequents", "support",
         "confidence", "lift"]
    ].head(10).to_string(index=False)
)

print("\nSaved to:", output_file)
