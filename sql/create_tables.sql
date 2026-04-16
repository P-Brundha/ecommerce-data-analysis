CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    customer_unique_id TEXT,
    customer_zip_code_prefix INTEGER,
    customer_city TEXT,
    customer_state TEXT
);

CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,
    customer_id TEXT,
    order_status TEXT,
    order_purchase_timestamp TEXT,
    order_delivered_customer_date TEXT,
    delivery_days INTEGER
);

CREATE TABLE payments (
    order_id TEXT,
    payment_type TEXT,
    payment_value REAL
);

CREATE TABLE order_items (
    order_id TEXT,
    product_id TEXT,
    seller_id TEXT,
    price REAL,
    freight_value REAL
);

CREATE TABLE products (
    product_id TEXT PRIMARY KEY,
    product_category_name_english TEXT
);
