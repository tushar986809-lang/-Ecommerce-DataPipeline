# 🛍️ E-commerce Data Pipeline (Python → SQL → Power BI)

## 📌 Overview
This project demonstrates an end-to-end data pipeline built on messy e-commerce data.
It covers:
- **Data Cleaning (Python + Pandas):** Handling missing values, duplicates, and inconsistent formats.
- **Data Storage (SQL):** Loading cleaned data into MySQL for structured analysis.
- **Data Visualization (Power BI):** Creating interactive dashboards for revenue, category, and customer insights.

## ⚙️ Workflow
1. `01_data_cleaning.py` → Cleans raw e-commerce dataset using Pandas.
2. `02_analysis.sql` → Runs SQL queries for KPIs and trends.
3. `03_visualize.pbix` → Power BI dashboard connected to SQL database.

## 📊 Dashboard Features
- KPI cards for revenue, orders, and average order value
- Category & status slicers (Books, Clothing, Electronics, Delivered, Cancelled, etc.)
- Monthly sales trend
- Top customers by revenue
- Payment method distribution

## 🚀 Tools Used
- Python (Pandas, NumPy, SQLAlchemy)
- MySQL
- Power BI

## 📷 Dashboard Preview
![Dashboard Screenshot](dashboard.png)

## 📈 Insights
- Identified top customers contributing maximum revenue
- Category-wise performance analysis
- Order status tracking (Delivered, Cancelled, Returned)
- Payment method breakdown
