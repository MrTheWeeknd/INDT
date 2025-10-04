import numpy as np 
from collections import deque

matrizCustoUnitario = np.zeros((3,3))
matrizCapacidadeMaxima = np.zeros((3,3))
matrizExpedidos = np.zeros((3,3))
matrizCustoPedido = np.zeros((3,3))

urgentes = deque()
leves = deque()
pesados = deque()
normais = deque()
pedidos = deque()
custoRisco = deque()
expedidos = deque()
pedidos.append(["Urgentes: ", urgentes, ["Leves: ", leves], ["Pesados: ", pesados], ["Normais :", normais]])

qtdRisco = 0
qtdNormais = 0
qtdUrgentes = 0

for i in range(len(matrizCustoUnitario)):
    for j in range(len(matrizCustoUnitario)):
        matrizCustoUnitario[i][j] = float(input(f"Digite o custo unitário (R$) por caixa {j} da loja {i}: \n"))

print("\n -------- Preenchimento finalizado -------- \n")

for i in range(len(matrizCapacidadeMaxima)):
    for j in range(len(matrizCapacidadeMaxima)):
        matrizCapacidadeMaxima[i][j] = int(input(f"Digite a capacidade máxima de caixas do depósito {j} da loja {i}: \n"))

print("\n -------- Preenchimento finalizado -------- \n")

print("Matriz de custo unitário: \n", matrizCustoUnitario, "\n")
print("Matriz de capacidade máxima: \n", matrizCapacidadeMaxima, "\n")

