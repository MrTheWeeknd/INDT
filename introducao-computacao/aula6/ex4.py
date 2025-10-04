menu = -1

while(menu != 5) :
    n1 = int(input("Digite o primeiro número: "))
    n2 = int(input("Digite o segundo número: "))
    menu = int(input("Selecione a operação: \n [1] -> + \n [2] -> - \n [3] -> * \n [4] -> / \n [5] -> Sair \n"))
    if(menu == 1) : 
        operacao = n1 + n2
        print("O resultado é", operacao)
        continue
    elif(menu == 2) : 
        operacao = n1 - n2
        print("O resultado é", operacao)
        continue
    elif(menu == 3) : 
        operacao = n1 * n2
        print("O resultado é", operacao)
        continue
    elif(menu == 4) : 
        operacao = n1 / n2
        print("O resultado é", operacao)
        continue
    elif(menu == 5) :
        break
    else : "Operação inválida"
    continue
