import pandas as pd

data = pd.read_excel("dataset/Online Retail.xlsx")

data["InvoiceNo"] = data["InvoiceNo"].astype("string").str.strip()

data = data.drop_duplicates()
data = data.dropna(subset=["Description"])
data = data[~data["InvoiceNo"].str.startswith("C")]
data = data[data["Quantity"] > 0]
data = data[data["UnitPrice"] > 0]

uk = data[data["Country"] == "United Kingdom"]

print("UK unique invoices:", uk["InvoiceNo"].nunique())

invoice_counts = uk.groupby("InvoiceNo")["Description"].count()

print("\nInvoices with only one product row:")
print(invoice_counts[invoice_counts == 1])