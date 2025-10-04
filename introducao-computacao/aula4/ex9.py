nome1 = input("Digite o nome do produto 1: ")
qtd1 = int(input("Digite a quantidade do produto 1: "))
preco1 = float(input("Digite o preço do produto 1: "))

nome2 = input("Digite o nome do produto 2: ")
qtd2 = int(input("Digite a quantidade do produto 2: "))
preco2 = float(input("Digite o preço do produto 2: "))

nome3 = input("Digite o nome do produto 3: ")
qtd3 = int(input("Digite a quantidade do produto 3: "))
preco3 = float(input("Digite o preço do produto 3: "))

p1 = [nome1, qtd1, preco1]
p2 = [nome2, qtd2, preco2]
p3 = [nome3, qtd3, preco3]


def estoque(p1, p2, p3) :
    preco1 = p1[2]
    qtd1 = p1[1]

    preco2 = p2[2]
    qtd2 = p2[1]

    preco3 = p3[2]
    qtd3 = p3[1]

    valorTotal = preco1 + preco2 + preco3
    print("-------------------------------------------------------")
    print("O valor total é R$", valorTotal)

    if(qtd1 < 5) :  print("O produto 1 tem menos de 5 unidades")
    if(qtd2 < 5) : print("O produto 2 tem menos de 5 unidades")
    if(qtd3 < 5) : print("O produto 3 tem menos de 5 unidades")

    mediaPrecos = (preco1 + preco2 + preco3)/3
    print("A média de preço é R$:", mediaPrecos)

    if(preco1 > mediaPrecos and qtd1 > 10) : print("O produto 1 está com preço acima da média e tem mais de 10 unidades")
    if(preco2 > mediaPrecos and qtd2 > 10) : print("O produto 2 está com preço acima da média e tem mais de 10 unidades")
    if(preco3 > mediaPrecos and qtd3 > 10) : print("O produto 3 está com preço acima da média e tem mais de 10 unidades")

print(estoque(p1, p2, p3))