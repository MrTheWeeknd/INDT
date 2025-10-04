import random
numeroSecreto = random.randint(1,20)

adivinhacao = int(input("Digite o número para adivinhar: "))

while (adivinhacao != numeroSecreto) :
    if(adivinhacao > numeroSecreto) : print(f"O número secreto é menor que {adivinhacao}")
    elif(adivinhacao < numeroSecreto) : print(f"O número secreto é maior que {adivinhacao}")
    adivinhacao = int(input("Digite o número para adivinhar: "))
    continue
else: print("Parabéns, você acertou o número secreto.")