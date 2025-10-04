from collections import deque

fila = deque()

while True : 
    menu = int(input("Digite o que deseja fazer: \n1 - Adicionar cliente \n2 - Atender próximo cliente \n3 - Consultar o próximo cliente da fila \n4 - Sair \nDigite a opção de escolha: "))

    if menu == 1 :
        cliente = input("Digite o nome do cliente: ")
        idadeCliente = int(input("Digite a idade do cliente: "))
        agendamento = int(input("O cliente está agendado? \n1- Sim \n2- Não \nDigite a opção: "))

        if len(cliente) == 0 : 
            print(" ---- Nome de cliente inválido ---- ")
            continue

        if idadeCliente >= 60 :
            fila.appendleft([cliente, idadeCliente, agendamento])

        elif agendamento == 1: 
            if(len(fila) == 0) : fila.append([cliente, idadeCliente, agendamento])
            else: 
                for i in range(len(fila)) :
                    if(len(fila) == 2) :
                        if fila[i][2] == 2 and fila[i][1] >= 60  : fila.insert(i + 1, [cliente, idadeCliente, agendamento])  
                    else : fila.append([cliente, idadeCliente, agendamento])  

        else : fila.appendleft([cliente, idadeCliente, agendamento])

        print(fila)
        continue

    elif menu == 2 :
        if len(fila) == 0 : print("Não há mais clientes a serem atendidos.")
        else: print("Cliente a ser atendido: ", fila.popleft())
        print("A nova ordem é", fila)
        continue

    elif menu == 3:
        if len(fila) == 0 : print("Não há mais clientes a serem atendidos.")
        else : print("Próximo cliente a ser atendido: ", fila[0][0])
        continue

    elif menu == 4 : break

    else : 
        print("Opção inválida")
        continue

        
