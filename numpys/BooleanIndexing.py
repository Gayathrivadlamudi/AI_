import numpy as np
a=np.array([5,14,23,32,41])
mask=a>10
print(mask,"\n")
selected=a[mask]
print(selected,"\n")
#we can use & like
selectedByAnd=a[(a>1) & (a<41)]
print(selectedByAnd,"\n")
#we can use | also
selectedByOr=a[(a>1) | (a<41)]
print(selectedByOr,"\nddsd")
#we can also replace the values
a[a<=41]=5
print(a,"\n")