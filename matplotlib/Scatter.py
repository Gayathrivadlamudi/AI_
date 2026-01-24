import numpy as np
import matplotlib.pyplot as plt

x = np.random.rand(100)
y = np.random.rand(100)
colors = np.random.rand(100)  #it generates list of numbers like this 
#colors = [0.1, 0.3, 0.5, 0.8]
#but matplt doesnt know what is it it normalizes the numbers to some 0 to1 values and foer each values it assign color based on cmap='viridis
sizes = np.random.randint(20, 100, 100)  # size of each point

plt.scatter(x, y, c=colors, s=sizes, cmap='viridis', alpha=0.7) #aplha is for transperency 
plt.colorbar()  # shows color scale
plt.title("Customized Scatter Plot")
plt.show()

# Example points
x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
y = [2, 2.1, 2.2, 5, 5.1, 5.2, 8, 8.1, 8.2, 10]

# Use y as colors → similar y gets similar color
colors = y
sizes = [50, 60, 55, 70, 65, 60, 80, 75, 85, 90]

plt.scatter(x, y, c=colors, s=sizes, cmap='viridis', alpha=0.8)
plt.colorbar(label='Y-value Color Mapping')
plt.title("Scatter Plot with Similar Colors for Similar Values")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()
