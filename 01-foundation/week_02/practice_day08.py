import pandas as pd
print(pd.__version__)

"""series in list"""
names=["raj","shreyas","mandya","mysore"]
series=pd.Series(names)
print(series)

marks=[12,23,45,56,67]
sub=["kan","eng","math","sci","social"]
series=pd.Series(marks,index=sub,name="shreyas")
print(series)

"""use loc and iloc"""
data=[1,2,3,4,5]
series=pd.Series(data,index=["a","b","c","d","e"])
series.loc["e"]=400
print(series.loc["e"])
print(series.iloc[1])

"""series in dict"""
marks={"math":67,"sci":78,"kan":100,"eng":45}
series=pd.Series(marks)
print(series)

"""series attribute"""
x=pd.Series([1,2,3,4,5,6,7,8,9])
print(x.size)
print(x.is_unique)
print(x.index)
print(x.values)
print(x[1:4])
"""fancy indexing"""
print(x[[1,2,3]])

"""filters"""
print(pd.Series(series<100))


"""dataframe"""
student_data=[[10,20,30,40],[50,60,70,80],[12,3,45,66]]
df=pd.DataFrame(student_data,columns=["iq","age","height","weight"])
print(df)

"""dataframe dict"""
data={"name":["raju","ramu","bheem"],
      "age":[23,43,44]}
df=pd.DataFrame(data)
# add new column
df["job"]=["cook","n/a","ceo"]

#add new row
new_row=pd.DataFrame([{"name":"ganapa",
                       "age":34,
                       "job":"sleep"}],index=[3])
df=pd.concat([df,new_row])
print(df)
"""DataFrame work"""
df=pd.read_csv("data.csv")
print(df.head())
print(df.tail())
print(df.columns)
df.info()
print(df.describe())

