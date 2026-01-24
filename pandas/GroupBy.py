import pandas as pd
#syntax will be df.groupby('col name')['salary'].mean() first it groups the column by using col name and after in that groups we will caluclate the mean
#and there is aggregate also which allows us to perform various operations on multiple columns at a same time
#by using df.groupby('col name').agg({'Salary':'mean','Age':'max'})
data={
     'Name': ['Alice','Bob','Carol','David','Eve','Frank','Grace','Henry','Ivy','Jack'],
    'Age': [28,35,32,29,40,38,31,None,27,36],
    'Department': [None,'IT','Finance',None,None,'HR','Finance','IT','HR','Finance'],
    'Salary': [50000,70000,None,45000,90000,80000,75000,65000,None,72000]
}
df=pd.DataFrame(data)
#to save the data from table to CSV format we use .to_csv(file_name you want to give,weather you want add index colo or not)
df.to_csv('emp.csv',index=False)
gd=df.groupby('Department')['Salary'].mean()
print(gd)
dfd=df.groupby('Department').agg({'Salary':'mean','Age':'max'})
print(dfd)

#size this calucates the no.of rows in that particular group and it includes missing values also
#count this calucatest the no.of.rows in that particular group excluding mising values
print(gd.size,'\n')
print(gd.count(),'\n')
print(dfd.describe(),'\n')