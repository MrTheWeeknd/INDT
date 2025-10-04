from collections import deque 

urgentes = deque()
leves = deque()
volumosos = deque()
normais = deque()
pacotes = deque()

while True :
    menu = int(input("---- Digite o que você deseja fazer ---- \n 1 - Adicionar pacote \n 2 - Expedir próximo pacote \n 3 - Consultar próximo pacote \n 4 - Sair \n Sua escolha: "))

    if menu == 1:
        print("---- Insira as informações sobre o pacote: ---- \n")
        codigo = int(input("Digite o código do pacote: "))
        tipo = int(input("Digite o tipo do pacote: \n 1 - Urgente \n 2 - Normal \n"))
        peso = float(input("Digite o peso do pacote (kg): "))

        if tipo == 1 :
            urgentes.append([codigo, tipo, peso])
            print(f"Urgentes: {urgentes}")
            pacotes.append(urgentes)
            print(f"Pacotes: {pacotes}")
        elif peso <= 5 :
            leves.append([codigo, tipo, peso])
            print(f"Leves: {leves}")
            pacotes.append(leves)
            print(f"Pacotes: {pacotes}")
        elif peso > 20 : 
            volumosos.append([codigo, tipo, peso])
            print(f"Volumosos: {volumosos}")
            pacotes.append(volumosos)
            print(f"Pacotes: {pacotes}")
        elif tipo == 2 and 5 < peso <= 20 :
            normais.append([codigo, tipo, peso])
            print(f"Normais: {normais}")
            pacotes.append(normais)
            print(f"Pacotes: {pacotes}")
        else : 
            print("Pacote inválido")

    elif menu == 2:
        if len(urgentes) > 0 :
            print(f"O próximo pacote retirado é do tipo URGENTE: {urgentes[0]}")
            urgentes.popleft()    
            print(f"Pacotes: {pacotes}")
        elif len(leves) > 0 :
            print(f"O próximo pacote retirado é do tipo LEVE: {leves[0]}")
            leves.popleft()  
            print(f"Pacotes: {pacotes}")
        elif len(volumosos) > 0 :
            print(f"O próximo pacote retirado é do tipo LEVE: {volumosos[0]}")
            volumosos.popleft()  
            print(f"Pacotes: {pacotes}")
        elif len(normais) > 0 :
            print(f"O próximo pacote retirado é do tipo LEVE: {normais[0]}")
            normais.popleft()  
            print(f"Pacotes: {pacotes}")
        else : 
            print("\n --- Não há pacotes a serem retirados --- \n")
             
    elif menu == 3:
        if len(urgentes) > 0 :
            print(f"O próximo pacote a ser retirado é do tipo URGENTE: {urgentes[0]}")
        elif len(leves) > 0 :
            print(f"O próximo pacote a ser retirado é do tipo LEVE: {leves[0]}")
        elif len(volumosos) > 0 :
            print(f"O próximo pacote a ser retirado é do tipo VOLUMOSO: {volumosos[0]}")
        elif len(normais) > 0 :
            print(f"O próximo pacote a ser retirado é do tipo NORMAL: {normais[0]}")
        else : 
            print("\n --- Não há pacotes a serem consultados --- \n")

    elif menu == 4 :
        break

    else :
        print("\n ---- Opção inválida ---- \n")
        continue

