import pandas as pd
df=pd.read_csv("data.csv")

"""data cleaning"""
#drop irrelevant column
df=df.drop(columns=["Legendary"])

#handling missing data
df=df.dropna(subset=["Type2"])


#fill value not available
df=df.fillna(0)
df=df.fillna({"Type2":"yes"})


#fix inconsistent values
df["Type1"]=df["Type1"].replace({"Grass":"GRASS","Fire":"FIRE"})


#standardize size
df["Type2"]=df["Type2"].str.upper()


# remove duplicates
df.drop_duplicates()
print(df.to_string())