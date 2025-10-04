import numpy as np

matrizQtd = np.zeros((3,3))
matrizValor = np.zeros((3,3))

for i in range(len(matrizQtd)) :
    for j in range(len(matrizQtd)) :
        matrizQtd[i][j] = float(input(f"Adicione a quantidade da caixa {j + 1} da loja {i + 1}: \n"))


for i in range(len(matrizValor)) :
    for j in range(len(matrizValor)) :
        matrizValor[i][j] = float(input(f"Adicione o valor da caixa {j + 1} da loja {i + 1}: \n"))

print("matriz de qtd: \n", matrizQtd)
print("matriz de valor: \n", matrizValor)
print("Custo por rota: \n: ", matrizQtd * matrizValor)
print("Custo por depósito: \n", np.sum(matrizValor * matrizQtd, 0) )
print("Custo por loja: \n", np.sum(matrizValor * matrizQtd, 1))
print("Custo total: \n", np.sum(matrizValor * matrizQtd))