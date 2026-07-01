from math import *
import numpy as np
import matplotlib.pyplot as plt

points_x = [0, 0.3, 0.5, 0.6, 0.8, 1, 1.2]
points_y = [0.31, 0.35, 0.22, 0.18, 0.14, 0.1, 0.35]


distance_12 = sqrt((points_x[0] - points_x[1])**2 + (points_y[0] - points_y[1])**2)
distance_23 = sqrt((points_x[1] - points_x[2])**2 + (points_y[1] - points_y[2])**2)
distance_34 = sqrt((points_x[2] - points_x[3])**2 + (points_y[2] - points_y[3])**2)
distance_45 = sqrt((points_x[3] - points_x[4])**2 + (points_y[3] - points_y[4])**2)
distance_56 = sqrt((points_x[4] - points_x[5])**2 + (points_y[4] - points_y[5])**2)
distance_67 = sqrt((points_x[5] - points_x[6])**2 + (points_y[5] - points_y[6])**2)

distance = distance_12 + distance_23 + distance_34 + distance_45 + distance_56 + distance_67

A = 0.359
B = -2.99
C = 2.306

X = np.arange(0, 1.5, 0.01)
Y = np.zeros_like(X)

def func(x):
    return A + B * x * sin(x) + C * x**2

for i in range(len(X)):
    Y[i] = func(X[i])

deviation = np.zeros_like(points_x)
for i in range(len(points_x)):
    deviation[i] = abs(points_y[i] - func(points_x[i]))

print("Длинна планового расстояния: ", distance)
min_deviation = deviation[0]
for i in range(1, len(points_x)):
    if (min_deviation > deviation[i]):
        min_deviation = deviation[i]
    print("Отклонение от точки", i, " = ", deviation[i])

print("Минимальное отклоение: ", min_deviation)
plt.plot(points_x, points_y, '-o')
plt.plot(X, Y, 'r--')
plt.grid(True)
plt.show()