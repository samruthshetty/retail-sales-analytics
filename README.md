# Retail Sales Analytics Dashboard

![Dashboard overview](dashboard/dashboard_overview.png)

Exploratory analysis of 3 years (2023–2025) of retail order data across Indian regions, built to identify revenue drivers, category profitability, and discount-related margin risk.

## Problem Statement
A retail business wants to understand: which regions and product categories drive the most profit (not just revenue), whether discounting is hurting margins, and which customer segment is the highest-value to target for growth.

## Dataset
`data/retail_sales.csv` — 6,000 synthetic but realistically-distributed orders across:
- 4 regions (South, North, West, East) and 12 Indian cities
- 5 product categories (Electronics, Furniture, Clothing, Home & Kitchen, Stationery)
- 3 customer segments (Consumer, Corporate, Small Business)
- Jan 2023 – Dec 2025

*(Dataset was generated programmatically to mirror the structure of common retail transaction data — schema, fields, and analysis approach are directly transferable to real POS/e-commerce exports.)*

## Tools Used
- **Python** (pandas, matplotlib, seaborn) — data cleaning and exploratory analysis
- **SQL** (SQLite) — aggregations, window functions, ranking queries
- **Power BI** — interactive dashboard (`dashboard/retail_dashboard.pbix`)

## Key Insights
- **Regional gap:** South leads with ₹2.89 Cr in sales and ₹41 lakh profit; East trails at roughly half of South's revenue — a clear expansion target.
- **Margin vs revenue tradeoff:** Furniture drives the most raw profit (₹65.5 lakh) but Clothing has the best margin (22.3%) vs Electronics' weakest margin (8.9%) despite high revenue.
- **Discounting hurts margin:** discount % is negatively correlated with profit (r ≈ -0.22) — a measurable signal to cap discount depth on low-margin categories.
- **Underleveraged segment:** Small Business customers have the highest average order value (₹15,820) despite the smallest order count — an underexploited segment for targeted outreach.

## Dashboard
Interactive Power BI file: `dashboard/retail_dashboard.pbix`

| Sales by region | Monthly trend |
|---|---|
| ![Sales by region](dashboard/sales_by_region.png) | ![Monthly trend](dashboard/monthly_trend.png) |
| **Margin by category** | **Discount vs profit** |
| ![Margin by category](dashboard/margin_by_category.png) | ![Discount vs profit](dashboard/discount_vs_profit.png) |

## Repo Structure
```
retail-sales-analytics/
├── data/
│   └── retail_sales.csv       # raw dataset
├── notebooks/
│   └── eda.ipynb               # full exploratory analysis with charts
├── sql/
│   ├── load_data.sql           # table schema
│   ├── load_data.py            # loads CSV into SQLite
│   └── queries.sql             # 10 business queries (aggregations, window functions, ranking)
├── dashboard/
│   ├── retail_dashboard.pbix   # interactive Power BI dashboard
│   └── *.png                   # exported chart/dashboard screenshots
└── README.md
```

## How to Reproduce
```bash
git clone https://github.com/samruthshetty/retail-sales-analytics.git
cd retail-sales-analytics
pip install pandas numpy matplotlib seaborn jupyter
jupyter notebook notebooks/eda.ipynb
cd sql
python load_data.py
sqlite3 retail_sales.db < queries.sql
```

## Author
Samruth Shetty — Power BI | Python | SQL | SAP MM
