-- MySQL 8; load cleaned_retail.csv into retail first
SELECT DATE_FORMAT(order_date,'%Y-%m') AS month, SUM(revenue) AS revenue, COUNT(DISTINCT order_id) AS orders FROM retail GROUP BY 1 ORDER BY 1;
SELECT customer_id, DATEDIFF((SELECT MAX(order_date) FROM retail), MAX(order_date))+1 AS recency, COUNT(DISTINCT order_id) AS frequency, SUM(revenue) AS monetary FROM retail GROUP BY customer_id;
