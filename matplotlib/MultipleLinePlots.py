import matplotlib.pyplot as plt
#suppose there are products and we have sales of two years in list named y1 and y2
x=[1,2,3,4,5]
y1=[5,14,23,32,41]
y2=[i*2 for i in y1]
plt.plot(x,y1,color='blue',linestyle='-',label='line 1')
plt.plot(x,y2,color='green',linestyle=':',label="line 2")
plt.legend() # it deals with labls
plt.grid(True) #add grid lines which make it easier
#we can also customise the grid
# plt.grid(color='grey',linestyle=':',linewidth=0.5)
#show plots
plt.show()