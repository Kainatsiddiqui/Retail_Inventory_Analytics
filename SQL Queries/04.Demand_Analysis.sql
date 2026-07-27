/*
===============================================================================
                    RETAIL INVENTORY ANALYTICS PROJECT
                              DEMAND ANALYSIS
===============================================================================

Description:
This SQL script analyzes demand forecast accuracy by comparing forecasted demand
with actual sales. It evaluates forecasting performance and identifies forecast
errors across different business dimensions, including categories and stores.

Objectives:
1. Compare forecasted demand with actual sales.
2. Analyze the distribution of forecast errors.
3. Compare forecast errors across product categories.
4. Compare forecast errors across stores.
5. Classify forecasts as over, under, or accurately forecasted.

===============================================================================
*/

-- ============================================================================
-- 1. Demand Forecast vs Actual Sales
-- Business Question:
-- How closely does the demand forecast match actual sales?
--
-- Purpose: 
-- Compare forecasted demand with actual units sold to evaluate forecast accuracy.
-- ============================================================================

SELECT
    Demand_Forecast,
    Units_Sold
FROM retail_store_inventory;


-- ============================================================================
-- 2. Forecast Error
-- Business Question:
-- How are forecast errors distributed?
--
-- Purpose:
-- Analyze the spread of forecasting errors to determine whether forecasts 
-- generally overestimate or underestimate demand.
-- ============================================================================

SELECT 
    Demand_Forecast,
    Units_Sold,
    (Demand_Forecast - Units_Sold) AS Forecast_Error
FROM retail_store_inventory;


-- ============================================================================
-- 3. Forecast Error by Category
-- Business Question:
-- Which product categories have the highest forecast errors?
--
-- Purpose:
-- Compare average forecast errors across product categories to identify categories 
-- requiring improved forecasting.
-- ============================================================================

SELECT
    Category,
    AVG(ABS(Demand_Forecast - Units_Sold)) AS Avg_Forecast_Error
FROM retail_store_inventory
GROUP BY Category
ORDER BY Avg_Forecast_Error DESC;


-- ============================================================================
-- 4. Forecast Error by Store
-- Business Question:
-- Which stores have the highest forecast errors?
--
-- Purpose: 
-- Compare average forecast errors across stores to identify locations with lower 
-- forecasting accuracy.
-- ============================================================================

SELECT
    Store_ID,
    AVG(ABS(Demand_Forecast - Units_Sold)) AS Avg_Forecast_Error
FROM retail_store_inventory
GROUP BY Store_ID
ORDER BY Avg_Forecast_Error DESC;


-- ============================================================================
-- 5. Forecast Status
-- Business Question:
-- How many products were over-forecasted, under-forecasted, or accurately forecasted?
--
-- Purpose: 
-- Classify forecasting results to evaluate the overall quality of demand forecasting.
-- ============================================================================

SELECT
   CASE
        WHEN Demand_Forecast > Units_Sold THEN 'Over Forecast'
        WHEN Demand_Forecast < Units_Sold THEN 'Under Forecast'
        ELSE 'Accurate'
   END AS Forecast_Status,
   COUNT(*) AS Forecast_Count
FROM retail_store_inventory
GROUP BY
   CASE
        WHEN Demand_Forecast > Units_Sold THEN 'Over Forecast'
        WHEN Demand_Forecast < Units_Sold THEN 'Under Forecast'
        ELSE 'Accurate'
   END
ORDER BY Forecast_Count DESC;


-- ============================================================================
-- End of Demand Analysis
-- ============================================================================