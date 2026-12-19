**Business Strategy Proposal**



## 1. Executive Summary



This project applies Market Basket Analysis to the UCI Online Retail dataset to identify products frequently purchased together.



The analysis uses transaction preprocessing, Apriori, FP-Growth and association rule mining to discover purchasing relationships.



The final recommendation engine generated 784 association rules using a minimum support threshold of 0.01, minimum confidence of 0.60 and lift greater than 1.2.



## 2. Key Analytical Finding



The strongest association identified was:



\*\*HERB MARKER THYME → HERB MARKER PARSLEY + HERB MARKER ROSEMARY\*\*



\- Support: 1.0933%

\- Confidence: 85.6522%

\- Lift: 74.5588



This indicates a strong purchasing relationship among these products in the analysed transactions.



## 3. Business Recommendation: Product Bundling



The retailer could test a promotional bundle containing HERB MARKER THYME, HERB MARKER PARSLEY and HERB MARKER ROSEMARY.



Suggested implementation:

\- Display the associated products together.

\- Test a complementary-product bundle.

\- Offer the products as recommendations when a customer adds one of them to their basket.

\- Monitor bundle conversion and average order value.



These are proposed strategies to test, not proven improvements in sales.

## 4. Dataset and Scope

This project uses the UCI Online Retail dataset, which contains historical retail transaction records.

The original dataset contains:
- 541,909 transaction records
- 8 columns, including InvoiceNo, StockCode, Description, Quantity, UnitPrice, InvoiceDate, CustomerID and Country
- Transactions from 38 countries

For this analysis, the dataset was cleaned by:
- Removing duplicate records
- Excluding cancelled invoices
- Removing records with missing product descriptions
- Removing transactions with zero or negative quantities
- Removing records with zero or negative unit prices

The analysis focuses on transactions from the United Kingdom to maintain a consistent geographical scope.

After cleaning, the dataset contained 524,878 records. The UK basket matrix contained 18,019 invoices and 4,007 product columns.

The objective is to identify products that are frequently purchased together and use these associations to develop cross-selling and product-bundling strategies.

## 5. Methodology

The project follows a structured data analysis and association rule mining process.

### 5.1 Data Preprocessing
The raw Excel dataset was loaded using Pandas. Duplicate records, cancelled transactions, invalid quantities, invalid prices and missing product descriptions were handled.

### 5.2 Basket Preparation
The cleaned UK transactions were transformed into a basket matrix.

Each row represents an invoice, and each column represents a product. The values were converted into binary format:
- 1 – Product is present in the invoice.
- 0 – Product is absent from the invoice.

### 5.3 Frequent Itemset Mining
Two algorithms were explored:

- Apriori
- FP-Growth

Both algorithms were tested using a minimum support threshold of 0.01 to identify frequently purchased product combinations.

### 5.4 Association Rule Generation
Association rules were generated using the FP-Growth frequent itemsets.

The rules were filtered using:
- Minimum confidence: 0.60
- Minimum lift: greater than 1.20

The resulting rules were sorted in descending order of lift.

### 5.5 Network Visualization
NetworkX and Matplotlib were used to visualize relationships between products and association rules.

Product nodes represent individual products, while rule nodes represent associations. Product popularity influences node size, and lift values influence edge thickness.

## 6. Algorithm Comparison and Performance

Apriori and FP-Growth were compared using the same minimum support threshold of 0.01.

| Metric | Apriori | FP-Growth |
|---|---:|---:|
| Minimum Support | 0.01 | 0.01 |
| Frequent Itemsets | 2,154 | 2,154 |
| Execution Time | 27.10 seconds | 5.38 seconds |

### Observations

- Both algorithms identified the same number of frequent itemsets in this experiment.
- FP-Growth completed the task faster than Apriori.
- FP-Growth took approximately 5 times less execution time.
- This makes FP-Growth a more efficient choice for the current project implementation.

### Support Threshold Experiment

| Minimum Support | Frequent Itemsets | Execution Time |
|---|---:|---:|
| 0.01 | 2,154 | 5.61 seconds |
| 0.05 | 34 | 1.69 seconds |

Increasing the minimum support threshold reduced the number of frequent itemsets significantly. This demonstrates how support threshold selection affects the number of product combinations discovered.

## 7. Association Rule Results

The integrated recommendation engine successfully generated association rules using FP-Growth.

### Final Execution Results

| Metric | Result |
|---|---:|
| Original dataset records | 541,909 |
| Cleaned dataset records | 524,878 |
| UK transactions analysed | 18,019 |
| Products in basket matrix | 4,007 |
| Frequent itemsets generated | 2,156 |
| Association rules generated | 784 |

### Strongest Association Identified

One of the highest-lift rules was:

**Antecedent:** HERB MARKER THYME

**Consequent:** HERB MARKER PARSLEY and HERB MARKER ROSEMARY

| Metric | Value |
|---|---:|
| Support | 0.010933 |
| Confidence | 0.856522 |
| Lift | 74.558769 |

### Interpretation

- Support: Approximately 1.09% of analysed invoices contained all three products.
- Confidence: Approximately 85.65% of invoices containing HERB MARKER THYME also contained the other two products.
- Lift: The products occurred together at a rate approximately 74.56 times what would be expected if their occurrences were independent.

These metrics indicate a strong association in the analysed dataset. However, a high lift value alone does not establish commercial profitability or guarantee increased sales.

