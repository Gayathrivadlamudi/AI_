import pandas as pd
#multiIndex and hieraricalData
    #by using multiindex we can perform grouping of two columns easily and perfomring mean operations
data = {
    'Name': ['Alice', 'Bob', 'Carol', 'David', 'Eve'],
    'Department': ['IT', 'IT', 'IT', 'HR', 'Finance'],
    'Gender': ['F', 'M', 'F', 'M', 'F'],
    'Salary': [50000, 60000, 55000, 65000, 70000]
}
df=pd.DataFrame(data)
print("original indexed table\\n",df)
df_multiIndexedTabel=df.set_index(['Department','Gender'])
print("\nnow multiIndexedFiles\n",df_multiIndexedTabel)

#we use multiIndexing so that it will be easier for grouping multiple columns
df.groupby(['Department','Gender'])['Salary'].mean
print(df,'\n after grouping')
print('accesing data by multiindexing\n',df_multiIndexedTabel.loc['IT']) #loc returns the rows which have matches the name