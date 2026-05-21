import pandas as pd

# 1. Load the freshly cleaned data
# (Ensure project.py and sales_data.csv are in the same folder)
df = pd.read_csv('sales_data.csv',encoding='utf-8-sig')

# Clean up any hidden spaces in column names
df.columns = df.columns.str.strip()

# 2. Convert Data Types for proper calculation
df['Date'] = pd.to_datetime(df['Date'])
df['Sales'] = pd.to_numeric(df['Sales'])
df['Quantity'] = pd.to_numeric(df['Quantity'])

print("=============================================")
print("     BUSINESS SALES PERFORMANCE REPORT       ")
print("=============================================\n")

# 3. Overall Revenue
total_revenue = df['Sales'].sum()
print(f"Total Revenue: ${total_revenue:,.2f}")
print("-" * 45)

# 4. Top-Selling Products (by Quantity sold)
top_products = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
print("Top-Selling Products (by Quantity):")
print(top_products.to_string())
print("-" * 45)

# 5. High-Value Categories (by Revenue generated)
top_categories = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
print("High-Value Categories (by Revenue):")
print(top_categories.to_string())
print("-" * 45)

# 6. Regional Performance
regional_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
print("Regional Performance (by Revenue):")
print(regional_sales.to_string())
print("=============================================")


import matplotlib.pyplot as plt
import seaborn as sns

# Set a clean visual theme
sns.set_theme(style="whitegrid")

# Create a figure side-by-side dashboard layout
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Chart 1: Revenue by Category
sns.barplot(ax=axes[0], x=top_categories.index, y=top_categories.values, palette="Blues_r")
axes[0].set_title('Revenue by Product Category', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Total Sales ($)')
axes[0].set_xlabel('Category')

# Chart 2: Regional Performance
sns.barplot(ax=axes[1], x=regional_sales.index, y=regional_sales.values, palette="Greens_r")
axes[1].set_title('Sales Performance by Region', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Total Sales ($)')
axes[1].set_xlabel('Region')

plt.tight_layout()

# Save the dashboard as an image file for your final presentation
plt.savefig('sales_insights_dashboard.png', dpi=300)
print("\nSuccess! 'sales_insights_dashboard.png' has been saved to your project folder.")
plt.show()