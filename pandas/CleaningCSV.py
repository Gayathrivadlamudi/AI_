import pandas as pd
#load messy CSV means the csv file have missing values
df=pd.read_csv('messyData.csv')
print(df.head())
#handling missing values
print('\n',df.isnull()) #it gives true if there is a missing value or else false
print('\n',df.isnull().sum()) #it gives total no.of missing values in each column
#we can handle missing values by removing entire row which have empty value
print("before droping rows\n",df)
df1=df.dropna()
print(df1,'\n this is dataframe after deleting empty missing values')
 

 #or we can replace missing values with other values
df['Salary']=df['Salary'].fillna(0)
df['Department']=df['Department'].fillna('AI Engineer')

#we can also fix incorrect DataType
print(df['Salary'].dtype)
df['Salary']=df['Salary'].str.replace(',','')
df['Salary']=df['Salary'].astype(float) #if we do this it will give error because the salary contains , so we need to remove 

print(df['Salary'].dtype)

#we can remove extra spaces at end and begin in names
print(df)
df['Name']=df['Name'].str.strip()
print(df)
