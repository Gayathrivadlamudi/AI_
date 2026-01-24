import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.tan(x)

plt.subplot(1, 3, 1)   # 1 row, 3 columns, first subplot
plt.plot(x, y1)
plt.title("sin(x)")

plt.subplot(1, 3, 2)   # second subplot
plt.plot(x, y2, 'r')
plt.title("cos(x)")

plt.subplot(1, 3, 3)   # third subplot
plt.plot(x, y3, 'g')
plt.title("tan(x)")

plt.tight_layout()      # adjusts spacing
plt.show()
