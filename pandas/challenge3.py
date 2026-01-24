import pandas as pd
df=pd.read_csv("emp.csv")
grouped=df.groupby('Department')
mean=grouped['Salary'].mean()
max1=grouped['Salary'].max()
min1=grouped['Salary'].min()


department_data = {
    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR'],
    'Gender': ['M', 'F', 'F', 'M', 'M'],
    'Location': ['San Francisco', 'Chicago', 'New York','a','b']
}
df_Dep=pd.DataFrame(department_data)
df_Dep.to_csv('dep.csv',index=False)
#now merging this with department with emp.csv
df_merge=pd.merge(df,df_Dep,on='Department',how='left') #here i used left because emp.csv file hase more number of rows so to include all those we use left join
table=pd.pivot_table(df_merge,values='Salary',index='Department',columns='Gender')
print('mean is\n',mean,'\n max1\n',max1,'\n min1\n ',min1,'\n df_merge is\n',df_merge,'\ntable is\n',table)
