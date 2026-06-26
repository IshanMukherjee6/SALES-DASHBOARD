import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
 
# 1. Create sample sales data 
np.random.seed(42)

dates=pd.date_range(start="2025-01-01",periods=180,freq="D")
products=["Laptop","Phone","Tablet"]
regions=["North","South","East","West"]

df=pd.DataFrame({
    "Date":np.random.choice(dates,500),
    "Product":np.random.choice(products,500),
    "Region":np.random.choice(regions,500),
    "Units_Sold":np.random.randint(1,20,500),
    "Units_Price":np.random.randint(500,5000,500)
})
df["Sales"]=df["Units_Sold"]*df["Units_Price"]

# 2. KPI calculations
total_sales= df["Sales"].sum()
total_units= df["Units_Sold"].sum()
average_order_value=df["Sales"].mean()
top_product=df.groupby("Product")["Sales"].sum().idxmax()

print("SALES DASHBOARD KPIs")
print("-"*30)
print(f"Total Sales:₹{total_sales:,.0f}")
print(f"Total Units Sold:₹{total_units:,}")
print(f"Average Order Value:₹{average_order_value:,.0f}")
print(f"Top Product:{top_product}")

#3. Prepare dashboard data
monthly_sales=(df.groupby(df["Date"].dt.to_period("M"))["Sales"].sum())
product_sales=(df.groupby("Product")["Sales"].sum().sort_values(ascending=False))
region_sales=(df.groupby("Region")["Sales"].sum().sort_values(ascending=False))

#4. Create Dashboard charts
fig,axes=plt.subplots(2,2,figsize=(14,10))
fig.suptitle("Sales Dashboard",fontsize=18,fontweight="bold")

#Monthly Sales Trend
axes[0,0].plot(monthly_sales.index.astype(str),
               monthly_sales.values,
               marker="o")
axes[0,0].set_title("Monthly Sales Trend")
axes[0,0].set_xlabel("Month")
axes[0,0].set_ylabel("Sales (₹) ")
axes[0,0].tick_params(axis="x",rotation=45)
axes[0,0].grid(True)

#Sales by Product
axes[0,1].bar(product_sales.index,product_sales.values)
axes[0,1].set_title("Sales by Product")
axes[0,1].set_xlabel("Product")
axes[0,1].set_ylabel("Sales (₹) ")
 
#Sales by Region
axes[1,0].bar(region_sales.index,region_sales.values)
axes[1,0].set_title("Sales by Region")
axes[1,0].set_xlabel("Region")
axes[1,0].set_ylabel("Sales (₹) ")

#Product Share Pie Chart
axes[1,1].pie(product_sales.values,
              labels=product_sales.index,
              autopct="%1.1f%%",
              startangle=90)
axes[1,1].set_title("Product Sales Share")
plt.tight_layout()
plt.show()