import numpy as np
import matplotlib.pyplot as plt

#creating vectors
v = np.array([3, 2])
print(v)
#visualizing the vectors
plt.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1)
plt.xlim(-5, 5)
plt.ylim(-5, 5)
plt.grid()
plt.show()
#calculating the magnitude
magnitude = np.linalg.norm(v)
print(magnitude)
#scalar multiplication
v_fast = 2 * v
#vector addition
v1 = np.array([3, 1])
v2 = np.array([1, 2])
v_sum = v1 + v2
#visualizing it
plt.quiver(0, 0, v1[0], v1[1], color='r', scale=1)
plt.quiver(v1[0], v1[1], v2[0], v2[1], color='b', scale=1)
plt.quiver(0, 0, v_sum[0], v_sum[1], color='g', scale=1)
plt.grid()
plt.show()
#vector subtraction
target = np.array([5, 5])
current = np.array([3, 2])
error = target - current
#dot product
a = np.array([1, 0])
b = np.array([0.5, 0.5])
dot = np.dot(a, b)
print(dot)

#dynamic vector control(mini engine)
angle = np.linspace(0, 2*np.pi, 100)
for a in angle:
    v = np.array([np.cos(a), np.sin(a)])
    plt.clf()
    plt.quiver(0, 0, v[0], v[1], scale=1)
    plt.xlim(-2, 2)
    plt.ylim(-2, 2)
    plt.pause(0.05)

