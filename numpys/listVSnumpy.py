import numpy as np
import time
print("its fo numpys\n")
arr=np.arange(1_00_000)
start=time.time()
print("start",start)
arr=arr*2
print(arr)
end=time.time()#to know the start and end time
print("end",end,"\n")
print("its for lists \n")
list=list(range(1_00_000))
start=time.time()
print("start\n",start)
list2=[x*2 for x in list]
print(list2)
end=time.time()
print("end",end)