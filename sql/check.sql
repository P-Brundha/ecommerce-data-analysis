-- Total customers
SELECT COUNT(*) AS total_customers FROM customers;

-- Total orders
SELECT COUNT(*) AS total_orders FROM orders;

-- Total products
SELECT COUNT(*) AS total_products FROM products;

SELECT order_status, COUNT(*) AS total
FROM orders
GROUP BY order_status;


SELECT
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM payments;

SELECT
    strftime('%Y-%m', order_purchase_timestamp) AS month,
    COUNT(DISTINCT order_id) AS total_orders
FROM orders
GROUP BY month
ORDER BY month;

SELECT
    p.product_category_name,
    COUNT(oi.product_id) AS total_sold
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY total_sold DESC
LIMIT 10;

SELECT
    COUNT(DISTINCT customer_id) AS repeat_customers
FROM orders
GROUP BY customer_id
HAVING COUNT(order_id) > 1;

SELECT
    payment_type,
    COUNT(*) AS usage_count
FROM payments
GROUP BY payment_type;
