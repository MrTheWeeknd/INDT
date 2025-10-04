#criando classe
class Carro:
    #definindo construtor
    def __init__(self, tipo: str, cor: str, placa: str, numeroPortas: int):
        self.tipo = tipo
        self.cor = cor
        self.placa = placa
        self.numeroPortas = numeroPortas
    #definindo métodos
    def ligar(self):
        print(f"{self.tipo} ligado")
    
    def acelerar(self):
        print(f"{self.tipo} está acelerando")

    def frear(self):
        print(f"{self.tipo} está freando")

meu_carro = Carro(tipo="Ferrari", cor="Vermelho", placa="JKL-001", numeroPortas = 4)
meu_carro.ligar()
meu_carro.acelerar()
meu_carro.frear()