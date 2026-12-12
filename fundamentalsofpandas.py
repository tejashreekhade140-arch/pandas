import numpy as np
marks=np.array([
    [78,97,45,34],
    [89,76,15,90],
    [88,78,67,22],
    [12,23,45,67]
])
print(marks)

import pandas as pd
data ={
    "Python":[78,97,45,34],
    "DSA":[89,76,15,90],
    "ADBMS":[88,78,67,22],
    "NT":[12,23,45,67]
}
#Short for dataframe is (df)
df=pd.DataFrame(data)
print(df)

