#fancing index lets us get specific rows and columns
import numpy as np
a=np.array([[1,2,3,4,5],
            [6,7,8,9,10],
            [11,12,13,14,15],
            [16,17,18,19,20],
            [21,22,23,24,25]])
#select row0 and row3
rows=a[[0,3],:]
rows[0][1]=1

print(rows)
print(a)

#the difference between slicing and fancing is fancing creates a copy instead of a view