#Data Transformation
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("sales.csv")
print(df)

#Calculate revenue for each order
df["Revenue"]=df["Quantity"]*df["Price"]
print(df)

#Create category based on price 
df["Price_Category"]=df["Price"].apply(
lambda x:"Premium" if x>100
else "Medium " if x>=30
else "Budget"

) 
print(df[["Product","Price","Price_Category"]])

#Calculate Discount and Discounted Price
# 10 % discount on all the products
df["Discount"]=df["Price"]*0.10
df["Disc_Price"]=df["Price"]-df["Discount"]
print(df[[
    "Product",
    "Price",
    "Discount",
    "Disc_Price"
]])

#Apply category specific Discount
#Electronics 10%
#furniture 15%
#Office supplies 15 %
#Stationary 8%
disc_rates={
    "Electronics":0.10,
    "Furniture":0.15,
    "Office Supplies":0.15,
    "Stationary":0.08
}
df["Discount_Rate"]=df["Category"].map(disc_rates)
df["Final_Price"]=(df["Price"]*(1-df["Discount_Rate"]))
print(df[[
    "Product",
    "Category",
    "Price",
    "Discount_Rate",
    "Final_Price"
]])

#Calculate the revenue category wise
category_sales=df.groupby("Category")["Revenue"].sum()
print(category_sales)

#Calculate total  quantity sold category
category_qty=df.groupby("Category")["Quantity"].sum()
print(category_qty)

#Calculate multiple aggregate values
category_report=df.groupby("Category").agg(
    Total_ord=("OrderID","count"),
    Total_qty=("Quantity","sum"),
    Total_rev=("Revenue","sum"),
    Avg_order_revenue=("Revenue","mean"),
    Avg_Unit_Price=("Price","mean")
)
print(category_report.round(2))

#Overall Sales Summary
print("Total Revenue:",df["Revenue"].sum())
print("Total Quantity Sold:",df["Quantity"].sum())
print("Average revenue per order:",df["Revenue"].mean())
print("Highest order revenue:",df["Revenue"].max())
print("Lowest order revenue:",df["Revenue"].min())
print("Total orders :",df["OrderID"].count())

# Data Visualization using Pandas 
#Bar chart-Product revenue
df.groupby("Product")["Revenue"].sum().plot(
    kind="bar",
    title="Product Wise Revenue"
)
plt.show()

cat_summary=df.groupby("Category").agg(
    Total_orders=("OrderID","count"),
    Total_Quantity=("Quantity","sum"),
    Total_revenue=("Revenue","sum"),
    Average_Revenue=("Revenue","mean"),
    Average_Price=("Price","mean")
)
print(cat_summary)

#Compare Category wise quantity and revenue
cat_summary[["Total_Quantity","Total_revenue"]].plot(
    kind="bar",
    subplots=True,
    layout=(1,2),
    figsize=(12,5),
    legend=False

)
plt.tight_layout()
plt.show()

#Top five products by revenue
product_revenue=(
    df.groupby("Product")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print(product_revenue)
product_revenue.plot(
    kind="barh",
    color="teal",
    edgecolor="black"
)
plt.title("Top 5 products by revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")
plt.tight_layout()
plt.show()