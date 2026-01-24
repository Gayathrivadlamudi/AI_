import pandas as pd
df=pd.DataFrame({
    'Name':['Aliayanka','bhanu','Ram'],
    'salary':[3400000000,323000000000000000,3430000000000000000000000],
})
df['bonus']=df['salary']*0.2#this will add new column for our dataframe
print(df,'\n')

#updating an existing column
df['salary']=df['salary']*0.7
print(df,'\n')

#we can also delete the rows and cols 
df.drop('bonus',axis=1,inplace=True)
#here axis=1 means a column and inplace true means premently delete the column from dataframe
#that only axis=0 means row
print(df,'\n')
