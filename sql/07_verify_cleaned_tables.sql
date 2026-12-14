USE ecommerce_analytics;

SELECT 'cleaned_customers' AS table_name, COUNT(*) AS total_rows
FROM cleaned_customers
UNION ALL
SELECT 'cleaned_geolocation', COUNT(*) FROM cleaned_geolocation
UNION ALL
SELECT 'cleaned_order_items', COUNT(*) FROM cleaned_order_items
UNION ALL
SELECT 'cleaned_payments', COUNT(*) FROM cleaned_payments
UNION ALL
SELECT 'cleaned_reviews', COUNT(*) FROM cleaned_reviews
UNION ALL
SELECT 'cleaned_orders', COUNT(*) FROM cleaned_orders
UNION ALL
SELECT 'cleaned_products', COUNT(*) FROM cleaned_products
UNION ALL
SELECT 'cleaned_sellers', COUNT(*) FROM cleaned_sellers
UNION ALL
SELECT 'cleaned_category_translation', COUNT(*) FROM cleaned_category_translation;