
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, URL
from getpass import getpass

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "processed_data"

# ==========================================
# 2. MYSQL CONNECTION
# ==========================================

password = getpass("Enter MySQL password: ")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=password,
    host="localhost",
    port=3306,
    database="ecommerce_analytics"
)

engine = create_engine(connection_url)

# ==========================================
# 3. CLEANED CSV FILES AND MYSQL TABLES
# ==========================================

csv_files = {
    "cleaned_customers.csv": "cleaned_customers",
    "cleaned_geolocation.csv": "cleaned_geolocation",
    "cleaned_order_items.csv": "cleaned_order_items",
    "cleaned_payments.csv": "cleaned_payments",
    "cleaned_reviews.csv": "cleaned_reviews",
    "cleaned_orders.csv": "cleaned_orders",
    "cleaned_products.csv": "cleaned_products",
    "cleaned_sellers.csv": "cleaned_sellers",
    "cleaned_category_translation.csv": "cleaned_category_translation"
}

# ==========================================
# 4. IMPORT CLEANED DATA INTO MYSQL
# ==========================================

import_summary = []

try:

    for file_name, table_name in csv_files.items():

        file_path = DATA_DIR / file_name

        print(f"\nImporting: {file_name}")

        if not file_path.exists():
            print(f"File not found: {file_path}")
            continue

        first_chunk = True
        total_rows = 0

        for chunk in pd.read_csv(
            file_path,
            chunksize=10000
        ):

            chunk.to_sql(
                name=table_name,
                con=engine,
                if_exists="replace" if first_chunk else "append",
                index=False,
                chunksize=1000
            )

            total_rows += len(chunk)
            first_chunk = False

        print(f"Successfully imported {total_rows} rows")

        import_summary.append({
            "Table": table_name,
            "Rows Imported": total_rows,
            "Status": "Success"
        })

except Exception as e:

    print("\nImport process stopped due to an error:")
    print(e)

finally:

    engine.dispose()

# ==========================================
# 5. IMPORT SUMMARY
# ==========================================

print("\n========== MYSQL IMPORT SUMMARY ==========")

for item in import_summary:
    print(item)

print("\nCLEANED DATA IMPORT PROCESS COMPLETED!")
