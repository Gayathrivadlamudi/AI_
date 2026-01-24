#this is challange 2 
import pandas as pd
data={
     'Name': ['Alice','Bob','Carol','David','Eve','Frank','Grace','Henry','Ivy','Jack'],
    'Age': [28,35,32,29,40,38,31,None,27,36],
    'Department': [None,'IT','Finance',None,None,'HR','Finance','IT','HR','Finance'],
    'Salary': [50000,70000,None,45000,90000,80000,75000,65000,None,72000]
}
df=pd.DataFrame(data)
#to save the data from table to CSV format we use .to_csv(file_name you want to give,weather you want add index colo or not)
df.to_csv('emp.csv',index=False)
print(df)
filterd=df[(df['Age']>30)]
print(filterd,'\n')
# df.sort_values(filterd,ascending=False) we dont sort by dataframe which is now filterd we sort by using column name
filterd=filterd.sort_values(by="Salary",ascending=False)
print("df sorted values is \n",filterd)
# filterd['Salary'].fillna(filterd['Salary'].mean()) thiot works will not properly we need to add inplace
filterd['Salary'].fillna(filterd['Salary'].mean(),inplace=True)
print(filterd)
print("droping rows where department have NAN")
filterd.dropna(subset=['Department'],inplace=True)
print(filterd,"droping filtered department NAN\n")