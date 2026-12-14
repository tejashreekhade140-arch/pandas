import pandas as pd
df=pd.read_csv("sales.csv")
print(df)

#Display First 5 records 
print(df.head())

#Display last five records 
print(df.tail()) 

#Check no of rows and columns 
print(df.shape)

#Understand column data types and not null values
print(df.info())

#Statical Summary
print(df.describe()) #only numeric data considers

#Find unique value
print((df["Category"].unique()))

#Count the occurance of each category
print(df["Category"].value_counts())

#Filter the Product based on price>1000
ex_prod=df[df["Price"]>100]
print(ex_prod)

#Filter based on multiple conditions 
result=df[(
    df["Category"]=="Electronics")& #Logical and Both conditions are TRUE
    (df["Price"]>100
)]

#Sort by product price decending order
sorted_df=df.sort_values(
    by="Price",ascending=False
)
print(sorted_df)

#Sort by product price acending order
sorted_df=df.sort_values(
    by="Price",ascending=True
)
print(sorted_df)

#Sort on Multiple Columns
sor_df=df.sort_values(
    by=["Category","Price"],
    ascending=[True,False]
)
print(sor_df)