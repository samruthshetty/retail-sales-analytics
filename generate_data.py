import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

n = 6000

regions = ['South', 'North', 'West', 'East']
cities = {
    'South': ['Bengaluru', 'Chennai', 'Hyderabad', 'Kochi'],
    'North': ['Delhi', 'Chandigarh', 'Lucknow', 'Jaipur'],
    'West': ['Mumbai', 'Pune', 'Ahmedabad', 'Surat'],
    'East': ['Kolkata', 'Bhubaneswar', 'Patna', 'Guwahati']
}
categories = {
    'Electronics': ['Headphones', 'Smartwatch', 'Bluetooth Speaker', 'Power Bank', 'Laptop Stand'],
    'Furniture': ['Office Chair', 'Study Table', 'Bookshelf', 'Bed Frame', 'Sofa'],
    'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Kurta', 'Sneakers'],
    'Home & Kitchen': ['Mixer Grinder', 'Non-stick Pan', 'Water Bottle', 'Storage Box', 'Table Lamp'],
    'Stationery': ['Notebook Set', 'Pen Drive', 'Backpack', 'Desk Organizer', 'Whiteboard']
}
segments = ['Consumer', 'Corporate', 'Small Business']
ship_modes = ['Standard', 'Express', 'Same Day']

start_date = datetime(2023, 1, 1)
end_date = datetime(2025, 12, 31)
date_range_days = (end_date - start_date).days

rows = []
for i in range(n):
    region = np.random.choice(regions, p=[0.32, 0.28, 0.25, 0.15])
    city = np.random.choice(cities[region])
    category = np.random.choice(list(categories.keys()))
    product = np.random.choice(categories[category])
    segment = np.random.choice(segments, p=[0.55, 0.30, 0.15])
    ship_mode = np.random.choice(ship_modes, p=[0.6, 0.3, 0.1])

    order_date = start_date + timedelta(days=int(np.random.uniform(0, date_range_days)))
    ship_days = {'Standard': 5, 'Express': 2, 'Same Day': 0}[ship_mode]
    ship_date = order_date + timedelta(days=ship_days)

    base_price = {
        'Electronics': np.random.uniform(800, 15000),
        'Furniture': np.random.uniform(2000, 25000),
        'Clothing': np.random.uniform(400, 3500),
        'Home & Kitchen': np.random.uniform(300, 6000),
        'Stationery': np.random.uniform(100, 2000),
    }[category]

    quantity = np.random.randint(1, 6)
    discount = np.random.choice([0, 0.05, 0.1, 0.15, 0.2, 0.3], p=[0.35, 0.2, 0.2, 0.12, 0.08, 0.05])
    sales = round(base_price * quantity * (1 - discount), 2)

    margin_rate = {
        'Electronics': 0.12, 'Furniture': 0.18, 'Clothing': 0.25,
        'Home & Kitchen': 0.20, 'Stationery': 0.22
    }[category]
    profit = round(sales * margin_rate - (sales * discount * 0.4), 2)

    rows.append({
        'order_id': f'ORD-{10000+i}',
        'order_date': order_date.strftime('%Y-%m-%d'),
        'ship_date': ship_date.strftime('%Y-%m-%d'),
        'ship_mode': ship_mode,
        'customer_segment': segment,
        'region': region,
        'city': city,
        'category': category,
        'product': product,
        'quantity': quantity,
        'discount': discount,
        'sales': sales,
        'profit': profit
    })

df = pd.DataFrame(rows)
df.to_csv('data/retail_sales.csv', index=False)
print(df.shape)
print(df.head())
