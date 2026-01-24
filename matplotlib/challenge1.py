import matplotlib.pyplot as plt
import numpy as np
import matplotlib.image as pltImg
x=np.linspace(0,10,100) #this generates numbers continusouly like [0.0, 0.1, 0.2, 0.3, ..., 10.0] but randInt will not so we choose this one [2, 7, 1, 9, 5, 5, 0, 8, ...] 
y=np.sin(x) #take every value in x and find the sine value of that
plt.subplot(1,3,1,)
plt.plot(x,y,color='blue', label='sin(x)')
plt.title('plotting')
plt.legend()
plt.grid(True)
plt.subplot(1,3,2)
data = np.random.randn(1000)
plt.hist(data,bins=5,color='green')
plt.title('hist')
plt.subplot(1,3,3)
plti=pltImg.imread('me.jpg')
plt.imshow(plti)
plt.show()