import pandas as pd
import time
from mlxtend.frequent_patterns import fpgrowth

# Load basket matrix
basket = pd.read_csv(
    "dataset/basket_matrix.csv",
    index_col=0
).astype(bool)

support_values = [0.01, 0.05]

for support in support_values:
    start = time.time()

    frequent_itemsets = fpgrowth(
        basket,
        min_support=support,
        use_colnames=True
    )

    end = time.time()

    print("\nMinimum Support:", support)
    print("Frequent Itemsets:", len(frequent_itemsets))
    print("Execution Time:", round(end - start, 2), "seconds")

    frequent_itemsets.to_csv(
        f"outputs/frequent_itemsets_support_{support}.csv",
        index=False
    )