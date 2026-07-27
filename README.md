# 📦 Retail Inventory Analytics | SQL • Python • Power BI

An end-to-end Retail Inventory Analytics project that combines **SQL, Python, and Power BI** to analyze inventory performance, sales trends, demand forecasting, pricing strategies, and stock replenishment.

The project demonstrates the complete data analytics workflow — from SQL-based data extraction and business analysis to Python visualizations and an interactive Power BI dashboard for business decision-making.

---

## 📖 Project Overview

Retail businesses need to maintain the right inventory levels while satisfying customer demand. Overstocking increases holding costs, whereas understocking leads to lost sales.

This project analyzes retail inventory data to answer key business questions such as:

- Which products generate the highest sales?
- Which stores require immediate replenishment?
- How accurate are demand forecasts?
- Does pricing influence sales?
- How do seasons and weather affect demand?
- Which categories have the highest inventory turnover?

The insights generated help improve inventory planning, pricing decisions, and overall operational efficiency.

---

## 🔄 Project Workflow
```
Dataset
        ↓
SQL Data Exploration
        ↓
Business Analysis using SQL
        ↓
Python EDA & Visualizations
        ↓
Power BI Dashboard
        ↓
Business Insights
```
---

## Dataset

This project uses the **Retail Store Inventory Forecasting Dataset** from Kaggle.

- **Source:**[ Kaggle – Retail Store Inventory Forecasting Dataset](https://www.kaggle.com/datasets/anirudhchauhan/retail-store-inventory-forecasting-dataset)
- **Data Type:** Synthetic (Artificially Generated)
- **Rows:** 73,100
- **Columns:** 15
- **Time Period:** January 2022 – January 2024
- **Stores:** 5
- **Products:** 20
- **Categories:** Grocery, Clothing, Electronics, Furniture, Toys
- **Regions:** North, South, East, West

> **Note:** This is a synthetically generated dataset created for educational and analytical purposes. It does not represent data from any real retail business.

---

## 🛠️ Tech Stack

- **Microsoft SQL Server** – Data extraction & business queries
- **Python**
  - Pandas
  - Matplotlib
  - Seaborn
- **Power BI**
  - DAX
  - Interactive Dashboards
  - Drill-through Reports
- **Git & GitHub**

---

## 📂 Project Structure

```
Retail-Inventory-Analytics/
│
├── Dataset/
│   └── Retail_Store_Inventory.csv
│
├── Images/
│   ├── Dashboard_Overview.png
│   ├── Inventory_Analysis.png
│   ├── Sales_Analysis.png
│   └── ...
│
├── Power BI Dashboard/
│   └── Retail_Store_Inventory_Dashboard.pbix
│
├── SQL Queries/
│   ├── 01_Data_Exploration.sql
│   ├── 02_Inventory_Analysis.sql
│   ├── 03_Sales_Analysis.sql
│   ├── 04_Demand_Analysis.sql
│   ├── 05_Pricing_Analysis.sql
│   ├── 06_Seasonality_Weather_Analysis.sql
│   ├── 07_Inventory_Performance_Analysis.sql
│   └── 08_Correlation_Analysis.sql
│
├── Retail_Inventory_Analytics/
│   ├── Retail_Inventory_Analytics.py
│   ├── business_analysis.py
│   ├── data_loader.py
│   ├── database.py
│   ├── eda.py
│   ├── utils.py
│   ├── visualization.py
│   ├── Retail_Inventory_Analytics.pyproj
│   └── Retail_Inventory_Analytics.slnx
│
└── README.md
```

---

# 📊 Exploratory Data Analysis

The dataset was explored to understand its structure and quality before analysis.

Performed:

- Dataset Overview
- Missing Value Analysis
- Duplicate Record Analysis
- Summary Statistics

---

# 📈 Business Analysis

### 📦 Inventory Analysis

- Inventory Distribution
- Inventory by Category
- Inventory by Store
- Inventory by Region
- Inventory by Product

### 💰 Sales Analysis

- Sales by Product
- Sales by Category
- Sales by Store
- Sales by Region
- Monthly Sales Trend

### 📉 Demand Analysis

- Demand Forecast vs Units Sold
- Forecast Error Distribution
- Forecast Error by Category
- Forecast Error by Store
- Forecast Status Analysis

### 💲 Pricing Analysis

- Price vs Units Sold
- Discount vs Units Sold
- Competitor Pricing vs Units Sold
- Price Position vs Competitor Pricing

### 🌦️ Seasonality & Weather Analysis

- Sales by Season
- Category Performance across Seasons
- Sales by Weather Condition

### 📦 Inventory Performance Analysis

- Inventory Turnover
- Inventory vs Demand
- Stock Status
- Products Requiring Replenishment
- Overstocked Products
- Reorder Analysis by Category
- Reorder Analysis by Store
- Reorder Analysis by Region

### 🔥 Correlation Analysis

Correlation Heatmap between:

- Inventory Level
- Units Sold
- Demand Forecast
- Price

---

# 📊 Power BI Dashboard

The Power BI report consists of multiple interactive pages designed for business users.

### Dashboard Features

- KPI Cards
- Interactive Slicers
- Drill-through Pages
- Navigation Buttons
- Tooltips
- Custom DAX Measures
  • Inventory Turnover
  • Reorder Required  
  • Forecast Error
  • Forecast Accuracy
  • Product Rank
  • Store Rank
  • Dynamic Titles

### Dashboard Pages

- Inventory Analysis
- Sales Analysis
- Demand Analysis
- Pricing Analysis
- Inventory Performance Analysis
- Product Details (Drill-through)
- Store Performance (Drill-through)

---

# 📸 Dashboard Preview

![](Images/Executive_Summary.png)

![](Images/Inventory_Analysis.png)

![](Images/Sales_Analysis.png)

![](Images/Forecast_Analysis.png)

![](Images/Products_Performance.png)

![](Images/Stores_Performance.png)

---

# 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Kainatsiddiqui/Retail_Inventory_Analytics.git
```

### 2. Install required libraries

```bash
pip install pandas matplotlib seaborn pyodbc 
```

### 3. Configure SQL Server connection

Update the database connection details inside:

```
database.py
```

### 4. Run the project

```bash
python Retail_Inventory_Analytics.py
```

---

# 📌 Skills Demonstrated

- SQL 
- Python
- Pandas
- Matplotlib
- Seaborn
- Data Cleaning
- Exploratory Data Analysis
- Business Analysis
- Inventory Analytics
- Demand Forecast Analysis
- Power BI
- DAX
- Interactive Dashboard Design
- Drill-through Reports
- Dynamic Titles
- Ranking Measures
- Git & GitHub
  
---

## Acknowledgements

This project was developed using the **Retail Store Inventory Forecasting** dataset available on Kaggle.

The dataset is **synthetically generated** and is intended for learning, portfolio development, and analytics practice. It does not contain real company or customer information.

---

## 📄 License

This project is created for educational and portfolio purposes.

---

## 👤 Author

**Kainat Siddiqui**

GitHub: [https://github.com/Kainatsiddiqui](https://github.com/Kainatsiddiqui)
