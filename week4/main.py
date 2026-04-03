import pandas as pd
import matplotlib.pyplot as plt
import os

# # Create folders if not exist
# os.makedirs('visualizations', exist_ok=True)

# -------------------------------
# 1. Load Data with Error Handling
# -------------------------------
try:
    df = pd.read_csv('sales_data.csv')
except FileNotFoundError:
    print("❌ Error: File not found! Put file inside data/ folder")
    exit()

# -------------------------------
# 2. Data Validation
# -------------------------------
if df.empty:
    print("❌ Dataset is empty!")
    exit()

# Clean column names
df.columns = df.columns.str.strip()

print("✅ Columns:", df.columns)

# -------------------------------
# 3. Data Cleaning
# -------------------------------
df.dropna(inplace=True)

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df.dropna(subset=['Date'], inplace=True)

# Create Month column
df['Month'] = df['Date'].dt.month

# -------------------------------
# 4. Analysis
# -------------------------------

# 🔹 Sales by Product
product_sales = df.groupby('Product')['Total_Sales'].sum()

# 🔹 Monthly Sales Trend
monthly_sales = df.groupby('Month')['Total_Sales'].sum()

# 🔹 Region-wise Sales (Extra)
region_sales = df.groupby('Region')['Total_Sales'].sum()

# -------------------------------
# 5. Visualization
# -------------------------------

# Bar Chart: Sales by Product
plt.figure()
product_sales.plot(kind='bar')
plt.title('Sales by Product')
plt.xlabel('Product')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('visualizations/sales_by_product.png')
plt.close()

# Line Chart: Monthly Sales Trend
plt.figure()
monthly_sales.plot(kind='line', marker='o')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.savefig('visualizations/monthly_sales_trend.png')
plt.close()

# Pie Chart: Region-wise Sales
plt.figure()
region_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title('Sales Distribution by Region')
plt.ylabel('')
plt.tight_layout()
plt.savefig('visualizations/region_sales_pie.png')
plt.close()

# -------------------------------
# 6. Insights
# -------------------------------
print("\n📊 ===== INSIGHTS =====")

print("\n🏆 Top Selling Product:")
print(product_sales.idxmax(), "->", product_sales.max())

print("\n📅 Best Month:")
print(monthly_sales.idxmax(), "->", monthly_sales.max())

print("\n🌍 Top Region:")
print(region_sales.idxmax(), "->", region_sales.max())

print("\n✅ Analysis Complete! Check 'visualizations/' folder.")