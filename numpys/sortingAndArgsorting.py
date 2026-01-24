#np.sort() this is used to sort the array in ascending array and if we want in descending order we wnat to reverse the array by using [::-1] which reverse the order
#np.argsort(arr) it doesn't return sorted array but it gives the index of the array the smallest value is present at this particular index it will give that
#np.unique() it gives all the unique elements in the array
import numpy as np
arr=np.array([1,2,2,3,4,5,1,2,9,8,6])
sortedArray=np.sort(arr)
print("sorted Array is \n",sortedArray,"\n")
argSortedArray=np.argsort(arr)
print("argSortedArray is \n",argSortedArray,"\n")
uniqueArray=np.unique(arr)
print("uniquearray is \n",uniqueArray,"\n")