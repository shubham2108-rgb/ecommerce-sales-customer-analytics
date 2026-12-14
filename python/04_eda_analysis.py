import pandas as pd
import os

# Dataset folder
DATA_PATH = "dataset_ecommerce"

# Load datasets
orders = pd.read_csv(os.path.join(DATA_PATH, "olist_orders_dataset.csv"))
customers = pd.read_csv(os.path.join(DATA_PATH, "olist_customers_dataset.csv"))
items = pd.read_csv(os.path.join(DATA_PATH, "olist_order_items_dataset.csv"))
payments = pd.read_csv(os.path.join(DATA_PATH, "olist_order_payments_dataset.csv"))
reviews = pd.read_csv(os.path.join(DATA_PATH, "olist_order_reviews_dataset.csv"))
products = pd.read_csv(os.path.join(DATA_PATH, "olist_products_dataset.csv"))
sellers = pd.read_csv(os.path.join(DATA_PATH, "olist_sellers_dataset.csv"))

datasets = {
    "Orders": orders,
    "Customers": customers,
    "Order Items": items,
    "Payments": payments,
    "Reviews": reviews,
    "Products": products,
    "Sellers": sellers
}

# Dataset overview
print("\n========== DATASET OVERVIEW ==========")

for name, df in datasets.items():
    print(f"\n{name}")
    print("Rows and Columns:", df.shape)
    print("Duplicate Rows:", df.duplicated().sum())
    print("Missing Values:")
    print(df.isnull().sum()[df.isnull().sum() > 0])

# Order status analysis
print("\n========== ORDER STATUS ==========")
print(orders["order_status"].value_counts())

# Payment type analysis
print("\n========== PAYMENT TYPE ==========")
print(payments["payment_type"].value_counts())

# Review score analysis
print("\n========== REVIEW SCORE ==========")
print(reviews["review_score"].value_counts().sort_index())

print("\nEDA basic checks completed.")





