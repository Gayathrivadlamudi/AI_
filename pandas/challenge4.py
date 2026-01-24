import pandas as pd
#Load a dataset
df=pd.read_csv('messyData.csv')
#Clean & preprocess it
#removing , and spaces
df['Salary']=df['Salary'].str.replace(',','')
df['Name']=df['Name'].str.strip()

#in cleaning first we need to replace the missing values
df['Salary']=df['Salary'].fillna(1000000)
df['Department']=df['Department'].fillna('AI Engineer')



#Group by multiple columns
#convert Salary to int
df['Salary']=df['Salary'].astype(int)
grouped=df.groupby(['Department',"Gender"])['Salary'].mean()
print(grouped)

#creating pivot table
pivot=pd.pivot_table(df,values='Salary',index='Department',columns='Gender',aggfunc='mean')
print(pivot)
#convert grouped and pivot to csv
grouped.to_csv("grouped_df")
pivot.to_csv("pivot_df")