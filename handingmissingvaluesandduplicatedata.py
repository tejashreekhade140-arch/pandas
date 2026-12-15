import pandas as pd
data={
    "name":["Rohan","Harshita","Tanay","Chitra","Chitra"],
    "marks":[78,65,None,85,85],
    "attendance":[72,56,42,None,None]
}
df=pd.DataFrame(data)
print(df)

#Identify Missing values
print(df.isnull())

#Count the missing values column wise
print(df.isnull().sum())

#how to Remove the recordds containing missing values
clean_df=df.dropna()
print(clean_df)

#Missing values
df["marks"]=df["marks"].fillna(df["marks"].mean())
df["attendence"]=df["attendance"].fillna(df["attendance"].mean())
print(df)

#idetify duplicates
print(df.duplicated())

#remove duplicates records
df=df.drop_duplicates()
print(df)