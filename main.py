import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set()
plt.rcParams['figure.figsize'] = (10, 6)

df = pd.read_csv("data/sales.csv")

df.drop_duplicates(inplace=True)
df.dropna(inplace=True)
df['Order Date'] = pd.to_datetime(df['Order Date'])

df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

total_sales = df['Sales'].sum()
region_sales = df.groupby('Region')['Sales'].sum()
top_products = df.groupby('Product Name')['Sales'].sum().nlargest(10)
category_profit = df.groupby('Category')['Profit'].sum()

region_sales.plot(kind='barh', title='Sales by Region')
plt.show()

top_products.plot(kind='bar', title='Top Products')
plt.xticks(rotation=45)
plt.show()

sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()

df.to_csv("data/cleaned_sales_data.csv", index=False)

print("Total Sales:", total_sales)
print("Best Region:", region_sales.idxmax())
print("Top Product:", top_products.idxmax())
print("Best Category:", category_profit.idxmax())
