-- Admin Dashboard Analytics Queries

-- 1. Category-wise product count
SELECT category, COUNT(*) AS total_products FROM Product GROUP BY category;

-- 2. Orders grouped by month with totals
SELECT MONTH(order_date) AS month, SUM(total_amount) AS total_sales 
FROM `Order` GROUP BY MONTH(order_date);

-- 3. Max product sold in a month
SELECT p.name, SUM(oi.quantity) AS total_sold, MONTH(o.order_date) AS month
FROM OrderItem oi
JOIN Product p ON oi.product_id = p.product_id
JOIN `Order` o ON oi.order_id = o.order_id
GROUP BY p.name, MONTH(o.order_date)
ORDER BY total_sold DESC LIMIT 1;

-- 4. Min order value
SELECT MIN(total_amount) AS min_order FROM `Order`;

-- 5. Top 5 users with highest spending
SELECT u.name, SUM(o.total_amount) AS total_spent
FROM User u
JOIN `Order` o ON u.user_id = o.user_id
GROUP BY u.user_id
ORDER BY total_spent DESC LIMIT 5;

-- 6. Orders by status
SELECT status, COUNT(*) AS total_orders FROM `Order` GROUP BY status;

-- 7. Revenue per category
SELECT p.category, SUM(oi.price) AS revenue
FROM OrderItem oi
JOIN Product p ON oi.product_id = p.product_id
GROUP BY p.category;

-- 8. Monthly revenue trend
SELECT MONTH(order_date) AS month, SUM(total_amount) AS revenue
FROM `Order` GROUP BY MONTH(order_date);

-- Additional useful queries for enhanced analytics

-- 9. Average order value
SELECT AVG(total_amount) AS avg_order_value FROM `Order`;

-- 10. Products with low stock (less than 20)
SELECT name, stock, category FROM Product WHERE stock < 20;

-- 11. Recent orders (last 7 days)
SELECT o.order_id, u.name, o.total_amount, o.status, o.order_date
FROM `Order` o
JOIN User u ON o.user_id = u.user_id
WHERE o.order_date >= DATE_SUB(CURDATE(), INTERVAL 7 DAY)
ORDER BY o.order_date DESC;

-- 12. Category performance ranking
SELECT p.category, 
       COUNT(oi.order_item_id) AS items_sold,
       SUM(oi.price) AS total_revenue,
       AVG(oi.price) AS avg_price
FROM Product p
LEFT JOIN OrderItem oi ON p.product_id = oi.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;
