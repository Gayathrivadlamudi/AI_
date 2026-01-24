import pandas as pd
data = {
    'Name': ['Alice', 'Bob', 'Carol', 'David', 'Eve'],
    'JoinDate': ['2023-05-10', '2021-12-30', '2022-03-25', '2020-08-15', '2022-11-01']
}

df=pd.DataFrame(data)
df.to_csv('data.csv',index=False)
#converting JoinDate into realTime Date by using to_dateTime(df['JoinDate'])
df['JoinDate']=pd.to_datetime(df['JoinDate'])
#now we can filter rows after certain date we want the employee Details who joined the after particular date
df_before_2023=df[df['JoinDate']<'2023-05-10']
print(df_before_2023)
#we can extract year,month,date also
df['year']=df['JoinDate'].dt.year
df['month']=df['JoinDate'].dt.month
df['date']=df['JoinDate'].dt.day
print('df is \n',df)
