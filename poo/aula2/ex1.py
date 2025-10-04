class Prato:
    def __init__ (self, nome, preco, disponibilidade):
        self.nome = nome
        self.preco = preco
        self.disponibilidade = disponibilidade

    def exibir(self):
        print(f"O nome do prato é {self.nome} e custa R${self.preco}")

    def alterar_preco(self):
        novo_preco = float(input(f"Digite o novo preço do prato {self.nome}: "))
        self.preco = novo_preco
        print(f"O novo preço do prato {self.nome} é {novo_preco}")

class Pedidos:
    def __init__(self, listaPratos):
        self.listaPratos = listaPratos
    
    def total (self):
        soma = 0
        for i in range(len(self.listaPratos)) :
            soma += self.listaPratos[i].preco
        return soma

prato1 = Prato("lasanha", 10, True)
prato2 = Prato("Feijoada", 20, True)
prato1.exibir()
prato1.alterar_preco()

listaPratos = Pedidos([prato1, prato2])
print("Total do pedido:", listaPratos.total())
