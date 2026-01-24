#for 1D array it is called Dot product for vector means sum of production
#for 2D array it is called martix multiplication
import numpy as np
arr1=np.array([[1,2,3],
             [4,5,6],
             [7,8,9]])
arr2=np.array([[9,8,7],
               [6,5,4],
                [ 3,2,1]])
matrix=np.dot(arr1,arr2) #this is matrix multiplication it product first element in the row in matrix arr1 and first element in column present in matrix2 arr2 and then add this product another product of 2nd elemts
print(matrix)

# A=[1 ​2
    #34​],B=[5 ​6
    #       7 8​]
# C[0,0]=1∗5+2∗7=19
A=np.array([1,2,3])
B=np.array([4,5,6])
vectorPro=np.dot(A,B) #it multiplies corrsponding elements and add them
print(vectorPro)