import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="darkgrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Load data
df = pd.read_csv("data/sales.csv")

# ------------------ DATA CLEANING ------------------
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

df['Order Date'] = pd.to_datetime(df['Order Date'])

# Feature Engineering
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Month Name'] = df['Order Date'].dt.strftime('%b')
df['Profit Margin'] = df['Profit'] / df['Sales']


# ------------------ KPI METRICS ------------------
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
avg_order_value = df['Sales'].mean()

print(f"Total Sales: {total_sales:,.2f}")
print(f"Total Profit: {total_profit:,.2f}")
print(f"Average Order Value: {avg_order_value:,.2f}")

# ------------------ TIME SERIES ANALYSIS ------------------
monthly_sales = df.groupby(['Year', 'Month'])['Sales'].sum().reset_index()

# Convert to datetime for plotting
monthly_sales['Date'] = pd.to_datetime(monthly_sales[['Year', 'Month']].assign(DAY=1))

# Growth Rate
monthly_sales['Growth %'] = monthly_sales['Sales'].pct_change() * 100

# Plot Sales Trend
plt.plot(monthly_sales['Date'], monthly_sales['Sales'], marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.show()

# ------------------ REGION PERFORMANCE ------------------
region_sales = df.groupby('Region')['Sales'].sum().sort_values()

region_sales.plot(kind='barh', title='Sales by Region')
plt.show()

# ------------------ TOP PRODUCTS ------------------
top_products = df.groupby('Product Name')['Sales'].sum().nlargest(10)

top_products.plot(kind='bar')
plt.title("Top 10 Products")
plt.xticks(rotation=45)
plt.show()

# ------------------ PROFITABILITY ANALYSIS ------------------
category_profit = df.groupby('Category')['Profit'].sum()

category_profit.plot(kind='bar', title='Profit by Category')
plt.show()

# Profit Margin by Category
margin = df.groupby('Category')['Profit Margin'].mean()
margin.plot(kind='bar', title='Avg Profit Margin by Category')
plt.show()

# ------------------ CUSTOMER SEGMENTATION (BASIC RFM) ------------------
rfm = df.groupby('Customer ID').agg({
    'Order Date': lambda x: (df['Order Date'].max() - x.max()).days,
    'Sales': 'sum',
    'Order ID': 'count'
})

rfm.columns = ['Recency', 'Monetary', 'Frequency']

# Segment Customers
rfm['Segment'] = pd.qcut(rfm['Monetary'], 4, labels=['Low', 'Medium', 'High', 'VIP'])

print("\nCustomer Segments:\n", rfm['Segment'].value_counts())

# ------------------ CORRELATION HEATMAP ------------------
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title("Correlation Matrix")
plt.show()

# ------------------ SAVE CLEAN DATA ------------------
df.to_csv("data/cleaned_sales_data_advanced.csv", index=False)

# ------------------ FINAL INSIGHTS ------------------
print("\n--- INSIGHTS ---")
print("Best Region:", region_sales.idxmax())
print("Top Product:", top_products.idxmax())
print("Best Category (Profit):", category_profit.idxmax())
print("Most Profitable Month:", monthly_sales.loc[monthly_sales['Sales'].idxmax(), 'Date']) 
