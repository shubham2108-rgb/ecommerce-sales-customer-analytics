
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================
# 1. DEFINE PROJECT PATHS
# ==========================================

DATA_PATH = "processed_data"
OUTPUT_PATH = "reports"

os.makedirs(OUTPUT_PATH, exist_ok=True)

sns.set_theme(style="whitegrid")


# ==========================================
# 2. LOAD CLEANED DATASETS
# ==========================================

orders = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_orders.csv")
)

items = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_order_items.csv")
)

payments = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_payments.csv")
)

reviews = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_reviews.csv")
)

customers = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_customers.csv")
)

products = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_products.csv")
)

sellers = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_sellers.csv")
)

geolocation = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_geolocation.csv")
)

category_translation = pd.read_csv(
    os.path.join(DATA_PATH, "cleaned_category_translation.csv")
)

print("All cleaned datasets loaded successfully.")


# ==========================================
# 3. CONVERT DATE COLUMNS
# ==========================================

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"],
    errors="coerce"
)


# ==========================================
# 4. MONTHLY REVENUE TREND
# ==========================================

# Consider only delivered orders

delivered_orders = orders[
    orders["order_status"] == "delivered"
].copy()

# Merge delivered orders with order items

monthly_orders = delivered_orders.merge(
    items,
    on="order_id",
    how="inner"
)

# Extract year and month

monthly_orders["month"] = (
    monthly_orders["order_purchase_timestamp"]
    .dt.to_period("M")
)

# Calculate monthly revenue using item price

monthly_revenue = (
    monthly_orders.groupby("month")["price"]
    .sum()
    .reset_index()
)

monthly_revenue["month"] = (
    monthly_revenue["month"].astype(str)
)

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=monthly_revenue,
    x="month",
    y="price",
    marker="o"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_PATH, "monthly_revenue.png"),
    dpi=300
)

plt.close()


# ==========================================
# 5. ORDER STATUS DISTRIBUTION
# ==========================================

status_counts = (
    orders["order_status"].value_counts()
)

# Horizontal Bar Chart

plt.figure(figsize=(10, 6))

status_counts.sort_values().plot(
    kind="barh",
    edgecolor="black"
)

plt.title("Order Status Distribution")
plt.xlabel("Number of Orders")
plt.ylabel("Order Status")

plt.xscale("log")
plt.grid(axis="x", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_PATH, "order_status_bar.png"),
    dpi=300
)

plt.close()


# Donut Chart

plt.figure(figsize=(9, 7))

plt.pie(
    status_counts,
    labels=status_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={
        "width": 0.4,
        "edgecolor": "white"
    }
)

plt.title("Order Status Percentage Distribution")

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_PATH, "order_status_donut.png"),
    dpi=300
)

plt.close()


# ==========================================
# 6. PAYMENT METHOD DISTRIBUTION
# ==========================================

payment_counts = (
    payments["payment_type"].value_counts()
)

plt.figure(figsize=(9, 6))

sns.barplot(
    x=payment_counts.index,
    y=payment_counts.values
)

plt.title("Payment Method Distribution")
plt.xlabel("Payment Method")
plt.ylabel("Number of Payments")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_PATH, "payment_methods.png"),
    dpi=300
)

plt.close()


# ==========================================
# 7. CUSTOMER REVIEW SCORE DISTRIBUTION
# ==========================================

review_counts = (
    reviews["review_score"].value_counts().sort_index()
)

plt.figure(figsize=(8, 6))

sns.barplot(
    x=review_counts.index,
    y=review_counts.values
)

plt.title("Customer Review Score Distribution")
plt.xlabel("Review Score")
plt.ylabel("Number of Reviews")

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_PATH, "review_scores.png"),
    dpi=300
)

plt.close()


# ==========================================
# 8. FINAL SUMMARY
# ==========================================

print("\n========== VISUALIZATION SUMMARY ==========")

print("Total Orders:", len(orders))

print("Delivered Orders:", len(delivered_orders))

print("Total Order Items:", len(items))

print("Total Payments:", len(payments))

print("Total Reviews:", len(reviews))

print("\nGenerated Visualizations:")

print("1. Monthly Revenue Trend")
print("2. Order Status Bar Chart")
print("3. Order Status Donut Chart")
print("4. Payment Method Distribution")
print("5. Customer Review Score Distribution")

print("\nAll visualizations generated successfully.")
print("Charts saved in the reports folder.")
