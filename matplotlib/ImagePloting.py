import matplotlib.image as pltImg #this is the module that deals with images
import matplotlib.pyplot as plt
#this is used to read the image
img=pltImg.imread('me.jpg')

plt.imshow(img) #it puts the image in plot that is in x and y corridinates but does not
plt.grid(True,linestyle=':',color='red',alpha=0.7)
plt.title('my image')
plt.axis(True)#it doesn't show x and y cooridinates
plt.show()#this actually shows the image

