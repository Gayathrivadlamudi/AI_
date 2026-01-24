import numpy as np
a=np.random.randint(0,20,(4,5))
print("numbers greater than 10 \n")
numgre10=a[a>10]
print(numgre10,"\n")
print("replacing numbers greater than 10 with 5")
numgre10[numgre10>10]=5
print(numgre10,"\n")
b=np.random.randint(50,100,(4,5))
print(b,"\n")
horistack=np.hstack((a,b))
print("horistack is \n",horistack,"\n")
sum=np.sum(horistack,axis=1)
print("sum is \n",sum,"\n")