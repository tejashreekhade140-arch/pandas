import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("sales.csv")
print(df.head())

#craete revenue column
df["Revenue"]=df["Quantity"]*df["Price"]
print(df)

#Bar chat- Category wise revenue
cat_revenue=df.groupby("Category")["Revenue"].sum()
print(cat_revenue)

#Visualization
cat_revenue.plot(
    kind="bar",
    color="pink",
    edgecolor="black"
)

plt.title("Category wise revenue")
plt.xlabel("category")
plt.ylabel("Revenue")

plt.xticks(rotation=30)
plt.show()

#pie chart
cat_qty=df.groupby("Category")["Quantity"].sum()
plt.pie(
    cat_qty,
    labels=cat_qty.index,
    autopct="%1.11f%%",
    startangle=90
)
plt.title("Category wise quantity sold")
plt.show()