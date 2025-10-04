import numpy as np

vetorNome = np.empty(10, dtype=object)
vetorQtd = np.empty(10, dtype=object)

while True :
    menu = int(input("\n Escolha o que deseja fazer: \n 1 - Cadastro de um novo produto \n 2 - Alteração da qtd de um produto \n 3 - Exclusão de um produto \n 4 - Exibir produtos cadastrados \n 5 - Consulta por nome de um produto \n 6 - Sair \n"))

    if menu == 1 :
        for i in range(10):
            if vetorNome[i] is None :
                vetorNome[i] = input("Digite o nome do produto que deseja cadastrar: ")
                vetorQtd[i] = int(input("Digite a qtd do novo produto: "))
                print("\n ----- O produto foi cadastrado ------\n")
                break
        if i == 10 : print("\n --- Vetor de produtos está cheio ---- \n")

    elif menu == 2 :
        id = int(input("Digite o ID do produto que deseja alterar a qtd: "))
        if id > 9 :
            print("\n ----- O ID não é válido ----- \n")
            continue
        qtd = int(input("Digite a nova qtd do produto: "))
        vetorQtd[id] = qtd
        print("\n --- A qtd do produto foi atualizada --- \n")

    elif menu == 3 :
        id = int(input("Digite o ID do produto que deseja excluir: "))
        if id > 10 :
            print("\n ----- O ID é inválido ----- \n")
            continue
        vetorNome[id] = None
        vetorQtd[id] = None
        print("\n ----- O produto foi excluído ----- \n")
        
    elif menu == 4 :
        for i in range(10) :
            print("ID:", i, "Nome:", vetorNome[i], "Qtd:", vetorQtd[i])

    elif menu == 5 :
        nome = input("Digite o nome do produto que você quer consultar: ")
        for i in range(10) :
            if vetorNome[i].lower() == nome.lower() :
                print('ID:', i, 'Nome:', vetorNome[i], 'Qtd:', vetorQtd[i])
                break
            else: 
                print(" --- O produto não foi encontrado --- ")
                continue

    elif menu == 6 : break 
    else : 
        print("Opção inválida")
        continue