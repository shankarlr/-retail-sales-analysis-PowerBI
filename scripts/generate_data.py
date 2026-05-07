import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_retail_data(num_rows=1000):
    categories = ['Technology', 'Furniture', 'Office Supplies']
    sub_categories = {
        'Technology': ['Phones', 'Accessories', 'Machines', 'Copiers'],
        'Furniture': ['Chairs', 'Tables', 'Furnishings', 'Bookcases'],
        'Office Supplies': ['Paper', 'Binders', 'Storage', 'Art']
    }
    regions = ['North', 'South', 'East', 'West']

    start_date = datetime(2023, 1, 1)
    data = []

    for i in range(num_rows):
        date = start_date + timedelta(days=np.random.randint(0, 365))
        category = np.random.choice(categories)
        sub_cat = np.random.choice(sub_categories[category])
        region = np.random.choice(regions)

        # Generate some semi-realistic numbers
        quantity = np.random.randint(1, 15)
        unit_cost = np.random.uniform(5, 500)
        # Margin between 5% and 40%
        margin = np.random.uniform(0.05, 0.40)
        unit_price = unit_cost * (1 + margin)

        sales = unit_price * quantity
        total_cost = unit_cost * quantity
        profit = sales - total_cost

        # Current stock level - some items are low stock
        stock_level = np.random.randint(0, 100)

        data.append([
            date.strftime('%Y-%m-%d'),
            category,
            sub_cat,
            round(sales, 2),
            quantity,
            region,
            round(profit, 2),
            round(total_cost, 2),
            stock_level
        ])

    df = pd.DataFrame(data, columns=[
        'Order Date', 'Category', 'Sub-Category', 'Sales Revenue',
        'Quantity Sold', 'Region', 'Profit', 'Cost', 'Stock Level'
    ])

    df.to_csv('retail_data.csv', index=False)
    print(f"Generated {num_rows} rows of retail data in retail_data.csv")

if __name__ == "__main__":
    generate_retail_data()
