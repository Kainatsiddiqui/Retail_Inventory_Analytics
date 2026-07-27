import utils

# =========================== INVENTORY ANALYSIS =================================

def inventory_distribution(conn):
    # What is the overall distribution of inventory levels.
    query = """
        SELECT Inventory_Level
        FROM retail_store_inventory;
    """
    return utils.return_df(query, conn)

def inventory_by_category(conn):
    # Which product categories hold the highest inventory?
    query = """
        SELECT
            Category,
            SUM(Inventory_Level) AS Total_Inventory
        FROM retail_store_inventory
        GROUP BY Category
        ORDER BY Total_Inventory DESC;
    """
    return utils.return_df(query, conn)

def inventory_by_store(conn):
    # Which stores hold the highest inventory?
    query = """
        SELECT 
            Store_ID, 
            SUM(Inventory_Level) AS Total_Inventory 
        FROM retail_store_inventory 
        GROUP BY Store_ID 
        ORDER BY Total_Inventory DESC; 
    """
    return utils.return_df(query, conn)

def inventory_by_region(conn):
    # Which region hold the highest inventory?
    query = """
        SELECT 
            Region, 
            SUM(Inventory_Level) AS Total_Inventory 
        FROM retail_store_inventory 
        GROUP BY Region 
        ORDER BY Total_Inventory DESC; 
    """
    return utils.return_df(query, conn)

def inventory_by_product(conn):
    # Which product hold the highest inventory?
    query = """
        SELECT TOP 10
            Product_ID, 
            SUM(Inventory_Level) AS Total_Inventory 
        FROM retail_store_inventory 
        GROUP BY Product_ID 
        ORDER BY Total_Inventory DESC; 
    """
    return utils.return_df(query, conn)

# =========================== SALES ANALYSIS =================================

def sales_by_product(conn):
    # Which product has contributed the most to sales?
    query = """
    SELECT TOP 10
        Product_ID,
        SUM(Units_Sold) AS Total_Units_Sold
    FROM retail_store_inventory
    GROUP BY Product_ID
    ORDER BY Total_Units_Sold DESC;
    """
    return utils.return_df(query, conn)

def sales_by_category(conn):
    # Which product categories sold the highest number of units?
    query = """
        SELECT
            Category,
            SUM(Units_Sold) AS Total_Units_Sold
        FROM retail_store_inventory
        GROUP BY Category
        ORDER BY Total_Units_Sold DESC;
    """
    return utils.return_df(query, conn)

def sales_by_store(conn):
    # Which stores sold the highest number of units?
    query = """
        SELECT
            Store_ID,
            SUM(Units_Sold) AS Total_Units_Sold
        FROM retail_store_inventory
        GROUP BY Store_ID
        ORDER BY Total_Units_Sold DESC;
    """
    return utils.return_df(query, conn)

def sales_by_region(conn):
    # Which region sold the highest number of units?
    query = """
        SELECT
            Region,
            SUM(Units_Sold) AS Total_Units_Sold
        FROM retail_store_inventory
        GROUP BY Region
        ORDER BY Total_Units_Sold DESC;
    """
    return utils.return_df(query, conn)

def sales_trend(conn):
    # How have sales changed over time?
    query = """
          SELECT
            FORMAT([Date], 'yyyy-MM') AS Year_Month,
            SUM(Units_Sold) AS Total_Units_Sold
        FROM retail_store_inventory
        WHERE [Date] < '2024-01-01'
        GROUP BY FORMAT([Date], 'yyyy-MM')
        ORDER BY Year_Month;
    """
    return utils.return_df(query, conn)

# =========================== DEMAND ANALYSIS =================================

def demand_forecast_vs_units_sold(conn):
    # How closely does the demand forecast match actual sales?
    query = '''
        SELECT
            Demand_Forecast,
            Units_Sold
        FROM retail_store_inventory;
        '''
    return utils.return_df(query, conn)

def forecast_error(conn):
    # How are forecast errors distributed?
    query = """
        SELECT 
            Demand_Forecast,
            Units_Sold,
            (Demand_Forecast - Units_Sold) AS Forecast_Error
        FROM retail_store_inventory;
    """
    return utils.return_df(query, conn)

def forecast_error_by_category(conn):
    # Which product categories have the highest forecast errors?
    query = """
        SELECT
            Category,
            AVG(ABS(Demand_Forecast - Units_Sold)) AS Avg_Forecast_Error
        FROM retail_store_inventory
        GROUP BY Category
        ORDER BY Avg_Forecast_Error DESC;
    """
    return utils.return_df(query, conn)

def forecast_error_by_store(conn):
    # Which stores have the highest forecast errors?
    query = """
        SELECT
            Store_ID,
            AVG(ABS(Demand_Forecast - Units_Sold)) AS Avg_Forecast_Error
        FROM retail_store_inventory
        GROUP BY Store_ID
        ORDER BY Avg_Forecast_Error DESC;
    """
    return utils.return_df(query, conn)

def forecast_status(conn):
    # How many products were over-forecasted, under-forecasted, or accurately forecasted?
    query = """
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
    """
    return utils.return_df(query, conn)

