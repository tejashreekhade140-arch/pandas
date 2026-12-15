#Data Transformation
import pandas as pd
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
