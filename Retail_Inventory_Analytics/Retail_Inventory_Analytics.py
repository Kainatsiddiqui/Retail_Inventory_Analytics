import database as db
import data_loader as dl
import eda 
import business_analysis as ba
import visualization as v

# Create connection
conn = db.get_connection()

# Load data
df = dl.load_data(conn)

# Perform EDA
eda.dataset_overview(df)

eda.missing_value_analysis(df)

eda.duplicate_analysis(df)

eda.summary_statistics(df)

# =========================== INVENTORY ANALYSIS =================================

df_inventory_distribution = ba.inventory_distribution(conn)
v.plot_inventory_distribution(df_inventory_distribution)

df_category_inventory = ba.inventory_by_category(conn)
v.plot_inventory_by_category(df_category_inventory)

df_store_inventory = ba.inventory_by_store(conn)
v.plot_inventory_by_store(df_store_inventory)

df_region_inventory = ba.inventory_by_region(conn)
v.plot_inventory_by_region(df_region_inventory)

df_product_inventory = ba.inventory_by_product(conn)
v.plot_inventory_by_product(df_product_inventory)

# =========================== SALES ANALYSIS =================================

df_product_sales = ba.sales_by_product(conn)
v.plot_sales_by_product(df_product_sales)

df_category_sales = ba.sales_by_category(conn)
v.plot_sales_by_category(df_category_sales)

df_stores_sales = ba.sales_by_store(conn)
v.plot_sales_by_store(df_stores_sales)

df_region_sales = ba.sales_by_region(conn)
v.plot_sales_by_region(df_region_sales)

df_sales_trend = ba.sales_trend(conn)
v.plot_sales_trend(df_sales_trend)

# =========================== DEMAND ANALYSIS =================================

df_demand_forecast_accuracy = ba.demand_forecast_vs_units_sold(conn)
v.plot_demand_forecast_accuracy(df_demand_forecast_accuracy)

df_forecast_error = ba.forecast_error(conn)
v.plot_forecast_error(df_forecast_error)

df_forecase_error_by_category = ba.forecast_error_by_category(conn)
v.plot_forecast_error_by_category(df_forecase_error_by_category)

df_forecase_error_by_store = ba.forecast_error_by_store(conn)
v.plot_forecast_error_by_store(df_forecase_error_by_store)

df_forecast_status = ba.forecast_status(conn)
v.plot_forecast_status(df_forecast_status)

# =========================== PRICING ANALYSIS =================================

df_price_vs_unit_sold = ba.price_vs_units_sold(conn)
v.plot_price_vs_units_sold(df_price_vs_unit_sold)

df_sales_by_discount = ba.sales_by_discount(conn)
v.plot_sales_by_discount(df_sales_by_discount)

df_competitor_price_vs_units_sold = ba.competitor_price_vs_units_sold(conn)
v.plot_competitor_price_vs_units_sold(df_competitor_price_vs_units_sold)

df_price_vs_competitor_price = ba.price_vs_competitor_price(conn)
v.plot_price_vs_competitor_price(df_price_vs_competitor_price)

# =================== SEASONALITY & WEATHER ANALYSIS ==========================

df_sales_by_season = ba.sales_by_season(conn)
v.plot_sales_by_season(df_sales_by_season)

df_sales_by_category_per_season = ba.categories_across_season(conn)
v.plot_categories_across_season(df_sales_by_category_per_season)

df_sales_by_weather = ba.sales_by_weather(conn)
v.plot_sales_by_weather(df_sales_by_weather)

# ==================== INVENTORY PERFORMANCE ANALYSIS ==========================

df_inventory_turnover = ba.inventory_turnover(conn)
v.plot_inventory_turnover_by_category(df_inventory_turnover)

df_inventory_vs_demand = ba.inventory_vs_demand(conn)
v.plot_inventory_vs_demand(df_inventory_vs_demand)

df_inventory_forecast = ba.inventory_forecast(conn)
v.plot_inventory_stock_status(df_inventory_forecast)

df_reorder_status = ba.understocked_products(conn)
print("Products that needs Reorder: \n",df_reorder_status)

df_overstocked_products = ba.overstocked_products(conn)
print("Overstocked Products List: \n", df_overstocked_products)

df_reorder_by_category = ba.reorder_by_category(conn)
v.plot_reorder_by_category(df_reorder_by_category)

df_reorder_by_store = ba.reorder_by_store(conn)
v.plot_reorder_by_store(df_reorder_by_store)

df_reorder_by_region = ba.reorder_by_region(conn)
v.plot_reorder_by_region(df_reorder_by_region)

# ========================== HEATMAP ANALYSIS ==============================

df_heatmap = ba.heatmap(conn)
v.plot_heatmap(df_heatmap)

conn.close()    