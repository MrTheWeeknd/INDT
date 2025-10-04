class Restaurante :
    def __init__(self, nome, cardapio):
        self.nome = nome
        self.cardapio = cardapio

    def __str__(self):
        return f"Bem-vindo(a) ao restaurante {self.nome}\n"

    def adicionar_prato(self):
        for i in range(3):
            prato = input(f"Insira o nome do prato {i}: ")
            self.cardapio.append(prato)

    def listar_cardapio(self):
        print(f"Cardápio: {self.cardapio}")

    def atender_cliente(self):
        for i in range(2):
            nome_cliente = input("Insira o nome do cliente que deseja atender: \n")
            print(f"Cardápio: {self.cardapio}")
            prato = input(f"Qual prato o(a) cliente {nome_cliente} deseja? ")

            if prato in self.cardapio :
                print("O prato está disponível para servir")
            else: 
                print("O prato não está disponível para servir") 

prato1 = Restaurante("Sabor caseiro", [])
print(prato1)
prato1.adicionar_prato()
prato1.listar_cardapio()
prato1.atender_cliente()