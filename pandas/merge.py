import pandas as pd

# DataFrame 1 - employee basic info
df1 = pd.DataFrame({
    'EmployeeID': [101, 102, 103, 104],
    'Name': ['Alice', 'Bob', 'Charlie', 'David']
})

# DataFrame 2 - salary info
df2 = pd.DataFrame({
    'EmployeeID': [101, 103, 104, 105],
    'Salary': [50000, 60000, 55000, 70000]
})
mergedDF=pd.merge(df1,df2,on='EmployeeID',how='inner')
print(mergedDF)



#concat this combines two dataframes beside beside only
# Vertically (row-wise) ➝ like stacking pages

# Horizontally (column-wise) ➝ like sticking tables side by side

#vertical stacking


df11 = pd.DataFrame({
    'Name': ['Alice', 'Bob'],
    'Age': [25, 30]
})

df22 = pd.DataFrame({
    'Name': ['Charlie', 'David'],
    'Age': [28, 35]
})
combined=pd.concat([df11,df22])
print("vertical atacking\n",combined)
#horizantal stacking is axis=1
combinedH=pd.concat([df11,df22],axis=1)
print(combinedH)