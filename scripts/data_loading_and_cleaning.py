import pandas as pd
import os

# Get base project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_PATH = os.path.join(BASE_DIR, "data", "raw")
CLEAN_PATH = os.path.join(BASE_DIR, "data", "cleaned")

os.makedirs(CLEAN_PATH, exist_ok=True)

print("RAW PATH:", RAW_PATH)

# Load datasets (CORRECT WAY)
customers = pd.read_csv(os.path.join(RAW_PATH, "olist_customers_dataset.csv"))
orders = pd.read_csv(os.path.join(RAW_PATH, "olist_orders_dataset.csv"))
order_items = pd.read_csv(os.path.join(RAW_PATH, "olist_order_items_dataset.csv"))
payments = pd.read_csv(os.path.join(RAW_PATH, "olist_order_payments_dataset.csv"))
products = pd.read_csv(os.path.join(RAW_PATH, "olist_products_dataset.csv"))
sellers = pd.read_csv(os.path.join(RAW_PATH, "olist_sellers_dataset.csv"))
reviews = pd.read_csv(os.path.join(RAW_PATH, "olist_order_reviews_dataset.csv"))
category_translation = pd.read_csv(
    os.path.join(RAW_PATH, "product_category_name_translation.csv")
)

print("✅ All datasets loaded successfully")

# ---- BASIC CLEANING ----
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

orders["order_delivered_customer_date"] = pd.to_datetime(
    orders["order_delivered_customer_date"], errors="coerce"
)

orders["delivery_days"] = (
    orders["order_delivered_customer_date"]
    - orders["order_purchase_timestamp"]
).dt.days

# Merge product category translation
products = products.merge(
    category_translation,
    on="product_category_name",
    how="left"
)

# ---- SAVE CLEANED FILES ----
customers.to_csv(os.path.join(CLEAN_PATH, "customers_cleaned.csv"), index=False)
orders.to_csv(os.path.join(CLEAN_PATH, "orders_cleaned.csv"), index=False)
order_items.to_csv(os.path.join(CLEAN_PATH, "order_items_cleaned.csv"), index=False)
payments.to_csv(os.path.join(CLEAN_PATH, "payments_cleaned.csv"), index=False)
products.to_csv(os.path.join(CLEAN_PATH, "products_cleaned.csv"), index=False)
sellers.to_csv(os.path.join(CLEAN_PATH, "sellers_cleaned.csv"), index=False)
reviews.to_csv(os.path.join(CLEAN_PATH, "reviews_cleaned.csv"), index=False)

print("🎉 DATA CLEANING COMPLETED SUCCESSFULLY!")
