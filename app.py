
import streamlit as st
import pandas as pd
import os
import re

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Market Basket Analysis",
    page_icon="🛒",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM DASHBOARD HEADER
# --------------------------------------------------

st.title("🛒 Market Basket Analysis")
st.markdown(
    "#### Retail Intelligence | Product Association & Recommendation System"
)

st.caption(
    "Discover purchasing patterns, product relationships "
    "and cross-selling opportunities."
)

st.divider()

# --------------------------------------------------
# LOAD ANALYSIS RESULTS
# --------------------------------------------------

rules_path = "outputs/recommendation_rules.csv"
itemsets_path = "outputs/recommendation_itemsets.csv"

network_path = "outputs/charts/product_network.png"
products_chart_path = "outputs/charts/top_10_products.png"
countries_chart_path = "outputs/charts/top_10_countries.png"

if not os.path.exists(rules_path) or not os.path.exists(itemsets_path):
    st.error("Analysis files not found. Run the recommendation engine first.")
    st.stop()

rules = pd.read_csv(rules_path)
itemsets = pd.read_csv(itemsets_path)

# --------------------------------------------------
# ANALYSIS OVERVIEW
# --------------------------------------------------

st.subheader("📊 Analysis Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Association Rules",
    f"{len(rules):,}"
)

col2.metric(
    "Frequent Itemsets",
    f"{len(itemsets):,}"
)

col3.metric(
    "Products Analyzed",
    "4,007"
)

st.divider()

# --------------------------------------------------
# TOP ASSOCIATION RULES
# --------------------------------------------------

st.subheader("🏆 Top Product Association Rules")

top_rules = rules.sort_values(
    by="lift",
    ascending=False
).head(10).copy()

def format_products(value):
    products = re.findall(r"'([^']+)'", str(value))
    return ", ".join(products) if products else str(value)

top_rules["antecedents"] = (
    top_rules["antecedents"].apply(format_products)
)

top_rules["consequents"] = (
    top_rules["consequents"].apply(format_products)
)

display_columns = [
    "antecedents",
    "consequents",
    "support",
    "confidence",
    "lift"
]

st.dataframe(
    top_rules[display_columns],
    use_container_width=True,
    hide_index=True
)

st.caption("Top 10 rules ranked by lift.")

st.divider()

# --------------------------------------------------
# PRODUCT RELATIONSHIP NETWORK
# --------------------------------------------------

st.subheader("🔗 Product Relationship Network")

if os.path.exists(network_path):
    st.image(
        network_path,
        caption="Market Basket Analysis - Association Rule Network",
        use_container_width=True
    )
else:
    st.warning("Product network image not found.")

st.divider()

# --------------------------------------------------
# TOP 10 PRODUCTS
# --------------------------------------------------

st.subheader("📈 Top 10 Best-Selling Products")

if os.path.exists(products_chart_path):
    st.image(
        products_chart_path,
        caption="Top 10 Products by Purchase Frequency",
        use_container_width=True
    )
else:
    st.warning("Top products chart not found.")

st.divider()

# --------------------------------------------------
# COUNTRY-WISE ANALYSIS
# --------------------------------------------------

st.subheader("🌍 Country-wise Transaction Analysis")

if os.path.exists(countries_chart_path):
    st.image(
        countries_chart_path,
        caption="Top 10 Countries by Transaction Volume",
        use_container_width=True
    )
else:
    st.warning("Country analysis chart not found.")

st.divider()

# --------------------------------------------------
# PRODUCT RECOMMENDATION EXPLORER
# --------------------------------------------------

st.subheader("🔍 Explore Product Recommendations")

def extract_products(value):
    return re.findall(r"'([^']+)'", str(value))

all_products = set()

for value in rules["antecedents"]:
    all_products.update(extract_products(value))

for value in rules["consequents"]:
    all_products.update(extract_products(value))

product_options = sorted(all_products)

if product_options:

    selected_product = st.selectbox(
        "Select a product to explore its recommendations",
        product_options,
        index=None,
        placeholder="Choose a product..."
    )

    if selected_product:

        recommendations = rules[
            rules["antecedents"].astype(str).str.contains(
                re.escape(selected_product),
                case=False,
                na=False
            )
        ].copy()

        if not recommendations.empty:

            st.success(
                f"Found {len(recommendations)} association rules "
                f"for {selected_product}."
            )

            recommendations = recommendations.sort_values(
                by="lift",
                ascending=False
            )

            recommendations["antecedents"] = (
                recommendations["antecedents"].apply(format_products)
            )

            recommendations["consequents"] = (
                recommendations["consequents"].apply(format_products)
            )

            st.dataframe(
                recommendations[display_columns],
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info(
                "No recommendation rules found with this product "
                "as the antecedent."
            )

st.divider()

# --------------------------------------------------
# ASSOCIATION METRICS EXPLANATION
# --------------------------------------------------

st.subheader("📘 Understanding Association Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### Support")
    st.write(
        "Measures how frequently a product combination "
        "appears across all transactions."
    )

with col2:
    st.markdown("### Confidence")
    st.write(
        "Measures how often the consequent is purchased "
        "when the antecedent is purchased."
    )

with col3:
    st.markdown("### Lift")
    st.write(
        "Measures the strength of an association compared "
        "with independent purchasing."
    )

st.divider()

# --------------------------------------------------
# DOWNLOAD RESULTS
# --------------------------------------------------

st.subheader("📥 Download Analysis Results")

csv_data = rules.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Association Rules (CSV)",
    data=csv_data,
    file_name="market_basket_association_rules.csv",
    mime="text/csv"
)

st.caption(
    "Market Basket Analysis | Product Recommendation System | 2026"
)
