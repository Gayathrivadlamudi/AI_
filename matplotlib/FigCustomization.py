#actaully we only think that we can only control the data(x,y) but we can also control how big the size is ,how sharp it looks,backgroundcolor,grid,title,labels etc
import matplotlib.pyplot as plt

# Sample data
x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
y = [2, 3, 5, 4, 6, 7, 8, 7, 9, 10]

# 1️⃣ Create a customized figure

plt.figure(figsize=(5, 6), dpi=150, facecolor='pink')  
# figsize = width, height in inches
# dpi = resolution (higher = sharper)
# facecolor = background color of the figure

# 2️⃣ Plot the line with customizations
plt.plot(x, y, color='red', linewidth=2, linestyle='--', marker='o', markersize=8)
# color = line color
# linewidth = thickness of the line
# linestyle = '--' dashed line
# marker = 'o' shows data points
# markersize = size of the marker

# 3️⃣ Add title and axis labels
plt.title("High-Resolution Customized Figure", fontsize=16, fontweight='bold')
plt.xlabel("X-axis Label", fontsize=12)
plt.ylabel("Y-axis Label", fontsize=12)

# 4️⃣ Add grid
plt.grid(True, linestyle=':', color='blue', alpha=0.7)
# linestyle = dotted grid
# alpha = transparency of the grid

# 5️⃣ Optionally add multiple plots
y2 = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]
plt.plot(x, y2, color='green', linewidth=2, linestyle='-', marker='s', markersize=7, label='label2')
plt.legend()  # shows label for multiple lines

# 6️⃣ Save figure before showing
plt.savefig('highres_custom_plot.png')  # saved as PNG file
plt.savefig('highres_custom_plot.pdf')  # saved as PDF file (vector format)

# 7️⃣ Show the figure
plt.show()


# plt.figure(figsize=(4,4))
plt.plot(x, y)

# plt.figure(figsize=(4,4))
plt.bar(['A','B','C'], [3,7,5])
plt.show()

# 🔹 Case 1: Without plt.figure()
# 🔹 Case 2: With plt.figure()
plt.figure()  # First figure
plt.plot([1,2,3],[4,5,6])
plt.title("First Figure")

plt.figure()  # Second figure
plt.plot([1,2,3],[6,5,4])
plt.title("Second Figure")

plt.show()
