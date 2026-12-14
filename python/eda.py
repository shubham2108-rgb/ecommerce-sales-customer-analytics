
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned orders
orders = pd.read_csv(
    "processed_data/cleaned_orders.csv"
)

# Order status distribution
status_counts = orders["order_status"].value_counts()

print("Order Status Distribution:")
print(status_counts)

# Calculate percentage
status_percentage = (
    orders["order_status"].value_counts(normalize=True) * 100
)

print("\nOrder Status Percentage:")
print(status_percentage.round(2))

# Visualize
plt.figure(figsize=(10, 5))

status_counts.plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
