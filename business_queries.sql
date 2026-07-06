-- 1. Total Sales
SELECT SUM(Total_Sales) AS Total_Sales
FROM Sales;

-- 2. Top 5 Products
SELECT Product, SUM(Total_Sales) AS Revenue
FROM Sales
GROUP BY Product
ORDER BY Revenue DESC
LIMIT 5;

-- 3. Sales by Category
SELECT Category, SUM(Total_Sales)
FROM Sales
GROUP BY Category;

-- 4. Total Orders
SELECT COUNT(Order_ID)
FROM Sales;

-- 5. Average Sales
SELECT AVG(Total_Sales)
FROM Sales;