import numpy as np
arr=np.random.rand(2,3)
print(arr)
print()
arr1=np.random.randn(2,3) #range can be between -3 and +3
print(arr1)
print()
arr2=np.random.randint(1,41,(5,5))#here 3rd paramter is size of an array and forst and second paramters are range of random numbers
print(arr2)
print()
np.random.seed(0) #it produces the same random numbers every time
arr3=np.random.randint(1,7,(2,3))
print(arr3)
np.random.seed(42) #42 is just a seed number just like a pin we use this pin to generate same random numbers
print("arr is random seed 42",np.random.rand(4,1))
np.random.seed(42) 
print("arr is random seed 42",np.random.rand(3,1))

