#>10 give array of boolean values
#np.where(condition) it gives array of indexes which satisfies the boolean values
#np.any(condtion) it gives true value if all the elements in the array satisfies the condition
#np.all(condition) it gives false if any one of the element fails  the condition
import numpy as np
arr=np.array([5,12,7,21,3])
print(arr>10)
print(np.where(arr>10,100,arr)) #this will replace the elemets which satisfy the condition with 100 else they remain same
print(np.any(arr>10))
print(np.all(arr<10))