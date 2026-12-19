import pandas as pd

rules = pd.read_csv("outputs/recommendation_rules.csv")

top_rules = rules.sort_values(
    by="lift",
    ascending=False
).head(10)

print(
    top_rules[
        ["antecedents", "consequents",
         "support", "confidence", "lift"]
    ].to_string(index=False)
)