/*
===============================================================================
                    RETAIL INVENTORY ANALYTICS PROJECT
                           CORRELATION ANALYSIS
===============================================================================

Description:
This SQL script retrieves numerical variables required for correlation analysis.
The resulting dataset is used in Python to generate a correlation heatmap.

Objectives:
1. Retrieve numerical variables for correlation analysis.
2. Identify relationships between inventory, sales, demand forecast, and price.
3. Support business insights through correlation analysis.

===============================================================================
*/

-- ============================================================================
-- 1. Correlation Dataset
-- Business Question:
-- How are inventory, sales, demand forecast, and price related?
--
-- Purpose: 
-- Retrieve numerical variables required to perform correlation analysis and 
-- generate a heatmap in Python.
-- ============================================================================

SELECT 
    Inventory_Level, 
    Units_Sold, 
    Demand_Forecast, 
    Price
FROM retail_store_inventory;


-- ============================================================================
-- End of Correlation Analysis
-- ============================================================================