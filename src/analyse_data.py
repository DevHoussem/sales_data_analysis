import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
#prepare input and output files
base_dir=Path(__file__).resolve().parent.parent
input_file=base_dir/"data"/"processed"/"SuperStoreOrders_cleaned.csv"
output_dir=base_dir/"reports"
output_dir.mkdir(parents=True,exist_ok=True)
#prepare dataset
df=pd.read_csv(input_file)
df["order_date"] = pd.to_datetime(df["order_date"])
print("\n",print("rows", df.shape[0], "columns", df.shape[1]))
#general business KPIs
total_sales=df["sales"].sum()
total_profit=df["profit"].sum()
total_orders = df["order_id"].nunique()
total_customers=df["customer_name"].nunique()
total_quantity=df["quantity"].sum()
if total_sales!=0:
    kpi_calculation=(total_profit/total_sales)*100
else:
    kpi_calculation=0
print("\nBusiness KPIs")
print(f"total sales: {total_sales:,.2f}")
print(f"total profit: {total_profit:,.2f}")
print(f"total orders: {total_orders}")
print(f"total customers: {total_customers}")
print(f"total quantity Sold: {total_quantity:,.0f}")
print(f"profit margin: {kpi_calculation:.2f}%")
#sales by category
sales_by_category = df.groupby("category")["sales"].sum().sort_values(ascending=False)
print("\nSales by Category:")
print(sales_by_category)
#profit by category
profit_by_category = df.groupby("category")["profit"].sum().sort_values(ascending=False)
print("\nProfit by Category:")
print(profit_by_category)
#sales by region
sales_by_region = df.groupby("region")["sales"].sum().sort_values(ascending=False)
print("\nSales by Region:")
print(sales_by_region)
#profit by region
profit_by_region = df.groupby("region")["profit"].sum().sort_values(ascending=False)
print("\nProfit by Region:")
print(profit_by_region)
#top 10 sub-categories
top_10 = df.groupby("sub_category")["sales"].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Sub-Categories by Sales:")
print(top_10)
#monthly sales
df["month"]=df["order_date"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("month")["sales"].sum().sort_index()
print("\nMonthly Sales:")
print(monthly_sales)
#visualizations
sns.set(style="whitegrid")
#chart 1: sales by category
plt.figure(figsize=(10,6))
sns.barplot(x=sales_by_category.index, y=sales_by_category.values)
plt.title("total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.savefig(output_dir/"sales_by_category.png")
plt.show()
#chart 2: profit by region
plt.figure(figsize=(10,6))
sns.barplot(x=profit_by_region.index, y=profit_by_region.values)
plt.title("total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.savefig(output_dir/"profit_by_region.png")
plt.show()
#chart 3: monthly sales
plt.figure(figsize=(12,6))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.savefig(output_dir/"monthly_sales.png")
plt.show()
#chart 4:top 10 sub-categories
plt.figure(figsize=(12,6))
sns.barplot(x=top_10.index, y=top_10.values)
plt.title("Top 10 Sub-Categories by Sales")
plt.xlabel("Sub-Category")
plt.ylabel("Sales")
plt.savefig(output_dir/"top_10_sub_categories.png")
plt.show()
#export analysis results
sales_by_category.to_csv(output_dir/"sales_by_category.csv")
profit_by_category.to_csv(output_dir/"profit_by_category.csv")
sales_by_region.to_csv(output_dir/"sales_by_region.csv")
top_10.to_csv(output_dir/"top_10_sub_categories.csv")
monthly_sales.to_csv(output_dir/"monthly_sales.csv")
