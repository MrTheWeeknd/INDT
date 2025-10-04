import numpy as np 

vetor = np.random.randint(0, 1000, 10)
print(vetor)

menor = vetor[0]
maior = vetor[0]
soma = 0

for i in range(len(vetor)) : 
    if(vetor[i] > maior): maior = vetor[i]
    if(vetor[i] < menor): menor = vetor[i]

    soma += vetor[i]

print("O maior número é: ", maior)
print("O menor número é: ", menor)
print("A soma do vetor é", soma)

verificador = int(input("Digite o número que vc quer verificar se tem no vetor: "))
if verificador in vetor : print("Esse número tem no vetor")
else: print("Esse número não tem no vetor")
