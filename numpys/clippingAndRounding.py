#np.clip() this clips means it just keeps the numbers which are present in the range
#np.round() this rounds to the nearest value
#np.floor() this rounds down the value
#np.ceil() this rounds up the value
import numpy as np
arr=np.array([1.2,2.8,-3.4,5,9,10])
print(np.clip(arr,5,10),"\n") #if the values are there between 5 and 10 they will be like that or else they will be clipped to first value that is 5
print(np.round(arr),"\n")
print(np.floor(arr),"\n")#for -3.4 it will round to -4 which is lowest one
print(np.ceil(arr),"\n")