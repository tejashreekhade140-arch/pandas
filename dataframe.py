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

#Select row 
print(df.loc[3]) # print marks of 1 student all subject
print(df.loc[1:3]) # it will print 1 to 3 index students marks

#Selecting a perticular Value
print(df.loc[0,"Python"]) #loc-Extract the data from row(0) and column(Python)

#Adding one more column to data frame
df["Total"]=df["Python"]+df["DSA"]+df["ADBMS"]+df["NT"]
print(df)

df["average"]=df[["Python","DSA","ADBMS","NT"]].mean(axis=1)
print(df)