while True :
    print("\n----- Escolha o que deseja fazer -----\n")
    menu = int(input(" 1 - Registrar pedido \n 2 - Expedir próximo pedido \n 3 - Consultar próximo pedido a ser expedido \n 4 - Desfazer última expedição \n 5 - Exibir relatório \n 6 - Sair \nDigitar escolha: "))

    if menu == 1: 
        codigo = int(input("\nDigite o código do produto: "))
        tipo = int(input("\nDigite a urgência: \n 1 - Urgente \n 2 - Normal \n "))
        peso = float(input("\nDigite o peso do pedido: "))
        qtdCaixas = int(input("\nDigite a quantidade de caixas do pedido: "))
        deposito = int(input("\nDigite de qual depósito é o pedido: "))
        loja = int(input("\nDigite de qual loja é o pedido: "))

        custoEstimado = matrizCustoUnitario[loja][deposito] * qtdCaixas

        if peso > 20 or qtdCaixas > 100:
            print(f"\nO custo estimado para esse pedido é R${custoEstimado} e há risco de solicitação.\n")
            risco = True

        else: 
            print(f"\nO custo estimado para esse pedido é R${custoEstimado} e NÃO há risco de solicitação.\n")
            risco = False

        if tipo == 1 :
            if matrizExpedidos[loja][deposito] + qtdCaixas <= matrizCapacidadeMaxima[loja][deposito] :
                urgentes.append([codigo, tipo, peso, qtdCaixas, deposito, loja, custoEstimado, risco])
                matrizExpedidos[loja][deposito] += qtdCaixas
                matrizCapacidadeMaxima[loja][deposito] -= matrizExpedidos[loja][deposito]
                print(f"Urgentes: {urgentes}")
                print(f"Matriz expedidos: \n{matrizExpedidos}")
                print(f"Pedidos: {pedidos}")
                matrizCustoPedido[loja][deposito] += custoEstimado
                print(f"\n Matriz de custo total: \n {matrizCustoPedido} \n")                 
                
            else : 
                print("Este pedido ultrapassa a capacidade restante do depósito. Restante: ", matrizCapacidadeMaxima[loja][deposito])
                continue

        elif peso <= 5 :
            if matrizExpedidos[loja][deposito] + qtdCaixas <= matrizCapacidadeMaxima[loja][deposito] :
                leves.append([codigo, tipo, peso, qtdCaixas, deposito, loja, custoEstimado, risco])
                matrizExpedidos[loja][deposito] += qtdCaixas
                matrizCapacidadeMaxima[loja][deposito] -= matrizExpedidos[loja][deposito]
                print(f"Leves: {leves}")
                print(f"Matriz expedidos: \n{matrizExpedidos}")
                print(f"Pedidos: {pedidos}")
                matrizCustoPedido[loja][deposito] += custoEstimado
                print(f"\n Matriz de custo total: \n {matrizCustoPedido} \n")  
            else : 
                print("Este pedido ultrapassa a capacidade restante do depósito. Restante: ", matrizCapacidadeMaxima[loja][deposito])
                continue
            
        elif peso >= 20 : 
            if matrizExpedidos[loja][deposito] + qtdCaixas <= matrizCapacidadeMaxima[loja][deposito] :
                pesados.append([codigo, tipo, peso, qtdCaixas, deposito, loja, custoEstimado, risco])
                matrizExpedidos[loja][deposito] += qtdCaixas
                matrizCapacidadeMaxima[loja][deposito] -= matrizExpedidos[loja][deposito]
                print(f"Pesados: {pesados}")
                print(f"Matriz expedidos: \n{matrizExpedidos}")
                print(f"Pedidos: {pedidos}")
                matrizCustoPedido[loja][deposito] += custoEstimado
                print(f"\n Matriz de custo total: \n {matrizCustoPedido} \n")  
            else : 
                print("Este pedido ultrapassa a capacidade restante do depósito. Restante: ", matrizCapacidadeMaxima[loja][deposito])
                continue

        elif tipo == 2 and 5 < peso < 20 :
            if matrizExpedidos[loja][deposito] + qtdCaixas <= matrizCapacidadeMaxima[loja][deposito] :
                normais.append([codigo, tipo, peso, qtdCaixas, deposito, loja, custoEstimado, risco])
                matrizExpedidos[loja][deposito] += qtdCaixas
                matrizCapacidadeMaxima[loja][deposito] -= matrizExpedidos[loja][deposito]
                print(f"Normais: {normais}")
                print(f"Matriz expedidos: \n{matrizExpedidos}")
                print(f"Pedidos: {pedidos}")
                matrizCustoPedido[loja][deposito] += custoEstimado
                print(f"\n Matriz de custo total: \n {matrizCustoPedido} \n")                  

            else : 
                print(" --- Não foi possível registrar esse pedido, pois ultrapassa a capacidade restante do depósito. Restante: --- ", matrizCapacidadeMaxima[loja][deposito])
                continue
        else : 
            print("Pacote inválido")

    elif menu == 2:
        if len(urgentes) > 0 : 
            print(f"O pacote retirado é do tipo URGENTE: {urgentes[0]}\n")

            if urgentes[0][-1] == True :
                qtdRisco += 1  

            expedidos.append(urgentes[0])
            urgentes.popleft()    
            print(f"Pedidos: {pedidos}\n")
            print(f"Expedidos: {expedidos}\n")
            qtdUrgentes += 1

        elif len(leves) > 0 :
            print(f"O pacote retirado é do tipo LEVE: {leves[0]}\n")

            if leves[0][-1] == True :
                qtdRisco += 1 

            expedidos.append(leves[0])
            leves.popleft()  
            print(f"Pedidos: {pedidos}\n")
            print(f"Expedidos: {expedidos}\n")

        elif len(pesados) > 0 :
            print(f"O pacote retirado é do tipo PESADO: {pesados[0]}")

            if pesados[0][-1] == True :
                qtdRisco += 1 

            expedidos.append(pesados[0])
            pesados.popleft()  
            print(f"Pedidos: {pedidos}\n")
            print(f"Expedidos: {expedidos}\n")

        elif len(normais) > 0 :
            print(f"O pacote retirado é do tipo NORMAL: {normais[0]}")

            if normais[0][-1] == True :
                qtdRisco += 1 

            expedidos.append(normais[0])
            normais.popleft()  
            print(f"Pedidos: {pedidos}\n")
            print(f"Expedidos: {expedidos}\n")
            qtdNormais += 1

        else : 
            print("\n --- Não há pedidos a serem expedidos --- \n")
            
    elif menu == 3:
        if len(urgentes) > 0 :
            print(f"O próximo pacote a ser retirado é do tipo URGENTE: {urgentes[0]}")
            
        elif len(leves) > 0 :
            print(f"O próximo pacote a ser retirado é do tipo LEVE: {leves[0]}")

        elif len(pesados) > 0 :
            print(f"O próximo pacote a ser retirado é do tipo PESADO: {pesados[0]}")

        elif len(normais) > 0 :
            print(f"O próximo pacote a ser retirado é do tipo NORMAL: {normais[0]}")

        else : 
            print("\n --- Não há pedidos a serem consultados --- \n")

    elif menu == 4 :
        if len(expedidos) > 0 :
            print('\n--- Desfazendo última expedição ---\n')
            print(f'A última expedição foi {expedidos[-1]}')            
            matrizCapacidadeMaxima[expedidos[-1][4]][expedidos[-1][5]] += expedidos[-1][3] 
            print("\n Matriz de capacidade máxima restaurada: \n", matrizCapacidadeMaxima, "\n")

        else :
            print(" -- Não há pedidos expedidos --")
            continue 

        if expedidos[-1][1] == 1 :
            qtdUrgentes -= 1
            urgentes.insert(0, expedidos[-1])
            expedidos.pop()
            print(f"\n Lista de pedidos expedidos: {expedidos} \n")
            print(f"Pedidos: {pedidos}\n")

        elif expedidos[-1][2] <= 5:
            if expedidos[-1][-1] == True :
                qtdRisco -= 1
            leves.insert(0, expedidos[-1])
            expedidos.pop()
            print(f"\n Lista de pedidos expedidos: {expedidos} \n")
            print(f"Pedidos: {pedidos}\n")
        
        elif expedidos[-1][2] >= 20:
            if expedidos[-1][-1] == True :
                qtdRisco -= 1
            pesados.insert(0, expedidos[-1])
            expedidos.pop()        
            print(f"\n Lista de pedidos expedidos: {expedidos} \n")
            print(f"Pedidos: {pedidos}\n")
            
        elif expedidos[-1][1] == 2 and (5 < expedidos[-1][2] < 20) :
            if expedidos[-1][-1] == True :
                qtdRisco -= 1            
            qtdNormais -= 1
            normais.insert(0, expedidos[-1])
            expedidos.pop()
            print(f"\n Lista de pedidos expedidos: {expedidos} \n")
            print(f"Pedidos: {pedidos}\n")

        else :
            print("\n--- Pacote inválido ---\n")


    elif menu == 5 :
        print("\n--- Exibindo relatório ---\n")
        print("Custo da loja 0: ", np.sum(matrizCustoPedido, 1)[0], "\n")
        print("Custo da loja 1: ", np.sum(matrizCustoPedido, 1)[1], "\n")
        print("Custo da loja 2: ", np.sum(matrizCustoPedido, 1)[2], "\n")
        print("Custo do depósito 0: ", np.sum(matrizCustoPedido, 0)[0], "\n")
        print("Custo do depósito 1: ", np.sum(matrizCustoPedido, 0)[1], "\n")
        print("Custo do depósito 2: ", np.sum(matrizCustoPedido, 0)[2], "\n")
        print("Custo total: ", np.sum(matrizCustoPedido), "\n")
        print(f"Quantidade de pedidos urgentes expedidos: {qtdUrgentes}\nQuantidade de pedidos normais expedidos: {qtdNormais} \nQuantidade de pedidos com risco expedidos: {qtdRisco} \n")

    elif menu == 6 :
        break

    else : 
        print("Opção inválida! \n")
        continue
