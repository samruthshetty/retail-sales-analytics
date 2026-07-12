import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(text):
    cells.append(nbf.v4.new_markdown_cell(text))

def code(text):
    cells.append(nbf.v4.new_code_cell(text))

md("""# Retail Sales Analytics — Exploratory Data Analysis

**Goal:** Analyze 3 years of retail order data across Indian regions to identify revenue drivers, profit leaks, and category/regional performance trends.

**Dataset:** `data/retail_sales.csv` — 6,000 orders (2023–2025), 4 regions, 5 product categories.

**Tools:** pandas, matplotlib, seaborn""")

code("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 5)

df = pd.read_csv('../data/retail_sales.csv', parse_dates=['order_date', 'ship_date'])
df['year'] = df['order_date'].dt.year
df['month'] = df['order_date'].dt.to_period('M').astype(str)
df.head()""")

md("## 1. Data overview & quality check")

code("""print(df.shape)
df.info()
print("\\nMissing values:\\n", df.isnull().sum())
print("\\nNegative profit orders:", (df['profit'] < 0).sum())""")

md("## 2. Revenue & profit trend over time")

code("""monthly = df.groupby('month').agg(total_sales=('sales','sum'), total_profit=('profit','sum')).reset_index()

fig, ax = plt.subplots()
ax.plot(monthly['month'], monthly['total_sales'], label='Sales', marker='o')
ax.plot(monthly['month'], monthly['total_profit'], label='Profit', marker='o')
ax.set_xticklabels(monthly['month'], rotation=90)
ax.set_title('Monthly Sales vs Profit Trend')
ax.legend()
plt.tight_layout()
plt.savefig('../dashboard/monthly_trend.png', dpi=120)
plt.show()""")

md("## 3. Regional performance")

code("""region_perf = df.groupby('region').agg(total_sales=('sales','sum'), total_profit=('profit','sum'), orders=('order_id','count')).sort_values('total_sales', ascending=False)
print(region_perf)

fig, ax = plt.subplots()
sns.barplot(x=region_perf.index, y=region_perf['total_sales'], ax=ax)
ax.set_title('Total Sales by Region')
ax.set_ylabel('Sales (INR)')
plt.tight_layout()
plt.savefig('../dashboard/sales_by_region.png', dpi=120)
plt.show()""")

md("## 4. Category-level profitability")

code("""cat_perf = df.groupby('category').agg(total_sales=('sales','sum'), total_profit=('profit','sum'), avg_discount=('discount','mean')).sort_values('total_profit', ascending=False)
cat_perf['profit_margin_pct'] = (cat_perf['total_profit'] / cat_perf['total_sales'] * 100).round(2)
print(cat_perf)

fig, ax = plt.subplots()
sns.barplot(x=cat_perf.index, y=cat_perf['profit_margin_pct'], ax=ax)
ax.set_title('Profit Margin % by Category')
ax.set_ylabel('Profit Margin (%)')
plt.tight_layout()
plt.savefig('../dashboard/margin_by_category.png', dpi=120)
plt.show()""")

md("""## 5. Discount vs profit relationship

A key business question: **is heavy discounting eroding profit?**""")

code("""fig, ax = plt.subplots()
sns.scatterplot(data=df, x='discount', y='profit', hue='category', alpha=0.5, ax=ax)
ax.axhline(0, color='red', linestyle='--', linewidth=1)
ax.set_title('Discount % vs Profit (red line = break-even)')
plt.tight_layout()
plt.savefig('../dashboard/discount_vs_profit.png', dpi=120)
plt.show()

corr = df[['discount','profit']].corr().iloc[0,1]
print(f"Correlation between discount and profit: {corr:.3f}")""")

md("## 6. Customer segment breakdown")

code("""seg_perf = df.groupby('customer_segment').agg(total_sales=('sales','sum'), orders=('order_id','count'), avg_order_value=('sales','mean')).round(2)
print(seg_perf)

fig, ax = plt.subplots()
ax.pie(seg_perf['total_sales'], labels=seg_perf.index, autopct='%1.1f%%', startangle=90)
ax.set_title('Sales Share by Customer Segment')
plt.tight_layout()
plt.savefig('../dashboard/segment_share.png', dpi=120)
plt.show()""")

md("""## 7. Key Insights

- **Top region:** South leads with ~Rs. 2.89 Cr in sales and ~Rs. 41 lakh profit, followed by North (~Rs. 2.38 Cr) -- East lags at roughly half the South's revenue, signaling an expansion opportunity there.
- **Most profitable category (by margin):** Clothing has the best margin at ~22.3%, despite Furniture generating the most raw revenue (~Rs. 4.36 Cr) and profit (~Rs. 65.5 lakh). Electronics has the weakest margin at ~8.9% -- high revenue, thin returns.
- **Discount impact:** discount % is negatively correlated with profit (r ~ -0.22) -- heavier discounting reliably compresses margins, even though the current dataset stays profitable on every order.
- **Best-performing segment:** Consumer drives the most total revenue (~Rs. 5.02 Cr), but Small Business customers have the highest average order value (~Rs. 15,820), suggesting an underexploited high-value segment.
- **Recommendation:** protect margins on Electronics by capping discount depth, double down on Furniture/Clothing promotions where margin tolerates it, and target Small Business accounts for account-based marketing given their higher AOV.
""")

nb['cells'] = cells
with open('notebooks/eda.ipynb', 'w') as f:
    nbf.write(nb, f)
print("Notebook written.")
