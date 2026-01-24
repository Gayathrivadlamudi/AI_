#in python we can create data in 1D and 2D by using series and DataFrame it creates data like excel

import pandas as pd
import numpy as np
s=pd.Series([10,202,3030])
print("Series data is\n",s)
# 0    10
# 1    20
# 2    30
# dtype: int64

d=pd.DataFrame({
    'Name':['a','g','a','m','a','n','a','m','h'],
    'Age' :[1,2,3,4,5,6,7,8,9]
})
print("DataFrame Data is\n",d)
#   Name  Age
# 0    A   25
# # 1    B   30
# naku cheyali ani ledu kni cheyalaisi vastundi enduku ante daily efforts will push my dremai nto realuuuuuuu


###############DEEP DIVE into SERIES ########################\\

#creating a series from list
s1=pd.Series([100,3002,202])
print(s1,'\n')
#creating series from dict
s2=pd.Series({'a':100,'b':200,'c':300})
#####here key acts as indext and value acts as a elements
print(s2,'\n')

#####we can give custom indexing to a list also
s3=pd.Series([1,2,3,4,5],index=['a00','b11','c22','D44','E55'])
print(s3,'\n')

#####Accessing Elements
#by index label we can access it
print(s3['E55'],'\n')

#####Slicing the list
print(s2[1:],'\n')


#####there are some attributes

######like index
print(s3.index,'\n')

#####   like values
print(s3.values,'\n')

##### like type
print(s1.dtype)






######################DEEP DIVE IN DATAFRAMES###################
df=pd.DataFrame({
    'Name':['avani','bhanu','d','d','d','d','d','d'],
    'Age':[25,30,1,1,1,1,1,1],
    'salary':['1Lakh','1crore','1Lakh','1crore','1Lakh','1crore','1Lakh','1crore']
},index=[121,12115,2,3,4,5,6,7])
print(df,'\n')

#df.head() it shows the first 5 rows if it has less data to show particluar number of rows you can specify the number
print(df.head(5),'\n')
#we can access a column by using its name
print(df['Name'],'\n')
#df.tail shows last few rows
print(df.tail(),'\n')
#.shape defines the size of data like(row,col)
print("Shape of this data is",df.shape,'\n')
#.info it give info about data like how many entries,how many columns
print("info is \n",df.info(),'\n')







#####################Loading data #######################
# read_csv we can read the csv file and it creates the DataFrame ]


# df=pd.read_csv("name.csv")


# #same for read_excel,we can also choose sheet name

# df_execl=pd.read_excel("name.csv")

# df_excel_sheetName=pd.read_excel("name.csv",sheet_name="dji")


#we can also save the data after manuplating the data

df.to_csv("csv_file name",index=False)# here index=False means to skip the row number
df.to_excel("csv_file name",index=False)


#read only specific cols or rows
dfReadCol=pd.read_csv("csvFileName",usecols=['Name','Age'])
dfReadRow=pd.read_csv("csvFileName",nrows=5) #gives first 5 rows
#we can show data by applying condition which acts like filtering
#first we read the data
df=pd.read_csv("csvFileName")
df_high_sala=df[df['salary'>5000000]]