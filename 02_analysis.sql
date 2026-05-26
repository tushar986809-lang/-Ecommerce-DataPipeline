create database ECOMMERCE;

USE ecommerce;
SELECT * FROM sales_data LIMIT 10;
-- Exploratory SQL Queries
-- Total Revenue

SELECT SUM(total) AS total_revenue FROM sales_data;
-- Orders by Category


SELECT category, COUNT(*) AS total_orders, SUM(total) AS revenue
FROM sales_data
GROUP BY category;
-- Payment Method Distribution
SELECT payment_method, COUNT(*) AS total_orders
FROM sales_data
GROUP BY payment_method;

-- Top 5 Customers


SELECT customer_name, SUM(total) AS spend
FROM sales_data
GROUP BY customer_name
ORDER BY spend DESC
LIMIT 5;
-- Monthly Sales Trend

SELECT DATE_FORMAT(order_date, '%Y-%m') AS month, SUM(total) AS monthly_sales
FROM sales_data
GROUP BY month
ORDER BY month;