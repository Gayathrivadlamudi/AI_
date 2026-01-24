import pandas as pd
#changing the colum type like string/object to categorical which occupies less memory and perfomr faster operations
data = {
    'Name': ['Alice', 'Bob', 'John', 'Johnny', 'Eve'],
    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR'],
    'Salary': [50000, 60000, 55000, 70000, 65000],
    'id':[1,2,3,4,5]
}
df=pd.DataFrame(data)
print('Before changing the colum type\n',df.dtypes,'\n')
df['Department']=df['Department'].astype('category')
print('After changing the column type\n',df.dtypes)

#we can also filter rows
df_john=df[df['Name'].str.contains('John')]
print('rows where the names contain john\n',df_john,'\n')

#we can convert the name into upper case also
df['Name_iper']=df['Name'].str.upper()
print('\n',df)

#we can also change the int values to integers only but which occupies less memory
df['id']=df['id'].astype('int8')