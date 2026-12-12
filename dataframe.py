import pandas as pd
data ={
    "Student Name":["Rohit","Arya","Swara","Ketan"],
    "Python":[78,97,45,34],
    "DSA":[89,76,15,90],
    "ADBMS":[88,78,67,22],
    "NT":[12,23,45,67]
}
df=pd.DataFrame(data)
print(df)

#Data Drame Properties
print(df.shape) #Find rows and columns
print(df.columns) #Find All Column names using this 
print(df.index) # record 
print(df.dtypes) #Datatypes
print(df.size) #total elements 

#Selecting rows and columns 
#1. Select one Column
print(df["Student Name"])

#2. Select Multiple Columns
print(df[["Student Name","Python"]])