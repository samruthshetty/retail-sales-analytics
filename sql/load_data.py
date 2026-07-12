import sqlite3
import pandas as pd

df = pd.read_csv('../data/retail_sales.csv')
conn = sqlite3.connect('retail_sales.db')
df.to_sql('retail_sales', conn, if_exists='replace', index=False)
print("Loaded", len(df), "rows into retail_sales.db")

cur = conn.cursor()
cur.execute("SELECT COUNT(*) FROM retail_sales")
print("Row count check:", cur.fetchone()[0])
conn.close()
