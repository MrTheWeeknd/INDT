import numpy as np

nota1 = float(input("Digite a nota1: "))
nota2 = float(input("Digite a nota2: "))
nota3 = float(input("Digite a nota3: "))
nota4 = float(input("Digite a nota4: "))
nota5 = float(input("Digite a nota5: "))

vetor = np.array([nota1, nota2, nota3, nota4, nota5])
soma = 0

for i in vetor :
    soma += i
    media = soma/len(vetor)

print("A soma das notas é: ", soma)
print("A média das notas é: ", media)