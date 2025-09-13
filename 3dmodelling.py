import matplotlib.pyplot as plt

import numpy as np

import pandas as pd

from mpl_toolkits.mplot3d import axes3d 

fig = plt.figure()

ax = plt.axes(projection='3d')

X, Y, Z = np.meshgrid(np.arange(-5, 5, 0.5), np.arange(-5, 5, 0.5), np.arange(-5, 5, 0.5))

positive_charge_pos = np.array([3, 0, 0])

negative_charge_pos = np.array([-3, 0, 0]) 

range_of_influence = np.arange(-4 , 4 , 1)





ax.scatter3D(positive_charge_pos[0], positive_charge_pos[1], positive_charge_pos[2], cmap='Yellows')
ax.scatter3D(negative_charge_pos[0], negative_charge_pos[1], negative_charge_pos[2], cmap='Reds')

soa = []


def normalize(v):
    norm = np.linalg.norm(v)
    if norm == 0: 
       return v
    return v / norm

def neg_direction(coordinate):
    x = coordinate[0] - negative_charge_pos[0]
    y = coordinate[1] - negative_charge_pos[1]
    z = coordinate[2] - negative_charge_pos[2]
    return np.array([x, y, z])

def pos_direction(coordinate):
    x = coordinate[0] - positive_charge_pos[0]
    y = coordinate[1] - positive_charge_pos[1]
    z = coordinate[2] - positive_charge_pos[2]
    return np.array([x, y, z])


def electrical_field_magnitude(q ,r):
    k = 8.99 * 10**9
    E = k * q / r**2
    return E


def magnitude(v):
    return np.sqrt(v[0]**2 + v[1]**2 + v[2]**2)

for i in range_of_influence:
    for j in range_of_influence:
        for k in range_of_influence:
            point = np.array([i, j, k])
            pos_dir_nor = normalize(pos_direction(point))
            neg_dir_nor = normalize(neg_direction(point))
            magnitude_dueto_pos = electrical_field_magnitude(1, magnitude(positive_charge_pos - point))
            magnitude_dueto_neg = electrical_field_magnitude(1, magnitude(negative_charge_pos - point))
            total_electric_field_vector = (magnitude_dueto_pos * pos_dir_nor) - (magnitude_dueto_neg * neg_dir_nor)
            new_vector = np.array([i , j , k , total_electric_field_vector[0] , total_electric_field_vector[1] , total_electric_field_vector[2]])
            soa.append(new_vector)



X,Y,Z,U,V,W = zip(*soa)

ax.quiver(X, Y, Z, U, V, W, length = 0.3, normalize=True)

plt.show()