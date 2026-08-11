SELECT * FROM public.customers
ORDER BY customer_id ASC 

--What is the total sales revenue per store?
SELECT
    s.store_id,
    s.city,
    s.address,
    COUNT(o.order_id)   AS total_orders,
    SUM(o.total_amount) AS total_revenue
FROM stores s
LEFT JOIN orders o ON s.store_id = o.store_id
GROUP BY s.store_id, s.city, s.address
ORDER BY total_revenue DESC; 

--Who are the top 10 most valuable customers (by total spending)?

SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    COUNT(o.order_id)   AS total_orders,
    SUM(o.total_amount) AS total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.first_name, c.last_name, c.email
ORDER BY total_spent DESC
LIMIT 10;

--What is the most popular menu item (by quantity sold) across all stores?
SELECT
    mi.item_id,
    mi.name,
    mi.category,
    SUM(oi.quantity)                 AS total_quantity_sold,
    SUM(oi.quantity * oi.unit_price) AS total_revenue_generated
FROM menu_items mi
JOIN order_items oi ON mi.item_id = oi.item_id
GROUP BY mi.item_id, mi.name, mi.category
ORDER BY total_quantity_sold DESC
LIMIT 10;
--What is the average order value?
SELECT
    ROUND(AVG(total_amount), 2) AS average_order_value,
    ROUND(MIN(total_amount), 2) AS min_order_value,
    ROUND(MAX(total_amount), 2) AS max_order_value,
    COUNT(*)                    AS total_orders
FROM orders;

--What are the busiest hours of the day for orders (e.g., 5 PM, 6 PM)?
SELECT
    EXTRACT(HOUR FROM order_timestamp)::INT AS hour_of_day,
    COUNT(*)                                AS order_count,
    ROUND(SUM(total_amount), 2)             AS revenue_in_hour
FROM orders
GROUP BY hour_of_day
ORDER BY order_count DESC;
