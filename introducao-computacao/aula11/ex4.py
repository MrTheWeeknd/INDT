from collections import deque

fila = deque()

while True : 
    menu = int(input("Digite o que deseja fazer: \n1 - Adicionar cliente \n2 - Retirar próximo cliente a ser atendido \n3 - Consultar o primeiro cliente da fila \n4 - Sair \nDigite a opção de escolha: "))

    if menu == 1 :
        cliente = input("Digite o nome do cliente: ")
        idadeCliente = int(input("Digite a idade do cliente: "))

        if(len(cliente) == 0) : 
            print(" ---- Nome de cliente inválido ---- ")
            continue

        if(idadeCliente >= 60) :
            fila.appendleft([cliente, idadeCliente])
        else : fila.append([cliente, idadeCliente])

        print(fila)
        continue

    elif menu == 2 :
        if(len(fila) == 0) : print("Não há mais clientes a serem atendidos.")
        else: print("Cliente a ser atendido: ", fila.popleft())
        print("A nova ordem é", fila)
        continue

    elif menu == 3:
        if(len(fila) == 0 ) : print("Não há mais clientes a serem atendidos.")
        else : print("Próximo cliente a ser atendido: ", fila[0][0])
        continue

    elif menu == 4 : break

    else : 
        print("Opção inválida")
        continue

        
