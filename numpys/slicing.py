import numpy as np
a=np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14])
print(a[::-1],"\n")
print(a[-2:-7:-1]) 
#slicing are views i.e changing the slice will change original array
#like
b=a[1:5]
b[2]=14
print(a)
#for row and column slicing
#[row,colo]=[row_start:row_end , col_start:col_end]