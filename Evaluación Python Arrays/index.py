# Evaluación de Python

import numpy as np

escalar = 3.99
vector = np.array([1, 2, 3])
matriz = np.array([[1,2],[3,4],[5,6]])
tensor = np.array([[1,2],[3,4],[5,6],
    [7,8],[9,10],[11,12],
    [13,14],[15,16],[17,18],
])

print("Vectores:", vector/escalar)
print("Matrices:", matriz/escalar)
print("Tensores:", tensor/escalar)

#Suma Matrices Declarados

print("Suma de matrices")
m1 = np.array([[4,9,7],[-2,13,3]])
print("matriz m1")
print(m1)
m2 = np.array([[-8,10,3],[15,-8,12]])
print("matriz m2")
print(m2)
print("Suma de matrices m1 + m2")
print(m1 + m2)

#Resta Matrices Declarados

print("Resta de matrices")
m1 = np.array([[4,9,7],[-2,13,3]])
print("matriz m1")
print(m1)
m2 = np.array([[-8,10,3],[15,-8,12]])
print("matriz m2")
print(m2)
print("Resta de matrices m1 + m2")
print(m1 - m2)

#Suma Vectores Declarados

print("Suma de vectores")
v1 = np.array([1,2,3])
print("vector v1")
print(v1)
v2 = np.array([4,5,6])
print("vector v2")
print(v2)
print("Suma de vectores v1 + v2")
print(v1 + v2)

#Resta Vectores Declarados

print("Resta de vectores")
v1 = np.array([1,2,3])
print("vector v1")
print(v1)
v2 = np.array([4,5,6])
print("vector v2")
print(v2)
print("Resta de vectores v1 + v2")
print(v1 - v2)

#Multiplicar Producto Escalar

print(escalar*vector)
print(escalar*matriz)
print(vector*vector)
print(matriz*matriz)