#a pivot table is just another way to do groupby() but it does it with different rows and cols
import pandas as pd

data = {
    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR', 'Finance'],
    'Gender': ['M', 'F', 'F', 'M', 'M', 'F'],
    'Salary': [60000, 50000, 65000, 70000, 52000, 80000]
}

df = pd.DataFrame(data)
print(df,'\n')

table=pd.pivot_table(    df,
    values='Salary',
    index='Department',
    columns='Gender',
    aggfunc='mean'
)

print(table)