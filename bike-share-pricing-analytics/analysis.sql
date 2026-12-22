-- MySQL 8; load cleaned_bike_share.csv into bike_share first
SELECT DATE_FORMAT(date,'%Y-%m') AS month, SUM(riders) AS rides, SUM(revenue) AS revenue, SUM(profit) AS profit FROM bike_share GROUP BY 1 ORDER BY 1;
SELECT YEAR(date) AS yr, SUM(revenue) AS revenue FROM bike_share GROUP BY 1 ORDER BY 1;
