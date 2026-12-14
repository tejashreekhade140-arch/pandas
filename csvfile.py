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