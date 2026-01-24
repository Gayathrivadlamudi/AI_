import pandas as pd
# if we want all the column names we can use
df=pd.read_csv("File.csv")
print(df.columns)
#if we want indexes of the row we can use
print(df.index)
#if we only want data in numpy array then we need to use values
print(df.values)
#if we want to know the all column's datatype then use dtype
print(df.dtypes)
#.isnull() return true or false for each value ,so it return true if there is no value
#there is notnull also it return true if the value is there 

#-----------------------unique values--------------------------------#
print(df['Name'].unique()) #this shows all the unique values in that column
print(df['Name'].nunique()) #this gives number of unique values in that column
print(df['Department'].value_counts())# this give no of unique elements for each value like
# HR         10
# Finance     8
# IT          5

#1!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!Basic Statistics !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!1#
print(df['salary'].mean())
print(df['salary'].median())
print(df['salary'].mode())
print(df['salary'].sum())
print(df['salary'].min())
print(df['salary'].max())
#correaltion it tells about the realtionship between two numeric columns and gives values like
#  1.0 perfect positives solution-1.0 → perfect negative correlation (one increases, other decreases) 0 → no correlation
print(df.corr())  

#first we need to learn about varince and standard devaiton
#1(understanding data spread):Many alogrithms care about how columns(features) vary so values should not be vary
#like
# What is normalization/standardization?

# When you have different features with very different ranges, AI algorithms can get confused.

# Example:

# Feature	Range
# Age	20 – 50
# Salary	50,000 – 1,00,000

# Salary values are much larger than Age, so the model will focus more on Salary.

# We want all features to be on a similar scale → this is normalization/standardization.

# 2️⃣ How standard deviation & mean help

# Standardization formula (Z-score):

# 𝑧= 𝑥 − mean/ std
# z=std
# x−mean

# x = original value

# mean = average of the column

# std = standard deviation of the column

# 𝑧
# z = standardized value

# Step by step example

# Suppose ages: [20, 30, 40]

# Mean = (20+30+40)/3 = 30

# Std = sqrt(((20-30)² + (30-30)² + (40-30)²)/3)

# Differences: -10, 0, +10

# Squares: 100, 0, 100 → sum = 200

# Variance = 200/3 ≈ 66.67

# Std = √66.67 ≈ 8.16

# Standardize each value:

# Age	Standardized
# 20	(20-30)/8.16 ≈ -1.22
# 30	(30-30)/8.16 = 0
# 40	(40-30)/8.16 ≈ 1.22

# ✅ Now the ages are centered around 0 with a spread of 1 unit.

# Step 3: Apply same for Salary

# Original salaries: [50,000, 60,000, 55,000]

# Standardize → all salaries will now also have mean 0 and std 1


print(df['salary'].std())
print(df['salary'].var())