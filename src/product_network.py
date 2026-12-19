import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import ast

# Load data
basket = pd.read_csv(
    "dataset/basket_matrix.csv",
    index_col=0,
    low_memory=False
).astype(bool)

rules = pd.read_csv("outputs/association_rules.csv")

# Select top 20 rules
rules = rules.sort_values(
    by="lift",
    ascending=False
).head(20)


def extract_products(value):
    parsed = ast.parse(value, mode="eval").body

    if isinstance(parsed, ast.Call):
        parsed = parsed.args[0]

    return [item.value for item in parsed.elts]


G = nx.DiGraph()

# Build rule network
# Build rule network
for i, rule in rules.iterrows():
    rule_id = f"Rule {i + 1}"

    antecedents = extract_products(rule["antecedents"])
    consequents = extract_products(rule["consequents"])

    G.add_node(rule_id, node_type="rule")

    for product in antecedents:
        G.add_node(product, node_type="product")
        G.add_edge(product, rule_id, lift=float(rule["lift"]))

    for product in consequents:
        G.add_node(product, node_type="product")
        G.add_edge(rule_id, product, lift=float(rule["lift"]))
# Product popularity
popularity = basket.sum()

product_nodes = [
    node for node, data in G.nodes(data=True)
    if data["node_type"] == "product"
]

rule_nodes = [
    node for node, data in G.nodes(data=True)
    if data["node_type"] == "rule"
]

# Node sizes
sizes = [
    300 + popularity.get(node, 0) * 3
    if node in product_nodes else 250
    for node in G.nodes()
]

# Draw
plt.figure(figsize=(20, 16))

pos = nx.spring_layout(G, seed=42, k=1.5)

nx.draw_networkx_nodes(
    G, pos,
    nodelist=product_nodes,
    node_size=[
        300 + popularity.get(node, 0) * 3
        for node in product_nodes
    ],
    node_color="skyblue"
)

nx.draw_networkx_nodes(
    G, pos,
    nodelist=rule_nodes,
    node_size=250,
    node_color="orange"
)
edge_widths = [
    min(5, max(0.8, G[u][v]["lift"] / 20))
    for u, v in G.edges()
]
nx.draw_networkx_edges(
    G, pos,
    arrows=True,
    arrowsize=12,
    width=edge_widths,
    alpha=0.5
)

nx.draw_networkx_labels(
    G, pos,
    font_size=6
)

plt.title("Market Basket Analysis - Association Rule Network")
plt.axis("off")
plt.tight_layout()

plt.savefig(
    "outputs/charts/product_network.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Network graph saved successfully!")
print("Products:", len(product_nodes))
print("Rules:", len(rule_nodes))
print("Connections:", G.number_of_edges())