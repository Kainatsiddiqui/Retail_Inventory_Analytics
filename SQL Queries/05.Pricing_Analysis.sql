/*
===============================================================================
                    RETAIL INVENTORY ANALYTICS PROJECT
                              PRICING ANALYSIS
===============================================================================

Description:
This SQL script analyzes pricing strategies and their relationship with product
sales. It evaluates how product price, discounts, and competitor pricing
influence customer demand.

Objectives:
1. Analyze the relationship between product price and sales.
2. Evaluate the impact of discounts on sales.
3. Assess the influence of competitor pricing on sales.
4. Compare product prices with competitor prices.

===============================================================================
*/

-- ============================================================================
-- 1. Price vs Units Sold
-- Business Question:
-- Does product price influence sales volume?
--
-- Purpose: 
-- Analyze the relationship between product price and units sold to understand 
-- pricing effectiveness.
-- ============================================================================

SELECT
    Price,
    Units_Sold
FROM retail_store_inventory;


-- ============================================================================
-- 2. Discount vs Units sold
-- Business Question:
-- Do products with higher discounts sell more units?
--
-- Purpose: 
-- Compare average units sold across different discount levels to evaluate the 
-- impact of discounts on sales.
-- ============================================================================

SELECT 
    Discount,
    Avg(Units_Sold) AS Avg_Units_Sold
FROM retail_store_inventory
GROUP BY Discount
ORDER BY Discount;


-- ============================================================================
-- 3. Competitor Pricing vs Units Sold
-- Business Question:
-- Does competitor pricing affect our sales?
--
-- Purpose:
-- Analyze whether competitors' prices influence the number of units sold.
-- ============================================================================

SELECT 
    Competitor_Pricing,
    Avg(Units_Sold) AS Avg_Units_Sold
FROM retail_store_inventory
GROUP BY Competitor_Pricing
ORDER BY Competitor_Pricing;


-- ============================================================================
-- 4. Price vs Competitor Pricing
-- Business Question:
-- How do our product prices compare with competitor prices?
--
-- Purpose:
-- Compare product prices against competitor prices to identify pricing competitiveness.
-- ============================================================================

WITH price_comparison AS (
        SELECT
            Units_Sold,
            CASE
                WHEN Price < Competitor_Pricing THEN 'Cheaper'
                WHEN Price > Competitor_Pricing THEN 'More Expensive'
                ELSE 'Same Price'
            END AS Price_Position
        FROM retail_store_inventory
        ) SELECT 
                Price_Position,
                SUM(Units_Sold) AS Total_Sales
            FROM price_comparison
            GROUP BY Price_Position
            Order By Total_Sales DESC;


-- ============================================================================
-- End of Pricing Analysis
-- ============================================================================