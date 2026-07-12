-- Table schema for retail_sales
-- (populate via sql/load_data.py, or import data/retail_sales.csv directly
--  into any SQL engine's GUI import tool)

CREATE TABLE IF NOT EXISTS retail_sales (
    order_id          TEXT PRIMARY KEY,
    order_date        DATE,
    ship_date         DATE,
    ship_mode         TEXT,
    customer_segment  TEXT,
    region            TEXT,
    city              TEXT,
    category          TEXT,
    product           TEXT,
    quantity          INTEGER,
    discount          REAL,
    sales             REAL,
    profit            REAL
);