## 8. Business Recommendations

Based on the association rules identified, the following strategies are proposed.

### 8.1 Product Bundling

Products with strong associations can be offered together as promotional bundles.

For example, the identified association involving HERB MARKER THYME, HERB MARKER PARSLEY and HERB MARKER ROSEMARY can be tested as a three-product bundle.

### 8.2 Cross-Selling Recommendations

When a customer adds a product to their shopping cart, the system can recommend other products that are frequently purchased with it.

For example, when a customer adds HERB MARKER THYME, the recommendation engine can suggest HERB MARKER PARSLEY and HERB MARKER ROSEMARY.

### 8.3 Store Layout Optimization

Products with strong purchasing associations can be considered for placement near each other in a physical store.

This may improve product visibility and encourage customers to explore complementary products.

### 8.4 Promotional Campaigns

Retailers can design targeted promotional campaigns around frequently purchased product combinations.

Discounts and bundle offers should be tested while considering product margins, inventory availability and customer demand.

### 8.5 Recommendation Widget

The generated association rules can be integrated into an online shopping recommendation widget to display relevant complementary products.

**Important:** These recommendations are proposed strategies based on historical purchasing patterns. Their actual impact on sales and Average Order Value (AOV) must be evaluated through business testing.

## 9. Network Visualization and Findings

A product association network was created using NetworkX and Matplotlib to represent the relationships identified by the association rule mining process.

### Visualization Components

- **Product Nodes:** Represent individual products involved in the selected association rules.
- **Rule Nodes:** Represent individual association rules connecting product groups.
- **Node Size:** Product node size is based on product popularity in the transaction dataset.
- **Edge Thickness:** Represents the lift value of the association, with thicker edges indicating higher lift.

### Observations

- The graph displays the top 20 association rules selected based on lift.
- It contains 6 product nodes, 20 rule nodes and 58 connections.
- The visualization represents relationships between antecedent and consequent product groups.
- It provides a visual way to understand complex associations involving multiple products.

### Business Value

The network graph helps retailers identify groups of products that may be suitable for cross-selling, product bundling and recommendation systems.

The graph is an analytical visualization of historical purchasing patterns, not evidence that the proposed strategies will automatically increase sales.

## 10. Limitations and Considerations

Although the association rule mining process identifies useful purchasing patterns, certain limitations must be considered.

### 10.1 Dataset Limitations
- The analysis uses historical UCI Online Retail data rather than live transactions from a specific retailer.
- The dataset is dominated by UK transactions, so the findings may not apply equally to other markets.
- Product descriptions are taken directly from the dataset and may require validation before commercial use.

### 10.2 Association Rule Limitations
- Association does not imply causation.
- High lift values may occur for products with relatively low individual support.
- The strongest association rules do not necessarily represent the most profitable product combinations.

### 10.3 Business Implementation Considerations
Before implementing recommendations, retailers should consider:
- Product availability and inventory levels.
- Profit margins and discount costs.
- Customer preferences and purchasing behaviour.
- Whether the proposed bundles improve conversion rates and Average Order Value.

### 10.4 Future Improvements
- Test the recommendation engine using more recent transaction data.
- Explore additional geographical markets.
- Develop a real-time recommendation interface.
- Evaluate recommendations through A/B testing.
- Measure changes in conversion rate, bundle sales and Average Order Value.

## 11. Implementation Action Plan

The following steps are proposed for retailers interested in applying the identified associations.

| Phase | Action | Expected Outcome |
|---|---|---|
| 1. Validation | Verify product associations using recent transaction data | Confirm relevance |
| 2. Inventory Check | Check stock availability and product margins | Ensure feasibility |
| 3. Pilot Testing | Introduce selected product bundles | Evaluate customer response |
| 4. Recommendation Integration | Display complementary products in shopping carts | Encourage cross-selling |
| 5. Performance Review | Compare results before and after implementation | Measure business impact |

## 12. Key Performance Indicators (KPIs)

The following metrics can be monitored to evaluate the effectiveness of the proposed strategies.

| KPI | Purpose |
|---|---|
| Average Order Value (AOV) | Measure average customer spending per order |
| Bundle Conversion Rate | Measure how often customers purchase proposed bundles |
| Cross-Sell Conversion Rate | Measure purchases resulting from product recommendations |
| Revenue per Transaction | Track revenue generated per invoice |
| Product Sell-Through Rate | Monitor how effectively bundled products sell |
| Gross Profit Margin | Ensure promotions remain profitable |

These KPIs should be measured during a pilot and compared with a suitable baseline or control group. No improvement is assumed until actual business results are measured.

## 13. Conclusion

This Market Basket Analysis project demonstrates how association rule mining can be used to discover relationships between products purchased together.

Using the UCI Online Retail dataset, the project performed data cleaning, basket preparation, frequent itemset mining and association rule generation.

Apriori and FP-Growth were explored, and FP-Growth demonstrated better execution time in the standalone comparison experiment.

The integrated recommendation engine generated 2,156 frequent itemsets and 784 filtered association rules. The strongest associations were further examined using support, confidence and lift.

A network visualization was also developed to represent product relationships and make complex associations easier to understand.

Based on these findings, product bundling, cross-selling, recommendation widgets and promotional campaigns were proposed as potential business strategies.

Overall, the project demonstrates how historical transaction data can support data-driven retail decisions. Further validation and business testing are necessary to measure the actual impact of these recommendations.



