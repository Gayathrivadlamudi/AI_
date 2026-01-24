import matplotlib.pyplot as plt


labels = ['A', 'B', 'C', 'D']
values = [10, 20, 15, 25]

plt.bar(labels, values, color='skyblue', edgecolor='black', linewidth=2,hatch='+')
plt.title("Vertical Bar Chart with Colors")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.show()



labels = ['A', 'B', 'C']
values = [10, 20, 15]

plt.barh(labels, values, color='skyblue',edgecolor='red', hatch='//') #hatch is decoration inside bar
plt.title("Horizontal Bar Chart")
plt.show()
