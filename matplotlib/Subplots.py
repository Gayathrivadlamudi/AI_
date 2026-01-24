# What Are Subplots?

# Sometimes you want more than one plot in the same window/figure.

# For example, you might want to see a line plot and a bar plot together for comparison.

# Subplots allow you to do that.
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 15, 13, 17, 19]

plt.subplot(1, 2, 1)   # 1 row, 2 columns, first plot
plt.plot(x, y)

plt.subplot(1, 2, 2)   # 1 row, 2 columns, second plot
plt.bar(x, y)

plt.show()
