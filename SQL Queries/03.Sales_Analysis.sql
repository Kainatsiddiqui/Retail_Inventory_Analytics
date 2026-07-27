/*
===============================================================================
                    RETAIL INVENTORY ANALYTICS PROJECT
                             SALES ANALYSIS
===============================================================================

Description:
This SQL script analyzes sales across different business dimensions
including categories, stores, regions, products, discount, trend to identify 
sales patterns.

Objectives:
1. Identify the top-selling products.
2. Compare sales across product categories.
3. Identify the highest-performing stores.
4. Compare sales across regions.
5. Analyse monthly sales trends.
6. Evaluate the impact of discounts on sales.

===============================================================================
*/

-- ============================================================================
-- 1. Sales by Product
-- Business Question:
-- Which product has contributed the most to sales?
--
-- Purpose: 
-- Identify the top 10 products with the highest sales.
-- ============================================================================

SELECT TOP 10
    Product_ID,
    SUM(Units_Sold) AS Total_Units_Sold
FROM retail_store_inventory
GROUP BY Product_ID
ORDER BY Total_Units_Sold DESC;


-- ============================================================================
-- 2. Sales by Category
-- Business Question:
-- Which product categories sold the highest number of units?
--
-- Purpose:
-- Compare units sold across categories to identify the categories that has 
-- contributed the most
-- ============================================================================

SELECT
    Category,
    SUM(Units_Sold) AS Total_Units_Sold
FROM retail_store_inventory
GROUP BY Category
ORDER BY Total_Units_Sold DESC;


-- ============================================================================
-- 3. Sales by Store
-- Business Question:
-- Which stores sold the highest number of units?
--
-- Purpose:
-- Compare total units sold across stores to identify the highest-performing stores.
-- ============================================================================

SELECT
    Store_ID,
    SUM(Units_Sold) AS Total_Units_Sold
FROM retail_store_inventory
GROUP BY Store_ID
ORDER BY Total_Units_Sold DESC;


-- ============================================================================
-- 4. Sales by Region
-- Business Question:
-- Which region sold the highest number of units?
--
-- Purpose: 
-- Compare total units sold across regions to identify the highest-performing regions.
-- ============================================================================

SELECT
    Region,
    SUM(Units_Sold) AS Total_Units_Sold
FROM retail_store_inventory
GROUP BY Region
ORDER BY Total_Units_Sold DESC; 


-- ============================================================================
-- 5. Sales Trend
-- Business Question:
-- How have sales changed over time?
--
-- Purpose: 
-- Analyse monthly sales trends to identify growth, decline, and seasonal patterns.
-- ============================================================================

SELECT
    FORMAT([Date], 'yyyy-MM') AS Year_Month,
    SUM(Units_Sold) AS Total_Units_Sold
FROM retail_store_inventory
WHERE [Date] < '2024-01-01'
GROUP BY FORMAT([Date], 'yyyy-MM')
ORDER BY Year_Month;


-- ============================================================================
-- End of Sales Analysis
-- ============================================================================