#scatterplot
#a scatterplot shows how two varaibles are related

# A scatter plot is useful because it shows all the points clearly. You can easily see:

# Trends → Are the points going up or down?

# Example: More study hours → higher marks.

# Correlations → Do two things affect each other?

# Example: Height and weight often increase together.

# Clusters → Are the points grouped together?

# Example: Customers with similar spending habits form a group.




import matplotlib.pyplot as plt
import numpy as np
x = [1, 2, 3, 4, 5]
y = [10, 15, 13, 17, 19]
#marker=o means circles like marker='x' is for x's and s's is for squares
plt.scatter(x, y, color='green', marker='s')  # marker='o' is default circle
plt.title("Scatter Plot Example")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()
#A bar plot is used for categorical data (like names, categories, or months).
#bar
categories = ['A', 'B', 'C', 'D']
values = [10, 15, 7, 12]

plt.bar(categories, values, color='orange')
plt.title("Bar Plot Example")
plt.show()

#histogram

# Generate 1000 random numbers with normal distribution
data = np.random.randn(1000)

plt.hist(data, bins=30, color='purple') #bins is interval 1,30,60,90
plt.title('Histogram Example')
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()


