/*
===============================================================================
                    RETAIL INVENTORY ANALYTICS PROJECT
                            INVENTORY ANALYSIS
===============================================================================

Description:
This SQL script analyzes inventory levels across different business dimensions,
including categories, stores, regions, and products to identify inventory
distribution patterns.

Objectives:
1. Analyze the overall distribution of inventory levels.
2. Compare inventory across product categories.
3. Identify stores holding the highest inventory.
4. Compare inventory levels across regions.
5. Identify the top products with the highest inventory.

===============================================================================
*/

-- ============================================================================
-- 1. Inventory Distribution
-- Business Question :
-- What is the overall distribution of inventory levels. 
--
-- Purpose: 
-- Understand how to inventory is distributed.
-- ============================================================================

SELECT Inventory_Level
FROM retail_store_inventory;


-- ============================================================================
-- 2. Inventory by Category
-- Business Question:
-- Which product categories hold the highest inventory?
--
-- Purpose:
-- Compare inventory levels across categories to identify heavily stocked
-- product groups.
-- ============================================================================

SELECT
    Category,
    SUM(Inventory_Level) AS Total_Inventory
FROM retail_store_inventory
GROUP BY Category
ORDER BY Total_Inventory DESC;


-- ============================================================================
-- 3. Inventory by Store
-- Business Question:
-- Which stores hold the highest inventory?
--
-- Purpose:
-- Compare inventory levels across stores to identify heavily stocked locations.
-- ============================================================================

SELECT 
    Store_ID, 
    SUM(Inventory_Level) AS Total_Inventory 
FROM retail_store_inventory 
GROUP BY Store_ID 
ORDER BY Total_Inventory DESC;


-- ============================================================================
-- 4. Inventory by Region
-- Business Question:
-- Which region hold the highest inventory?
--
-- Purpose: 
-- Compare inventory level across regions to identify heavily stocked regions.
-- ============================================================================

SELECT 
    Region, 
    SUM(Inventory_Level) AS Total_Inventory 
FROM retail_store_inventory 
GROUP BY Region 
ORDER BY Total_Inventory DESC; 


-- ============================================================================
-- 5. Inventory by Product
-- Business Question:
-- Which product hold the highest inventory?
--
-- Purpose: 
-- Identify the top 10 products with the highest inventory levels.
-- ============================================================================

SELECT TOP 10
    Product_ID, 
    SUM(Inventory_Level) AS Total_Inventory 
FROM retail_store_inventory 
GROUP BY Product_ID 
ORDER BY Total_Inventory DESC; 


-- ============================================================================
-- End of Inventory Analysis
-- ============================================================================