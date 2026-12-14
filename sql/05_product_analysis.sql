--Top 10 products by sales volume
SELECT
    product_id,
    COUNT(*) AS units_sold,
    ROUND(SUM(price), 2) AS total_revenue
FROM olist_order_items_dataset
GROUP BY product_id
ORDER BY units_sold DESC
LIMIT 10;

--Product category performance
SELECT
    COALESCE(t.product_category_name_english,
             p.product_category_name) AS category,
    COUNT(oi.order_item_id) AS units_sold,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM olist_order_items_dataset oi
JOIN olist_products_dataset p
    ON oi.product_id = p.product_id
LEFT JOIN product_category_name_translation t
    ON p.product_category_name = t.product_category_name
GROUP BY category
ORDER BY total_revenue DESC
LIMIT 10;