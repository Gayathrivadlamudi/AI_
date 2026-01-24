# Vectorization makes code shorter, cleaner, and faster.
import numpy as np
a=np.array([1,2,3])
b=np.array([4,5,6])
print(a+b)
print(a*b)
print(a**2)
#it does the operation vertically
#sometimes arrays can different shapes
#but numpy can manage it like
c=np.array([1,2,3])
d=10
print(c+d) #o/p is [11,12,13]

#practise
#take three arrays
a1=np.array([1,2,3])
a2=np.array([1,2,3])
a3=np.array([1,2,3])
#need to compute discrimenteen
disc=a2**2-4*a1*a3
#compurte roots
root1=(-a2+np.sqrt(disc))/(2*a1)
root2=(-a2-np.sqrt(disc))/(2*a1)
#printng
print(root1)
print(root2)
