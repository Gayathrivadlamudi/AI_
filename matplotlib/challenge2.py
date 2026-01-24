import pandas as pd
import matplotlib.pyplot as mlt
import numpy as np
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Grace', 'Hannah', 'Ian', 'Jane'],
    'Age': [25, 30, 35, 40, 28, 32, 38, 45, 29, 36],
    'Experience': [2, 5, 10, 15, 3, 6, 12, 20, 4, 8],
    'Salary': [40000, 50000, 70000, 90000, 45000, 55000, 75000, 100000, 48000, 65000],
    'Department': ['HR', 'IT', 'IT', 'Finance', 'HR', 'IT', 'Finance', 'Finance', 'HR', 'IT'],
    'Gender': ['F', 'M', 'M', 'M', 'F', 'M', 'F', 'F', 'M', 'F']
}
df=pd.DataFrame(data)
mlt.hist(df['Age'],bins=5,color="skyblue",edgecolor='black')
mlt.title("Distribution of Employee Ages")
mlt.xlabel("Age")
mlt.ylabel("Number of Employees")
mlt.show()
colors=np.random.rand(10)

mlt.scatter(df['Experience'],df['Salary'],c=colors,cmap='plasma')
mlt.title("scatter plot")
mlt.show()

avg_sal=df.groupby('Department')['Salary'].mean()
mlt.bar(avg_sal.index,avg_sal.values,color='orange')
mlt.title("bar")
mlt.show()
#value_counts() is a Pandas function that counts how many times each unique value appears in a Series (a column of a DataFrame).
#gender_counts.index means the values of most repeted items
gender_counts=df['Gender'].value_counts()
mlt.pie(gender_counts,labels=gender_counts.index,autopct='1.1f%%',startangle=45,colors=['skyblue','lightpink'])
mlt.title("pie")
mlt.show()












