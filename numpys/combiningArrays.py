import numpy as np
#we need combining arrays sometimes in ML or data processing we need to merge arrays or split them
a=np.array([[12,13,14],
            [15,16,17]])
b=np.array([[1,2,3],
            [4,5,6]])
concat=np.concatenate((a,b),axis=0) #concatenate column wise
print(concat,"\n")
concatv=np.concatenate((a,b),axis=1) #concatenate rowwise
print(concatv,"\n")
horistack=np.hstack((a,b))#same as concatenate but easy approach it is same as axis=0
print(horistack,"\n")
vertistack=np.vstack((a,b)) #same as concatenate but easy appraoch it is same as axis=1
print(vertistack,"\n")
#and also we can split along rows and cols
splitH=np.split(vertistack,2,axis=0)
print(splitH,"\n")
splitV=np.split(horistack,2,axis=1)
print(splitV,"\n")

# *******************KEY funtions *******************
#sum
print("concat is \n",concat,"\n")
sum=np.sum(concat)
print("sum is \n",sum,"\n")
sumH=np.sum(concat,axis=0) #it does verticlly like first element in first row and second elem in sen row like that think it as horizantl
print(sumH,"\n")
sumV=np.sum(concat,axis=1)# SAME AS ABOVE BUT IT IS FOR COLUMN
print(sumV,"\n")

#***we can also get********
print("min \n",np.min(concat),"\n")
print("max\n",np.max(concat),"\n")
print("satandard deviation \n",np.std(concat),"\n")
print("product \n",np.prod(concat),"\n")
print("mean normally \n",np.mean(concat),"\n")
print("mean by cols \n",np.mean(concat,axis=0),"\n")
print("mean by rows\n",np.mean(concat,axis=1),"\n")

