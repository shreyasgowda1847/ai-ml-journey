"""aggregate functions"""
from itertools import groupby

import pandas as pd
df=pd.read_csv("data.csv")
# print(df.to_string())

# print(df.mean(numeric_only=True))
# print(df.sum(numeric_only=True))
# print(df.min(numeric_only=True))
# print(df.max(numeric_only=True))
# print("output show total count")
# print(df.count())

#works only single columns
print(df["Height"].mean())
print(df["Weight"].sum())
print(df["Height"].min())
print(df["Height"].max())
print(df["Weight"].min())
print(df["Weight"].max())
print(df["Height"].count())

#groupby function
group=df.groupby("Type1")
print(group["Height"].mean())
print(group["Weight"].sum())