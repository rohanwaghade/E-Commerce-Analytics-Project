
-- Total Revenue
SELECT SUM(revenue) AS total_revenue
FROM ecommerce_sales;

-- Top Selling Products
SELECT product_name, SUM(quantity) AS total_quantity
FROM ecommerce_sales
GROUP BY product_name
ORDER BY total_quantity DESC;

-- Revenue by City
SELECT city, SUM(revenue) AS city_revenue
FROM ecommerce_sales
GROUP BY city
ORDER BY city_revenue DESC;

-- Average Customer Rating
SELECT AVG(rating) AS avg_rating
FROM ecommerce_sales;

-- Monthly Sales Trend
SELECT strftime('%Y-%m', order_date) AS month,
       SUM(revenue) AS monthly_revenue
FROM ecommerce_sales
GROUP BY month
ORDER BY month;
