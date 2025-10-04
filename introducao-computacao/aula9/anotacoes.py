import numpy as np

matriz1 = np.array([[1,2,3],
                    [4,5,6],
                    [7,8,9]])

print("matriz 1: \n", matriz1)
print("matriz 1: \n", matriz1[0, :])
print("matriz 1: \n", matriz1[:, 1])
print("matriz 1: \n", matriz1[0:2, 1:3])
print("matriz 1: \n", matriz1[1:3, 0:2])
print("matriz 1: \n", matriz1[1:3, 1:3])

matriz2 = np.zeros((3,4))
print("matriz 2: \n", matriz2)

matriz3 = np.ones((3,3))
print("matriz 3: \n", matriz3)

print("multiplicação matrizes: \n", matriz1*matriz3)
print("soma elementos das matrizes: \n ", matriz1+matriz3)

# multiplica uma linha inteira por uma coluna inteira e soma o final
# ex: linha [1,2] e coluna [4,5] = 1x4 + 2x5 = 14
print("multiplicação matricial: \n", np.dot(matriz1, matriz3))
print("soma todos os elementos das matrizes e dá um unico resultado: ", np.sum(matriz1))
print("soma todos os elementos das COLUNAS matrizes e dá um unico resultado: ", np.sum(matriz1, 0))
print("soma todos os elementos das LINHAS matrizes e dá um unico resultado: ", np.sum(matriz1, 1))

