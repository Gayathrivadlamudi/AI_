import numpy as np
import matplotlib.pyplot as plt

# Generate 200 random numbers from a normal distribution
data = np.random.normal(50, 10, 200)  
# mean=50, standard deviation=10, 200 points

# Plot histogram
plt.hist(data, bins=20, color='skyblue', edgecolor='black')
# bins=20 → divide the range into 20 intervals
# color → fill color of bars
# edgecolor → border color of bars

# Add annotation for mean

mean_val = data.mean()
plt.annotate(
    f'Mean: {mean_val:.2f}',       # text showing mean value
    xy=(mean_val, 15),             # arrow points at (x=mean, y=15)
    xytext=(mean_val+5, 25),       # text placed a little to the right and above
    arrowprops=dict(facecolor='red', arrowstyle='->')  # red arrow
)

# Overlay a vertical line at the mean
plt.axvline(data.mean(), color='red', linestyle='--', label='Mean')
# data.mean() → calculates average
# axvline → vertical line at given x-value
# linestyle='--' → dashed line
# label → shows in legend

# Add legend
plt.legend()

# Add title and labels
plt.title("Histogram with Mean Line")
plt.xlabel("Value")
plt.ylabel("Frequency")

# Show the plot
plt.show()
