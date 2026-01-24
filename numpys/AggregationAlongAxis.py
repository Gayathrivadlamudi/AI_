#axis=0 means column wise top to bottom
#axis=1 means row wise left to right
import numpy as np
arr=np.array([[1,2,3],
              [4,5,6],
              [7,8,9]])
normalSum=np.sum(arr)
print("noraml sum\n",normalSum,"\n")
sumAlongaxis0=np.sum(arr,axis=0) #colmun wise sum
print("SumAlongAxis0\n",sumAlongaxis0,"\n")
sumAlongaxis1=np.sum(arr,axis=1) #along row wise sum
print("sumAlongaxis1\n",sumAlongaxis1,"\n")
