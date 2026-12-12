# Series is used for undertand the datatype
import pandas as pd
marks=pd.Series([78,89,63,56])
print(marks)

#Creating series with custom index
marks=pd.Series([78,89,63,56],
                index=["Rohit","Arya","Swara","Ketan"]
)
print(marks)

print(marks["Rohit"and "Swara"])
print(marks["Ketan"])

#Series Operations
print(marks.mean())
print(marks.min())
print(marks.max())
print(marks.sum())