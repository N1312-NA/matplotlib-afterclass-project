import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 6, 8, 10])

plt.figure(figsize=(10, 8))

plt.subplot(2, 3, 1)
plt.plot(x, y, color='blue', marker='o')
plt.title('Line Plot')
plt.xlabel('X values')
plt.ylabel('Y values')

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
sales = [22, 15, 28, 19, 25]

plt.subplot(2, 3, 2)
plt.bar(days, sales, color='green')
plt.title('Bar Chart - Sales')
plt.xlabel('Days')
plt.ylabel('Sales')

categories = ['A', 'B', 'C', 'D']
sizes = [30, 25, 20, 25]

plt.subplot(2, 3, 3)
plt.pie(sizes, labels=categories, autopct='%1.1f%%')
plt.title('Pie Chart')

plt.subplot(2, 3, 4)
plt.scatter(x, y, color='red', s=100)
plt.title('Scatter Plot')
plt.xlabel('X values')
plt.ylabel('Y values')

data = np.random.normal(100, 15, 1000)

plt.subplot(2, 3, 5)
plt.hist(data, bins=30, color='purple', alpha=0.7)
plt.title('Histogram')
plt.xlabel('Values')
plt.ylabel('Frequency')

x2 = np.linspace(0, 10, 100)
y2 = np.sin(x2)

plt.subplot(2, 3, 6)
plt.plot(x2, y2, color='orange', linewidth=2)
plt.title('Sine Wave')
plt.xlabel('X')
plt.ylabel('sin(X)')

plt.tight_layout()
plt.show()
