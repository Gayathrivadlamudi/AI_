import numpy as np
arr=np.random.randint(0,100,(5,5))
clippedArray=np.clip(arr,5,20)
#booleanArray=clippedArray[clippedArray%2==0] #clippedArray%2==0 creates a boolean mask and clippedArray[clipped%2==0] selesct the elements who have true values
#if we do above thing it will change the array into 1D so we use where
booleanArray=np.where(clippedArray%2==0,clippedArray,0)
sortedArray=np.sort(booleanArray,axis=1)
rowwise_mean=np.mean(sortedArray,axis=1)
print("arr \n",arr,"\n")
print("clippedArray \n",clippedArray,"\n")
print("booleanArray \n",booleanArray,"\n")
print("sortedArray \n",sortedArray,"\n")
print("rowwise_mean \n",rowwise_mean,"\n")