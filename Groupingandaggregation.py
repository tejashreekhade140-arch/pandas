import pandas as pd
#Concatenating dataframes
group1=pd.DataFrame({
    "name":["Swara","Bharat"],
    "marks":[85,78]
})

group2=pd.DataFrame({
    "name":["Charu","Dev"],
    "marks":[65,95]
})

combined=pd.concat(
    [group1,group2],
    ignore_index=True
)
print(combined)

#Merging two dataframes
student=pd.DataFrame({
    "Rno":[101,102,103],
    "Name":["Ashish","Charu","Dev"]
})
marks=pd.DataFrame({
    "Rno":[101,102,103],
    "Python":[78,65,85],
    "DSA":[87,84,96],
    "ADBMS":[85,86,86],
    "NT":[74,65,70]
})
result=pd.merge(
    student,
    marks,
    on="Rno"
)
print(result)