# =========================== PRICING ANALYSIS =================================

def price_vs_units_sold(conn):
    # Does product price influence sales volume?
    query = '''
        SELECT
            Price,
            Units_Sold
        FROM retail_store_inventory;
        '''
    return utils.return_df(query, conn)

def sales_by_discount(conn):
    # Do products with higher discounts sell more units?
    query = """
        SELECT 
            Discount,
            Avg(Units_Sold) AS Avg_Units_Sold
        FROM retail_store_inventory
        GROUP BY Discount
        ORDER BY Discount;
    """
    return utils.return_df(query, conn)

def competitor_price_vs_units_sold(conn):
    # Does competitor pricing affect our sales?
    query = """
        SELECT 
            Competitor_Pricing,
            Avg(Units_Sold) AS Avg_Units_Sold
        FROM retail_store_inventory
        GROUP BY Competitor_Pricing
        ORDER BY Competitor_Pricing;
    """
    return utils.return_df(query, conn)

def price_vs_competitor_price(conn):
    # How do our product prices compare with competitor prices?
    query = """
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
    """
    return utils.return_df(query, conn)

# =================== SEASONALITY & WEATHER ANALYSIS =========================

def sales_by_season(conn):
    # Which season generates the highest sales?
    query = """
        SELECT
            Seasonality,
            SUM(Units_Sold) AS Total_Sales
        FROM retail_store_inventory
        GROUP BY Seasonality
        ORDER BY Total_Sales DESC;
    """
    return utils.return_df(query, conn)

def categories_across_season(conn):
    # How do different product categories perform across seasons?
    query = """
        SELECT
            Seasonality,
            Category,
            SUM(Units_Sold) AS Total_Sales
        FROM retail_store_inventory
        GROUP BY
            Seasonality,
            Category;
    """
    return utils.return_df(query, conn)

def sales_by_weather(conn):
    # How do weather conditions affect product sales?
    query = """
        SELECT
            Weather_Condition,
            SUM(Units_Sold) AS Total_Sales
        FROM retail_store_inventory
        GROUP BY Weather_Condition
        ORDER BY Total_Sales DESC;
    """
    return utils.return_df(query, conn)

# ==================== INVENTORY PERFORMANCE ANALYSIS ==========================

def inventory_turnover(conn):
    # Which product categories have the highest inventory turnover?
    query = '''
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
    '''
    return utils.return_df(query, conn)

def inventory_vs_demand(conn):
    # Is inventory aligned with forecasted demand?
    query = """
        SELECT
            Inventory_Level,
            Demand_Forecast
        FROM retail_store_inventory;
    """
    return utils.return_df(query, conn)

def inventory_forecast(conn):
    # How many products are understocked, overstocked, or optimally stocked?
    query = """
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
    """
    return utils.return_df(query, conn)

def understocked_products(conn):
    # Which products require immediate replenishment?
    query = """
    SELECT
        Product_ID,
        Store_ID,
        Inventory_Level,
        Demand_Forecast,
        (Demand_Forecast - Inventory_Level) AS Shortage
    FROM retail_store_inventory
    WHERE Inventory_Level < Demand_Forecast
    ORDER BY Shortage DESC;
    """
    return utils.return_df(query, conn)

def overstocked_products(conn):
    # Which products are holding excess inventory?
    query = """
        SELECT 
            Product_ID,
            Store_ID,
            Inventory_Level,
            Demand_Forecast,
            (Inventory_Level - Demand_Forecast) AS Excess_Stock
    FROM retail_store_inventory
    WHERE Inventory_Level > Demand_Forecast
    ORDER BY Excess_Stock DESC;
    """
    return utils.return_df(query, conn)

def reorder_by_category(conn):
    # Which product categories require the most replenishment?
    query = """
        SELECT
            Category,
            COUNT(*) AS Reorder_Count
     FROM retail_store_inventory
     WHERE Inventory_Level < Demand_Forecast
     GROUP BY Category
     ORDER BY Reorder_Count DESC;
     """
    return utils.return_df(query, conn)

def reorder_by_store(conn):
    # Which stores require the most replenishment?
    query = """
        SELECT
            Store_ID,
            COUNT(*) AS Reorder_Count
     FROM retail_store_inventory
     WHERE Inventory_Level < Demand_Forecast
     GROUP BY Store_ID
     ORDER BY Reorder_Count DESC;
     """
    return utils.return_df(query, conn)

def reorder_by_region(conn):
    # Which regions require the most replenishment?
    query = """
        SELECT
            Region,
            COUNT(*) AS Reorder_Count
     FROM retail_store_inventory
     WHERE Inventory_Level < Demand_Forecast
     GROUP BY Region
     ORDER BY Reorder_Count DESC;
     """
    return utils.return_df(query, conn)

# ========================== HEATMAP ANALYSIS ==============================

def heatmap(conn):
    # How are inventory, sales, demand forecast, and price related?
    query = """
    SELECT 
        Inventory_Level, 
        Units_Sold, 
        Demand_Forecast, 
        Price
    FROM retail_store_inventory;
    """
    return utils.return_df(query, conn)
510