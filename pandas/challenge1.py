import pandas as pd
df=pd.read_csv("house-price-parquet.csv")
print(df.info(),'\n')
print("values are\n",df.describe(),'\n') #describe gives statics like count of elemest in that colu means of that column like that
print(df['area'].nunique())

#print(df['salary'].mean()) avg of salary
#print(df[['Age','Salary']].corr()) correaltion between two cols
