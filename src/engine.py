import pandas as pd

class RetailEngine:
    def __init__(self, data_path):
        self.data = pd.read_csv(data_path)

    def get_kpis(self):
        total_sales = self.data['Sales Revenue'].sum()
        total_profit = self.data['Profit'].sum()
        avg_margin = (total_profit / total_sales) * 100 if total_sales > 0 else 0
        total_quantity = self.data['Quantity Sold'].sum()

        return {
            'total_sales': round(total_sales, 2),
            'total_profit': round(total_profit, 2),
            'avg_margin_pct': round(avg_margin, 2),
            'total_quantity': int(total_quantity)
        }

    def analyze_inventory(self):
        # Identify items with low stock (e.g., < 10)
        low_stock = self.data[self.data['Stock Level'] < 10].groupby('Sub-Category').size().reset_index(name='Low Stock Count')
        return low_stock.to_dict('records')

    def analyze_performance(self):
        # Top performing categories by profit
        cat_performance = self.data.groupby('Category')['Profit'].sum().sort_values(ascending=False).to_dict()
        return cat_performance

    def get_trends(self):
        # Monthly sales trend
        self.data['Order Date'] = pd.to_datetime(self.data['Order Date'])
        monthly_sales = self.data.resample('ME', on='Order Date')['Sales Revenue'].sum().reset_index()
        monthly_sales['Order Date'] = monthly_sales['Order Date'].dt.strftime('%Y-%m')
        return monthly_sales.to_dict('records')
