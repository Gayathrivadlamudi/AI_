import pandas as pd
df=pd.DataFrame({
  'Name':['a','b','c'],
    'age':[32,None,None]
})
print(df.isnull) #it returns true if data is missing
print(df.notnull) #it returns true if data is present
#filling missing data by another number
df['age']=df['age'].fillna(23)
print(df,'age wihtout using mean but using fillna\n')
#we can also do like

df['age']=df['age'].fillna(df['age'].mean())
print(df,'filling spaces by using this age for mean \n')

#we can also use median
df['age']=df['age'].fillna(df['age'].median())
print(df)

#and we remove rows or columns which have NAN by using inplace=True
df=pd.DataFrame({
  'Name':['a','b','c'],
    'age':[32,None,None]
})
df.dropna(inplace=True) #this deletes the rows which have NAN
print(df,'deleting the rows\n')
df=pd.DataFrame({
  'Name':['a','b','c'],
    'age':[32,None,None]
})
df.dropna(inplace=True,axis=1)
print(df,'removes cols ,\n')

