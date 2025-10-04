estoque = []
i = 0

while i <= len(range(5)):
    produto = input(f"Digite o nome do produto {i}: ")
    quantidade = int(input(f"Digite a quantidade do produto {i}: "))
    estoque.append([produto, quantidade])
    
    if(estoque[i][1] < 10) : estoque[i][1] = "Estoque baixo"
    i += 1

print(estoque)