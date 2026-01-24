import numpy as np
arr=np.random.randint(0,100,(4,5,6))
print("array\n",arr)
# booleanArray=arr[arr>50] this always creates a boolean 1D array
# replaceArray=arr[booleanArray,50] this is wrong
arr[arr>50]=50
print("arr>50\n",arr)
columnMean=np.mean(arr,axis=2)
print("columnMean\n",columnMean)
flattenSorted=np.sort(columnMean.flatten())
print("flattenSorted\n",flattenSorted)
booleanArrayOfMultiOf3=flattenSorted[flattenSorted%3==0]
print("booleanArrayOfMultiOf3\n",booleanArrayOfMultiOf3)
