class ArCondicionado:
    def __init__(self, marca: str, ano: int, valor: float, tipo: str, potencia: int, cor: str, tamanho: int) :
        self.marca = marca
        self.ano = ano
        self.valor = valor
        self.tipo = tipo
        self.potencia = potencia
        self.cor = cor

    def ligar (self):
        print(f"O {self.tipo} está ligado")

    def desligar (self):
        print(f"O {self.tipo} está desligado")

    def gelar (self):
        print(f"O {self.tipo} está gelando")
    
    def ventilar (self):
        print(f"O {self.tipo} está ventilando")

arCondicionado = ArCondicionado(marca = "LG", ano = 2020, valor = 1000, tipo = "split", potencia = 9000, cor = "Branco", tamanho = 2)
