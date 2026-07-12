-- ============================================================
-- Retail Sales Analytics -- SQL Query Set
-- Run against the `retail_sales` table (see load_data.sql)
-- ============================================================

-- 1. Total sales and profit by region, ranked
SELECT
    region,
    ROUND(SUM(sales), 2)  AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    COUNT(*)              AS order_count
FROM retail_sales
GROUP BY region
ORDER BY total_sales DESC;

-- 2. Monthly revenue trend
SELECT
    strftime('%Y-%m', order_date) AS month,
    ROUND(SUM(sales), 2)  AS monthly_sales,
    ROUND(SUM(profit), 2) AS monthly_profit
FROM retail_sales
GROUP BY month
ORDER BY month;

-- 3. Category profitability ranked by margin %
SELECT
    category,
    ROUND(SUM(sales), 2)  AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS margin_pct
FROM retail_sales
GROUP BY category
ORDER BY margin_pct DESC;

-- 4. Top 10 highest-value orders
SELECT order_id, order_date, region, category, product, sales, profit
FROM retail_sales
ORDER BY sales DESC
LIMIT 10;

-- 5. Running total of sales over time (window function)
SELECT
    order_date,
    sales,
    SUM(sales) OVER (ORDER BY order_date) AS running_total_sales
FROM retail_sales
ORDER BY order_date
LIMIT 50;

-- 6. Rank products within each category by total sales (window function)
SELECT category, product, total_sales, rnk
FROM (
    SELECT
        category,
        product,
        ROUND(SUM(sales), 2) AS total_sales,
        RANK() OVER (PARTITION BY category ORDER BY SUM(sales) DESC) AS rnk
    FROM retail_sales
    GROUP BY category, product
)
WHERE rnk <= 3
ORDER BY category, rnk;

-- 7. Customer segment performance with average order value
SELECT
    customer_segment,
    COUNT(*) AS orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(AVG(sales), 2) AS avg_order_value,
    ROUND(SUM(profit), 2) AS total_profit
FROM retail_sales
GROUP BY customer_segment
ORDER BY total_sales DESC;

-- 8. Month-over-month sales growth (window function: LAG)
SELECT
    month,
    monthly_sales,
    ROUND(
        (monthly_sales - LAG(monthly_sales) OVER (ORDER BY month))
        * 100.0 / LAG(monthly_sales) OVER (ORDER BY month), 2
    ) AS mom_growth_pct
FROM (
    SELECT
        strftime('%Y-%m', order_date) AS month,
        SUM(sales) AS monthly_sales
    FROM retail_sales
    GROUP BY month
);

-- 9. High-discount orders and their profit impact
SELECT
    region,
    category,
    COUNT(*) AS order_count,
    ROUND(AVG(discount) * 100, 1) AS avg_discount_pct,
    ROUND(AVG(profit), 2) AS avg_profit
FROM retail_sales
WHERE discount >= 0.20
GROUP BY region, category
ORDER BY avg_profit ASC;

-- 10. Shipping mode usage vs average delivery-relevant sales
SELECT
    ship_mode,
    COUNT(*) AS orders,
    ROUND(AVG(sales), 2) AS avg_sales,
    ROUND(SUM(sales), 2) AS total_sales
FROM retail_sales
GROUP BY ship_mode
ORDER BY total_sales DESC;
