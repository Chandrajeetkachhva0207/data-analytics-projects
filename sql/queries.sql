-- Total Sales
SELECT SUM(Sales) AS Total_Sales FROM sales_data;

-- Sales by Region
SELECT Region, SUM(Sales)
FROM sales_data
GROUP BY Region;

-- Top Products
SELECT Product_Name, SUM(Sales) AS Revenue
FROM sales_data
GROUP BY Product_Name
ORDER BY Revenue DESC
LIMIT 10;

-- Profit by Category
SELECT Category, SUM(Profit)
FROM sales_data
GROUP BY Category;
