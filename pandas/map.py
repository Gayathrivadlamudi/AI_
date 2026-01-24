import pandas as pd
#map() this is used to apply a function to a single column example

df = pd.DataFrame({
    'Age': [15, 22, 30, 12]
})
df['AgeGroup']=df['Age'].map(lambda x:'adult' if x>=18 else 'child')
print('AgeGrup col is \n',df)
#using map by the help of dictonaries
df['Lable']=df['Age'].map({15:'teen',9:'child',28:'adult'})
#it goes through every value in the column and check if the value is there if not there then it will assign NaN to that colum value
print('label col is \n',df)