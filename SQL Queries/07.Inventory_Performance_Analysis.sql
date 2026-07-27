/*
===============================================================================
                    RETAIL INVENTORY ANALYTICS PROJECT
                      INVENTORY PERFORMANCE ANALYSIS
===============================================================================

Description:
This SQL script evaluates inventory performance by comparing inventory levels
with demand forecasts. It identifies inventory turnover, stock shortages,
overstock situations, and replenishment requirements.

Objectives:
1. Measure inventory turnover.
2. Compare inventory levels with forecasted demand.
3. Classify stock status.
4. Identify products requiring replenishment.
5. Identify overstocked products.
6. Compare replenishment requirements across categories.
7. Compare replenishment requirements across stores.
8. Compare replenishment requirements across regions.

===============================================================================
*/

-- ============================================================================
-- 1. Inventory Turnover
-- Business Question:
-- Which product categories have the highest inventory turnover?
--
-- Purpose: 
-- Compare inventory turnover across categories to evaluate inventory efficiency.
-- ============================================================================

WITH turnover_inventory AS (
    SELECT
        Category,
        SUM(Units_Sold) AS Total_Units_Sold,
        SUM(Inventory_Level) AS Total_Inventory_Level
    FROM retail_store_inventory
    GROUP BY Category
) SELECT
        Category,
        CAST(Total_Units_Sold AS FLOAT) / Total_Inventory_Level AS Inventory_Turnover
  FROM turnover_inventory
  ORDER BY Inventory_Turnover DESC;


-- ============================================================================
-- 2. Inventory vs Demand
-- Business Question:
-- Is inventory aligned with forecasted demand?
--
-- Purpose:
-- Compare inventory levels with demand forecasts to identify stock shortages 
-- and excess inventory.
-- ============================================================================

SELECT
    Inventory_Level,
    Demand_Forecast
FROM retail_store_inventory;


-- ============================================================================
-- 3. Stock Status
-- Business Question:
-- How many products are understocked, overstocked, or optimally stocked?
--
-- Purpose:
-- Classify inventory into stock status categories to evaluate inventory health.
-- ============================================================================

SELECT
    CASE
        WHEN Inventory_Level < Demand_Forecast THEN 'Understocked'
        WHEN Inventory_Level > Demand_Forecast THEN 'Overstocked'
        ELSE 'Optimally Stocked'
    END AS Stock_Status,
    COUNT(*) AS Product_Count
FROM retail_store_inventory
GROUP BY
    CASE
        WHEN Inventory_Level < Demand_Forecast THEN 'Understocked'
        WHEN Inventory_Level > Demand_Forecast THEN 'Overstocked'
        ELSE 'Optimally Stocked'
    END
ORDER BY Product_Count DESC;


-- ============================================================================
-- 4. Products requiring reorder
-- Business Question:
-- Which products require immediate replenishment?
--
-- Purpose: 
-- Identify products with inventory levels below forecasted demand.
-- ============================================================================

SELECT
    Product_ID,
    Store_ID,
    Inventory_Level,
    Demand_Forecast,
    (Demand_Forecast - Inventory_Level) AS Shortage
FROM retail_store_inventory
WHERE Inventory_Level < Demand_Forecast
ORDER BY Shortage DESC;


-- ============================================================================
-- 5. Overstocked Products
-- Business Question:
-- Which products are holding excess inventory?
--
-- Purpose: 
-- Identify products with inventory levels above forecasted demand.
-- ============================================================================

SELECT 
    Product_ID,
    Store_ID,
    Inventory_Level,
    Demand_Forecast,
    (Inventory_Level - Demand_Forecast) AS Excess_Stock
 FROM retail_store_inventory
 WHERE Inventory_Level > Demand_Forecast
 ORDER BY Excess_Stock DESC;


-- ============================================================================
-- 6. Reorder by Category
-- Business Question:
-- Which product categories require the most replenishment?
--
-- Purpose: 
-- Compare reorder requirements across categories to identify high-demand 
-- product groups.
-- ============================================================================

SELECT
    Category,
    COUNT(*) AS Reorder_Count
FROM retail_store_inventory
WHERE Inventory_Level < Demand_Forecast
GROUP BY Category
ORDER BY Reorder_Count DESC;


-- ============================================================================
-- 7. Reorder by Store
-- Business Question:
-- Which stores require the most replenishment?
--
-- Purpose: 
-- Compare reorder requirements across stores to identify locations with 
-- inventory shortages.
-- ============================================================================

SELECT
    Store_ID,
    COUNT(*) AS Reorder_Count
FROM retail_store_inventory
WHERE Inventory_Level < Demand_Forecast
GROUP BY Store_ID
ORDER BY Reorder_Count DESC;
     

-- ============================================================================
-- 8. Reorder by Region
-- Business Question:
-- Which regions require the most replenishment?
--
-- Purpose: 
-- Compare reorder requirements across regions to identify areas requiring 
-- inventory redistribution.
-- ============================================================================

SELECT
    Region,
    COUNT(*) AS Reorder_Count
FROM retail_store_inventory
WHERE Inventory_Level < Demand_Forecast
GROUP BY Region
ORDER BY Reorder_Count DESC;


-- ============================================================================
-- End of Inventory Performance Analysis
-- ============================================================================