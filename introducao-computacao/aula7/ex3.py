import numpy as np

nome1 = input("Digite o primeiro nome: ")
nome2 = input("Digite o segundo nome: ")
nome3 = input("Digite o terceiro nome: ")
nome4 = input("Digite o quarto nome: ")
nome5 = input("Digite o quinto nome: ")

vetorNomes = np.array([nome1, nome2, nome3, nome4, nome5])

for nome in range(len(vetorNomes)) :
    if(len(vetorNomes[nome]) > 5) :
        print(vetorNomes[nome])