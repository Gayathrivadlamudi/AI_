# When you create a plot, you want people to understand what it shows. That’s where titles and labels come in.
# Title: name of the graph

# plt.title("Growth Curve")


# X-axis label: explains what the horizontal axis represents

# plt.xlabel("Time")


# Y-axis label: explains what the vertical axis represents

# plt.ylabel("Value")

# ///////////////////////Adding Text on Plot //////////////


# Use plt.text(x, y, 'your text') to put a label at a specific coordinate.

import matplotlib.pyplot as mlt
x=[1,2,3,4,5]
y=[5,14,23,32,41]
mlt.plot(x,y)
mlt.xlabel('days',color='green')
mlt.ylabel('growth',color='green')
mlt.title('success',color='blue')
mlt.text(5,9,'consistency',color='yellow')
mlt.grid(True)
mlt.show()