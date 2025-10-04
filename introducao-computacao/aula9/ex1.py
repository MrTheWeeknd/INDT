import numpy as np

matriz = np.zeros((3,3))
contador = 1

for i in range(len(matriz)):
    for j in range(len(matriz)):
        matriz[i][j] = contador 
        contador += 1

print(matriz[0][1])