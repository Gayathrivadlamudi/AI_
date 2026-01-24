import numpy as np
#generate random numbers from 0 to 51 which have array size of 6,4
a=np.random.randint(0,51,(6,4))
print(a,"\n")
#Slice first 3 rows
b=a[:3 , :]
print(b,"\n")
#if we want to change column things also we do like
b=a[:3 , 1:3]
print(b,"\n")
#slice last 2 columns
b=a[: , 2:]
print(b,"\n")
#every alternative row
b=a[::2 , :]
print(b,"\n")   
b=a.reshape(8,3)
print(b,"\n")
b=a.flatten()
print(b,"\n")