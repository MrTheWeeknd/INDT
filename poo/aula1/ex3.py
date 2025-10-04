class Cachorro:
    def __init__ (self, nome: str, raca: str, idade: int, temperamento: str):
        self.nome = nome
        self.raca = raca
        self.idade = idade
        self.temperamento = temperamento

    def latir(self):
        print(f"Au Au! O cachorro {self.nome} está latindo") 
    
    def apresentarCachorro(self):
        print(f"O nome do cachorro é {self.nome}, a raça dele é {self.raca}, ele tem {self.idade} anos e é {self.temperamento}.")

cachorro1 = Cachorro("Roberto", "SRD", 3, "Calmo")
cachorro1.latir()
cachorro1.apresentarCachorro()

