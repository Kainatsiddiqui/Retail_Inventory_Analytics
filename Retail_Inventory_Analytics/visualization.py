import matplotlib.pyplot as plt
import seaborn as sns
import utils

# =========================== INVENTORY ANALYSIS =================================

def plot_inventory_distribution(df):
    utils.plot_hist(df, df["Inventory_Level"], "Distribution of Inventory Levels", "Inventory Levels", "Frequency", "plot_inventory_distribution.png")

def plot_inventory_by_category(df):
    utils.plot_barh(df["Category"],df["Total_Inventory"], "Inventory by Category", "Inventory Count", "Category", "plot_inventory_by_category.png")

def plot_inventory_by_store(df):
    utils.plot_barh(df["Store_ID"],df["Total_Inventory"], "Inventory by Stores", "Inventory Count", "Stores", "plot_inventory_by_store.png")

def plot_inventory_by_region(df):
    utils.plot_barh(df["Region"],df["Total_Inventory"], "Inventory by Region", "Inventory Count", "Region", "plot_inventory_by_region.png")

def plot_inventory_by_product(df):
    utils.plot_barh(df["Product_ID"],df["Total_Inventory"], "Inventory by Products", "Inventory Count", "Products", "plot_inventory_by_product.png")

# =========================== SALES ANALYSIS =================================

def plot_sales_by_product(df):
    utils.plot_barh(df["Product_ID"],df["Total_Units_Sold"], "Sales by Products", "Total Sales", "Products", "plot_sales_by_product.png")

def plot_sales_by_category(df):
    utils.plot_barh(df["Category"],df["Total_Units_Sold"], "Sales by Category", "Total Sales", "Category", "plot_sales_by_category.png")

def plot_sales_by_store(df):
    utils.plot_barh(df["Store_ID"],df["Total_Units_Sold"], "Sales by Stores", "Total Sales", "Stores", "plot_sales_by_store.png")
    
def plot_sales_by_region(df):
    utils.plot_barh(df["Region"],df["Total_Units_Sold"], "Sales by Region", "Total Sales", "Region", "plot_sales_by_region.png")

def plot_sales_trend(df):
    plt.figure(figsize=(12,5))
    plt.plot(
        df["Year_Month"],
        df["Total_Units_Sold"],
        color = "#4C72B0",
        marker="o",
        linewidth=2
    )
    utils.format_chart("Sales Trend Over Time", "Date", "Total Units Sold", rotation = 45)
    utils.save_plot("plot_sales_trend.png")

# =========================== DEMAND ANALYSIS =================================

def plot_demand_forecast_accuracy(df):
    utils.plot_regplot(df,"Demand_Forecast", "Units_Sold", "Demand Forecast VS Units Sold", "Demand Forecast", "Units Sold", "plot_demand_forecast_accuracy.png")

def plot_forecast_error(df):
    utils.plot_hist(df, "Forecast_Error", "Distribution of Forecast Error", "Forecast Error", "Frequency", "plot_forecast_error.png")

def plot_forecast_error_by_category(df):
    utils.plot_bar(df["Category"],df["Avg_Forecast_Error"], "Average Forecast Error by Category", "Category", "Average Forecast Error", "plot_forecast_error_by_category.png", decimals = 2)

def plot_forecast_error_by_store(df):
    utils.plot_bar(df["Store_ID"],df["Avg_Forecast_Error"], "Average Forecast Error by Stores", "Stores", "Average Forecast Error", "plot_forecast_error_by_store.png", decimals = 2)

def plot_forecast_status(df):
    utils.plot_bar(df["Forecast_Status"],df["Forecast_Count"], "Forecast Status Distribution", "Forecast Status", "Number of Records", "plot_forecast_status.png")

# =========================== PRICING ANALYSIS =================================

def plot_price_vs_units_sold(df):
    utils.plot_regplot(df,"Price", "Units_Sold", "Price Vs Units Sold", "Price", "Units Sold", "plot_price_vs_units_sold.png")

def plot_sales_by_discount(df):
    utils.plot_regplot(df,"Discount", "Avg_Units_Sold", "Discount VS Units Sold", "Discount", "Units Sold", "plot_sales_by_discount.png")

def plot_competitor_price_vs_units_sold(df):
    utils.plot_regplot(df,"Competitor_Pricing", "Avg_Units_Sold", "Competitor Pricing VS Units Sold", "Competitor Pricing", "Units Sold", "plot_competitor_price_vs_units_sold.png")

def plot_price_vs_competitor_price(df):
    utils.plot_bar(df["Price_Position"],df["Total_Sales"], "Total Units Sold by Price_Position", "Price Comparison", "Total Sales", "plot_price_vs_competitor_price.png")

# =================== SEASONALITY & WEATHER ANALYSIS ==========================

def plot_sales_by_season(df):
    utils.plot_bar(df["Seasonality"],df["Total_Sales"], "Total Units Sold by Season", "Season", "Sales", "plot_sales_by_season.png")
 
def plot_categories_across_season(df):
    utils.plot_pivot(df, "Seasonality", "Category", "Total_Sales", "Total Sales by Seasonality for different Category", "Seasonality", "Total Sales", "plot_categories_across_season.png")
    
def plot_sales_by_weather(df):
    utils.plot_bar(df["Weather_Condition"],df["Total_Sales"], "Total Units Sold by Weather Condition", "Weather Condition", "Sales", "plot_sales_by_weather.png")

# ==================== INVENTORY PERFORMANCE ANALYSIS ==========================

def plot_inventory_turnover_by_category(df):
    utils.plot_bar(df["Category"],df["Inventory_Turnover"], "Inventory Turnover by Category", "Category", "Inventory Turnover", "plot_inventory_turnover_by_category.png", decimals=3)

def plot_inventory_vs_demand(df):
    utils.plot_regplot(df,"Demand_Forecast", "Inventory_Level", "Inventory Level vs Demand Forecast", "Demand Forecast", "Inventory Level", "plot_inventory_vs_demand.png")
   
def plot_inventory_stock_status(df):
    utils.plot_bar(df["Stock_Status"],df["Product_Count"], "Inventory Stock Status", "Stock Status", "Product Count", "plot_inventory_stock_status.png")

def plot_reorder_by_category(df):
    utils.plot_bar(df["Category"],df["Reorder_Count"], "Products Requiring Reorder by Category", "Category", "Count", "plot_reorder_by_category.png")

def plot_reorder_by_store(df):
    utils.plot_bar(df["Store_ID"],df["Reorder_Count"], "Products Requiring Reorder by Stores", "Stores", "Count", "plot_reorder_by_store.png")

def plot_reorder_by_region(df):
    utils.plot_bar(df["Region"],df["Reorder_Count"], "Products Requiring Reorder by Region", "Region", "Count", "plot_reorder_by_region.png")

# ========================== HEATMAP ANALYSIS ==============================

def plot_heatmap(df):
    numeric = df[
    [
        "Inventory_Level",
        "Units_Sold",
        "Demand_Forecast",
        "Price",
        ]
    ]
    corr = numeric.corr()
    plt.figure(figsize=(6,5))
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm"
    )
    plt.title("Heatmap", fontsize = 15)
    utils.save_plot("plot_heatmap.png")