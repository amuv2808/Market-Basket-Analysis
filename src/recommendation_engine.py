from mlxtend.frequent_patterns import association_rules
from mlxtend.frequent_patterns import fpgrowth
import pandas as pd


def load_data(file_path):
    data = pd.read_excel(file_path)

    print("Dataset loaded successfully!")
    print("Original shape:", data.shape)

    return data


def clean_data(data):
    data["InvoiceNo"] = data["InvoiceNo"].astype("string").str.strip()
    data = data.drop_duplicates()
    data = data.dropna(subset=["Description"])

    data = data[~data["InvoiceNo"].astype(str).str.startswith("C")]
    data = data[data["Quantity"] > 0]
    data = data[data["UnitPrice"] > 0]

    print("\nData cleaning completed!")
    print("Cleaned shape:", data.shape)
    print("Unique invoices:", data["InvoiceNo"].nunique())
    print("Unique products:", data["Description"].nunique())

    return data
def prepare_baskets(data):
    data = data[data["Country"] == "United Kingdom"]

    basket = data.groupby(
        ["InvoiceNo", "Description"]
    )["Quantity"].sum().unstack(fill_value=0)

    basket = (basket > 0).astype(int)

    print("\nBasket preparation completed!")
    print("Basket shape:", basket.shape)

    return basket
def find_frequent_itemsets(basket):
    frequent_itemsets = fpgrowth(
        basket.astype(bool),
        min_support=0.01,
        use_colnames=True
    )

    print("\nFP-Growth completed!")
    print("Frequent itemsets:", len(frequent_itemsets))

    frequent_itemsets.to_csv(
        "outputs/recommendation_itemsets.csv",
        index=False
    )

    return frequent_itemsets
def generate_association_rules(frequent_itemsets):
    rules = association_rules(
        frequent_itemsets,
        metric="confidence",
        min_threshold=0.6
    )

    rules = rules[rules["lift"] > 1.2]

    rules = rules.sort_values(
        by="lift",
        ascending=False
    )

    rules.to_csv(
        "outputs/recommendation_rules.csv",
        index=False
    )

    print("\nAssociation rules generated!")
    print("Total rules:", len(rules))

    print("\nTop 5 rules:")
    print(
        rules[
            ["antecedents", "consequents", "support", "confidence", "lift"]
        ].head()
    )

    return rules
if __name__ == "__main__":
    data = load_data("dataset/Online Retail.xlsx")
    cleaned_data = clean_data(data)
    basket = prepare_baskets(cleaned_data)

    basket.to_csv("outputs/recommendation_basket.csv")

    frequent_itemsets = find_frequent_itemsets(basket)

    rules = generate_association_rules(frequent_itemsets)

    print("\nRecommendation engine completed successfully!")