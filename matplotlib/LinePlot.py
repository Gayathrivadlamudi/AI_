import matplotlib.pyplot as plt
#data
x=[1,2,3,4,5]
y=[5,14,23,32,41]

#plotting
plt.plot(x,y) #.plot() tells draw a line graph using data from x and y lists

#Adding labels and title
plt.title('simple line plot')
plt.xlabel('children age')
plt.ylabel('children Weight')

#showing plot
plt.show()