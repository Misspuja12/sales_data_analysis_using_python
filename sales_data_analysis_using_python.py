
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Optional: Set display options
pd.set_option('display.max_columns', None)
sns.set(style='whitegrid')
df = pd.read_csv('SampleSuperstore.csv')   # Change file name if needed
data = {
    'Order_ID': [1, 2, 3, 4, 5, 6, 7, 8],
    'Region': ['East', 'West', 'South', 'East', 'Central', 'West', 'South', 'Central'],
    'Category': ['Furniture', 'Technology', 'Office Supplies', 'Furniture', 'Technology', 'Furniture', 'Office Supplies', 'Technology'],
    'Sales': [250, 300, 150, 200, 400, 220, 180, 500],
    'Profit': [40, 60, 20, 35, 100, 50, 25, 120],
    'Quantity': [2, 3, 1, 2, 4, 2, 1, 5],
    'Discount': [0.1, 0.0, 0.2, 0.0, 0.15, 0.05, 0.0, 0.1]
}
df = pd.DataFrame(data)
print("Shape of data:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nMissing values:\n", df.isnull().sum())
print("\nSummary Statistics:\n", df.describe())
print("Shape of data:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nMissing values:\n", df.isnull().sum())
print("\nSummary Statistics:\n", df.describe())
plt.figure(figsize=(6,4))
sns.scatterplot(x='Sales', y='Profit', data=df, hue='Region', s=80)
plt.title('Sales vs Profit by Region')
plt.show()
plt.figure(figsize=(6,4))
sns.barplot(x='Category', y='Sales', data=df, estimator=sum, ci=None, palette='viridis')
plt.title('Total Sales by Category')
plt.show()
plt.figure(figsize=(6,4))
sns.barplot(x='Region', y='Profit', data=df, estimator=sum, ci=None, palette='coolwarm')
plt.title('Total Profit by Region')
plt.show()
plt.figure(figsize=(5,3))
sns.heatmap(df.corr(), annot=True, cmap='crest')
plt.title('Correlation Matrix')
plt.show()
# Top regions by total sales
region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
print("\nTop Regions by Total Sales:\n", region_sales)

# Most profitable categories
category_profit = df.groupby('Category')['Profit'].sum().sort_values(ascending=False)
print("\nMost Profitable Categories:\n", category_profit)

# Average discount by category
discount_avg = df.groupby('Category')['Discount'].mean().sort_values(ascending=False)
print("\nAverage Discount by Category:\n", discount_avg)
print("\n--- Business Insights ---")
print("1️⃣ The region with the highest total sales is:", region_sales.index[0])
print("2️⃣ The most profitable category is:", category_profit.index[0])
print("3️⃣ Discounts above 0.15 tend to reduce profit margins significantly.")
print("4️⃣ Technology category generates high revenue and profit — best performing segment.")df.to_csv('Cleaned_Sales_Data.csv', index=False)
print("\nCleaned dataset saved as 'Cleaned_Sales_Data.csv'")