/*
===============================================================================
                    RETAIL INVENTORY ANALYTICS PROJECT
                           DATA EXPLORATION
===============================================================================

Description:
This SQL script performs the initial exploration of the Retail Store Inventory
dataset before conducting business analysis.

Objectives:
1. Understand the structure of the dataset.
2. Check the total number of records.
3. Identify unique values.
4. Detect missing values.
5. Detect duplicate records.
6. Review summary statistics.

===============================================================================
*/

-- ============================================================================
-- 1. Display Complete Dataset
-- Purpose: View all records.
-- ============================================================================

SELECT *
FROM retail_store_inventory;


-- ============================================================================
-- 2. Total Number of Records
-- Purpose: Determine dataset size.
-- ============================================================================

SELECT COUNT(*) AS Total_Records
FROM retail_store_inventory;


-- ============================================================================
-- 3. Number of Distinct Stores
-- ============================================================================

SELECT COUNT(DISTINCT Store_ID) AS Total_Stores
FROM retail_store_inventory;


-- ============================================================================
-- 4. Number of Distinct Products
-- ============================================================================

SELECT COUNT(DISTINCT Product_ID) AS Total_Products
FROM retail_store_inventory;


-- ============================================================================
-- 5. Number of Categories
-- ============================================================================

SELECT COUNT(DISTINCT Category) AS Total_Categories
FROM retail_store_inventory;


-- ============================================================================
-- 6. Number of Regions
-- ============================================================================

SELECT COUNT(DISTINCT Region) AS Total_Regions
FROM retail_store_inventory;


-- ============================================================================
-- 7. Date Range of Dataset
-- Purpose: Identify earliest and latest transaction dates.
-- ============================================================================

SELECT
    MIN(Date) AS Start_Date,
    MAX(Date) AS End_Date
FROM retail_store_inventory;


-- ============================================================================
-- 8. Check Missing Values
-- Purpose: Identify missing values in important columns.
-- ============================================================================

SELECT
    SUM(CASE WHEN Date IS NULL THEN 1 ELSE 0 END) AS Missing_Date,
    SUM(CASE WHEN Store_ID IS NULL THEN 1 ELSE 0 END) AS Missing_Store,
    SUM(CASE WHEN Product_ID IS NULL THEN 1 ELSE 0 END) AS Missing_Product,
    SUM(CASE WHEN Category IS NULL THEN 1 ELSE 0 END) AS Missing_Category,
    SUM(CASE WHEN Region IS NULL THEN 1 ELSE 0 END) AS Missing_Region,
    SUM(CASE WHEN Inventory_Level IS NULL THEN 1 ELSE 0 END) AS Missing_Inventory,
    SUM(CASE WHEN Units_Sold IS NULL THEN 1 ELSE 0 END) AS Missing_Units_Sold,
    SUM(CASE WHEN Demand_Forecast IS NULL THEN 1 ELSE 0 END) AS Missing_Demand_Forecast,
    SUM(CASE WHEN Price IS NULL THEN 1 ELSE 0 END) AS Missing_Price
FROM retail_store_inventory;


-- ============================================================================
-- 9. Duplicate Record Check
-- Purpose: Identify duplicate rows.
-- ============================================================================

SELECT *,
       COUNT(*) AS Duplicate_Count
FROM retail_store_inventory
GROUP BY
    Date,
    Store_ID,
    Product_ID,
    Category,
    Region,
    Inventory_Level,
    Units_Sold,
    Demand_Forecast,
    Price,
    Discount,
    Weather_Condition,
    Holiday_Promotion,
    Competitor_Pricing,
    Seasonality
HAVING COUNT(*) > 1;


-- ============================================================================
-- 10. Summary Statistics
-- Purpose: Review numerical columns.
-- ============================================================================

SELECT
    MIN(Inventory_Level) AS Min_Inventory,
    MAX(Inventory_Level) AS Max_Inventory,
    AVG(Inventory_Level) AS Avg_Inventory,

    MIN(Units_Sold) AS Min_Units_Sold,
    MAX(Units_Sold) AS Max_Units_Sold,
    AVG(Units_Sold) AS Avg_Units_Sold,

    MIN(Demand_Forecast) AS Min_Demand_Forecast,
    MAX(Demand_Forecast) AS Max_Demand_Forecast,
    AVG(Demand_Forecast) AS Avg_Demand_Forecast,

    MIN(Price) AS Min_Price,
    MAX(Price) AS Max_Price,
    AVG(Price) AS Avg_Price

FROM retail_store_inventory;


-- ============================================================================
-- End of Data Exploration
-- ============================================================================