
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('ecommerce_sales_data.csv')

# Total revenue
print("Total Revenue:", df['revenue'].sum())

# Top products
top_products = df.groupby('product_name')['quantity'].sum().sort_values(ascending=False)
print(top_products)

# Revenue by city
city_sales = df.groupby('city')['revenue'].sum()
print(city_sales)

# Plot monthly revenue
df['order_date'] = pd.to_datetime(df['order_date'])
df['month'] = df['order_date'].dt.to_period('M')

monthly_sales = df.groupby('month')['revenue'].sum()

plt.figure(figsize=(10,5))
monthly_sales.plot()
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.grid(True)
plt.show()
