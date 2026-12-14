
import pandas as pd
import os

# ==========================================
# 1. DEFINE PATHS
# ==========================================

DATA_PATH = "dataset_ecommerce"
OUTPUT_PATH = "processed_data"

os.makedirs(OUTPUT_PATH, exist_ok=True)


# ==========================================
# 2. DEFINE ALL 9 DATASETS
# ==========================================

file_names = {
    "orders": "olist_orders_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "category_translation": "product_category_name_translation.csv"
}

datasets = {}

for name, file_name in file_names.items():

    file_path = os.path.join(DATA_PATH, file_name)

    datasets[name] = pd.read_csv(
        file_path,
        low_memory=False
    )

print("\n========== DATASETS LOADED ==========")

for name, df in datasets.items():
    print(f"{name}: {df.shape}")


# ==========================================
# 3. CHECK MISSING VALUES BEFORE CLEANING
# ==========================================

print("\n========== MISSING VALUES BEFORE CLEANING ==========")

for name, df in datasets.items():

    print(f"\n{name.upper()}")

    missing = df.isnull().sum()

    print(missing[missing > 0])


# ==========================================
# 4. CONVERT DATE COLUMNS
# ==========================================

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

orders = datasets["orders"]

for col in date_columns:

    if col in orders.columns:

        orders[col] = pd.to_datetime(
            orders[col],
            errors="coerce"
        )

datasets["orders"] = orders

print("\nDate columns converted successfully.")


# ==========================================
# 5. CHECK MISSING ORDER DATES BY STATUS
# ==========================================

print("\n========== MISSING ORDER DATES BY STATUS ==========")

for col in date_columns:

    if col in orders.columns:

        print(f"\n{col}")

        missing_orders = orders[
            orders[col].isnull()
        ]

        if "order_status" in orders.columns:

            print(
                missing_orders["order_status"].value_counts()
            )

        else:
            print("Missing values:", len(missing_orders))


# ==========================================
# 6. REMOVE EXACT DUPLICATE ROWS
# ==========================================

print("\n========== DUPLICATE ROW REMOVAL ==========")

for name, df in datasets.items():

    before = len(df)

    df = df.drop_duplicates().copy()

    after = len(df)

    print(
        f"{name}: Removed {before - after} exact duplicate rows"
    )

    datasets[name] = df


# ==========================================
# 7. REMOVE UNNECESSARY WHITESPACE
# ==========================================

for name, df in datasets.items():

    text_columns = df.select_dtypes(
        include=["object", "string"]
    ).columns

    for col in text_columns:

        df[col] = df[col].apply(
            lambda value: value.strip()
            if isinstance(value, str)
            else value
        )

    datasets[name] = df


# ==========================================
# 8. CLEAN REVIEWS DATASET
# ==========================================

reviews = datasets["reviews"]

# Missing review comments are replaced with empty strings

comment_columns = [
    "review_comment_title",
    "review_comment_message"
]

for col in comment_columns:

    if col in reviews.columns:

        reviews[col] = reviews[col].fillna("")

datasets["reviews"] = reviews


# ==========================================
# 9. CLEAN PRODUCTS DATASET
# ==========================================

products = datasets["products"]

# Replace missing product categories

if "product_category_name" in products.columns:

    products["product_category_name"] = (
        products["product_category_name"].fillna("unknown")
    )

# Do not fill missing product dimensions arbitrarily.
# Missing physical measurements are preserved.

datasets["products"] = products


# ==========================================
# 10. CHECK DUPLICATE IDENTIFIERS
# ==========================================

print("\n========== DUPLICATE IDENTIFIER CHECK ==========")

identifier_columns = {
    "orders": ["order_id"],
    "customers": ["customer_id"],
    "products": ["product_id"],
    "sellers": ["seller_id"]
}

for name, columns in identifier_columns.items():

    df = datasets[name]

    print(f"\n{name.upper()}")

    for col in columns:

        if col in df.columns:

            print(
                f"Duplicate {col}:",
                df[col].duplicated().sum()
            )


# ==========================================
# 11. CHECK MISSING PRODUCT DIMENSIONS
# ==========================================

print("\n========== MISSING PRODUCT DIMENSIONS ==========")

products = datasets["products"]

dimension_columns = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

available_dimensions = [
    col for col in dimension_columns
    if col in products.columns
]

if available_dimensions:

    missing_dimensions = products[
        products[available_dimensions].isnull().any(axis=1)
    ]

    print(missing_dimensions)

    print(
        "\nProducts with missing dimensions:",
        len(missing_dimensions)
    )


# ==========================================
# 12. SAVE ALL CLEANED DATASETS
# ==========================================

output_names = {
    "orders": "cleaned_orders.csv",
    "customers": "cleaned_customers.csv",
    "order_items": "cleaned_order_items.csv",
    "payments": "cleaned_payments.csv",
    "reviews": "cleaned_reviews.csv",
    "products": "cleaned_products.csv",
    "sellers": "cleaned_sellers.csv",
    "geolocation": "cleaned_geolocation.csv",
    "category_translation": "cleaned_category_translation.csv"
}

print("\n========== SAVING CLEANED DATASETS ==========")

for name, df in datasets.items():

    output_file = os.path.join(
        OUTPUT_PATH,
        output_names[name]
    )

    df.to_csv(
        output_file,
        index=False
    )

    print(f"Saved: {output_file}")


# ==========================================
# 13. FINAL DATA QUALITY REPORT
# ==========================================

print("\n========== FINAL DATA QUALITY REPORT ==========")

for name, df in datasets.items():

    print(f"\n========== {name.upper()} ==========")

    print("Shape:", df.shape)

    print("Exact Duplicate Rows:", df.duplicated().sum())

    print("Total Missing Values:", df.isnull().sum().sum())

    missing = df.isnull().sum()

    if missing.sum() > 0:

        print("Missing Values by Column:")
        print(missing[missing > 0])

    else:

        print("No missing values")


# ==========================================
# 14. COMPLETION MESSAGE
# ==========================================

print("\n===================================")
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("Total datasets processed:", len(datasets))
print("Cleaned files saved in:", OUTPUT_PATH)
print("===================================")
