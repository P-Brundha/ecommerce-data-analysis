import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN_PATH = os.path.join(BASE_DIR, "data", "cleaned")
OUTPUT_PATH = os.path.join(BASE_DIR, "outputs")

os.makedirs(OUTPUT_PATH, exist_ok=True)

# Load cleaned data
orders = pd.read_csv(os.path.join(CLEAN_PATH, "orders_cleaned.csv"))
payments = pd.read_csv(os.path.join(CLEAN_PATH, "payments_cleaned.csv"))
customers = pd.read_csv(os.path.join(CLEAN_PATH, "customers_cleaned.csv"))

# -------------------------
# 1. Monthly Order Trend
# -------------------------
orders["order_month"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
).dt.to_period("M")

monthly_orders = orders.groupby("order_month").size()

monthly_orders.plot(kind="line", title="Monthly Order Trend")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_PATH, "monthly_orders.png"))
plt.close()

# -------------------------
# 2. Payment Type Distribution
# -------------------------
payment_type_count = payments["payment_type"].value_counts()

payment_type_count.plot(kind="bar", title="Payment Method Distribution")
plt.xlabel("Payment Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_PATH, "payment_methods.png"))
plt.close()

# -------------------------
# 3. Delivery Time Analysis
# -------------------------
orders["delivery_days"].dropna().plot(
    kind="hist", bins=30, title="Delivery Time Distribution"
)
plt.xlabel("Days")
plt.ylabel("Orders")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_PATH, "delivery_days.png"))
plt.close()

# -------------------------
# 4. Order Status Distribution
# -------------------------
order_status_count = orders["order_status"].value_counts()

order_status_count.plot(kind="bar", title="Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_PATH, "order_status.png"))
plt.close()

# -------------------------
# 5. Average Delivery Time
# -------------------------
avg_delivery_time = orders["delivery_days"].mean()

print("Average Delivery Time (days):", round(avg_delivery_time, 2))

# -------------------------
# 6. Customer Segmentation by Orders
# -------------------------
orders_per_customer = orders.groupby("customer_id").size()

orders_per_customer.plot(
    kind="hist", bins=30, title="Orders per Customer Distribution"
)
plt.xlabel("Number of Orders")
plt.ylabel("Customers")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_PATH, "orders_per_customer.png"))
plt.close()

# -------------------------
# 7. Top 10 Customers by Orders
# -------------------------
top_customers = orders["customer_id"].value_counts().head(10)

top_customers.plot(kind="bar", title="Top 10 Customers by Orders")
plt.xlabel("Customer ID")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_PATH, "top_customers.png"))
plt.close()


# -------------------------
# 8. Revenue Distribution
# -------------------------
total_revenue = payments["payment_value"].sum()
avg_order_value = payments["payment_value"].mean()

print("Total Revenue:", round(total_revenue, 2))
print("Average Order Value:", round(avg_order_value, 2))

payments["payment_value"].plot(
    kind="hist", bins=30, title="Order Value Distribution"
)
plt.xlabel("Order Value")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_PATH, "order_value_distribution.png"))
plt.close()

# -------------------------
# 9. Monthly Revenue Trend
# -------------------------
payments["order_month"] = pd.to_datetime(
    payments["payment_sequential"], errors="coerce"
)

monthly_revenue = payments.groupby("order_month")["payment_value"].sum()

monthly_revenue.plot(kind="line", title="Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_PATH, "monthly_revenue.png"))
plt.close()

# -------------------------
# 9. Monthly Revenue Trend (Correct)
# -------------------------
order_payments = payments.merge(
    orders[["order_id", "customer_id", "order_purchase_timestamp"]],
    on="order_id",
    how="left"
)


order_payments["order_month"] = pd.to_datetime(
    order_payments["order_purchase_timestamp"]
).dt.to_period("M")

monthly_revenue = order_payments.groupby("order_month")["payment_value"].sum()

monthly_revenue.plot(kind="line", title="Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_PATH, "monthly_revenue.png"))
plt.close()

# -------------------------
# 10. Customer Lifetime Value (CLV)
# -------------------------
customer_revenue = order_payments.groupby("customer_id")["payment_value"].sum()

customer_revenue.plot(
    kind="hist", bins=30, title="Customer Lifetime Value Distribution"
)
plt.xlabel("Total Spend per Customer")
plt.ylabel("Customers")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_PATH, "customer_lifetime_value.png"))
plt.close()

print("📊 EDA completed. Charts saved in outputs folder.")
