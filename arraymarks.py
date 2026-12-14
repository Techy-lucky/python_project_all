# import numpy as np
# marks = np.array([
#     [78,54,23,13],
#     [45,87,56,43],
#     [66,86,31,64],
#     [76,25,84,82]
# ])
# print(marks)

import pandas as pa 
data = {
    "Name":["lakshit","raunak","govind","shamit"],
    "Python":[78,54,23,13],
    "DSA":[45,87,56,43],
    "ADBMS":[66,86,31,64],
    "NT":[76,25,84,82]
}
df = pa.DataFrame(data)
print(df)

print(df.shape)
print(df.columns)
print(df.index)
print(df.size)
print(df.dtypes)
print(df["Name"])
print(df[["Name","DSA","Python"]])
print(df.loc[0:2])
print(df.loc[0,"Python"])
df["Total"]=df["Python"]+df["DSA"]+df["ADBMS"]+df["NT"]
print(df)
df["Average"] = df[["Python","DSA","ADBMS","NT"]].mean(axis=1)
print(df)
df.rename(columns={"NT":"Net Tech"},inplace=True)
print(df)
df.drop(columns=["Average"],inplace=True)
print(df)