import pandas as pd
"""SELECTION"""
df=pd.read_csv("data.csv",index_col="Name")
print(df)    #show above 5 row and below 5 row
#print(df.to_string()) #print all data

"""selection column"""
# print(df["Name"].to_string())
# print(df[["Name","Height","Weight"]])

"""selection by row"""
print(df.loc["Bulbasaur"])
print(df.iloc[0:11])

"""example"""
# pokeman=input("Enter a pokeman name: ")
# try:
#     print(df.loc[pokeman])
# except KeyError:
#     print(f"not found")

"""filtering"""
legendary=df[df["Legendary"]==1]
print(legendary)
tall=df[df["Height"]>2]
print(tall)
big=df[df["Weight"]>100]
print(big)
