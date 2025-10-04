from collections import deque

pilha = deque()

while True:
    menu = int(input("1 - Visitar página\n2 - Voltar\n3 - Página atual\n4 - Sair\n"))

    if menu == 1:
        url = input(f"Digite a url: ")
        pilha.append(url)
    elif menu == 2:
        if len(pilha) == 0:
            print("Não há páginas para voltar")
        else:
            pilha.pop()
    elif menu == 3:
        if len(pilha) == 0:
            print("Não há páginas visitadas")
        else:
            print(f"Página atual: {pilha[-1]}")
    elif menu == 4:
        break
    else:
        print("Opção inválida.")
