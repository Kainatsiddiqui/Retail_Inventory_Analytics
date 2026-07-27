/*
===============================================================================
                    RETAIL INVENTORY ANALYTICS PROJECT
                      SEASONALITY & WEATHER ANALYSIS
===============================================================================

Description:
This SQL script analyzes how seasonal changes and weather conditions influence
product sales.

Objectives:
1. Compare sales across different seasons.
2. Analyze category-wise sales during each season.
3. Compare sales under different weather conditions.

===============================================================================
*/

-- ============================================================================
-- 1. Sales by Season
-- Business Question:
-- Which season generates the highest sales?
--
-- Purpose: 
-- Compare sales across different seasons to identify seasonal demand patterns.
-- ============================================================================

SELECT
    Seasonality,
    SUM(Units_Sold) AS Total_Sales
FROM retail_store_inventory
GROUP BY Seasonality
ORDER BY Total_Sales DESC;


-- ============================================================================
-- 2. Category Sales across Seasons
-- Business Question:
-- How do different product categories perform across seasons?
--
-- Purpose:
-- Compare seasonal sales for each category to identify seasonal buying trends.
-- ============================================================================

SELECT
    Seasonality,
    Category,
    SUM(Units_Sold) AS Total_Sales
FROM retail_store_inventory
GROUP BY
    Seasonality,
    Category;


-- ============================================================================
-- 3. Sales by Weather 
-- Business Question:
-- How do weather conditions affect product sales?
--
-- Purpose:
-- Compare sales under different weather conditions to understand weather-driven demand.
-- ============================================================================

SELECT
    Weather_Condition,
    SUM(Units_Sold) AS Total_Sales
FROM retail_store_inventory
GROUP BY Weather_Condition
ORDER BY Total_Sales DESC;


-- ============================================================================
-- End of Seasonality & Weather Analysis
-- ============================================================================