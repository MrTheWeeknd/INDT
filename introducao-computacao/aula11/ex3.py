from collections import deque

pilha = deque()

while True:
    menu = int(input("Digite o que deseja fazer: \n1-Adicionar pratos \n2-Retirar prato \n3- Ver último prato\n"))
    qtdPratos = 0

    if(qtdPratos > 5) : 
        print("Pilha de pratos cheia")
        continue

    if menu == 1 :
        prato = input("Digite o nome do prato: ")

        if(len(prato) == 0) : 
            print("Prato vazio não permitido")
            continue 

        pilha.append(prato)
        qtdPratos += 1
        continue

    if menu == 2 :
        if(len(pilha) == 0) : 
            print("Não há pratos retirar da pilha")
            continue
        pratoRetirado = pilha.pop()
        print("O prato retirado é: ", pratoRetirado)
        print("A nova pilha de pratos é: ", pilha)

    if menu == 3 :
        print("O último prato adicionado foi o ", pilha[-1])

    if menu == 4:
        break
