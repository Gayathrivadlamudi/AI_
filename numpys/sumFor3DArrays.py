import numpy as np
arr=np.array([[[1,2,3],[4,5,6]],
             [[7,8,9],[1,2,3]],
             [[4,5,6],[0,1,2]]])
#sum along axis=0 which is sum along depth that is 1+7+4
#sum along axis=1 which is sum along row that is 1+4
#sum along axis=2 which is sum along column that is 1+2+3
print("sumAxis0\n",np.sum(arr,axis=0),"\n")
print("sumAxis1\n",np.sum(arr,axis=1),"\n")
print("sumAxis2\n",np.sum(arr,axis=2),"\n")