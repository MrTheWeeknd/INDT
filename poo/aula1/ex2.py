class Pessoa:
    def __init__ (self, nome: str, idade: int, cor: str, escolaridade: str, renda: float):
        self.nome = nome
        self.idade = idade
        self.cor = cor
        self.escolaridade = escolaridade
        self.renda = renda

    def dizerNome(self):
        print(f"Eu me chamo {self.nome}")

    def dizerIdade(self):
        print(f"Tenho {self.idade} anos")
    
    def dizerCor(self):
        print(f"Sou da cor {self.cor}")

    def dizerEscolaridade(self):
        print(f"A minha escolaridade é {self.escolaridade}")

    def dizerRenda(self):
        print(f"A minha renda é de {self.renda}")

    def fazerAniversario(self):
        print(f"Atualmente a pessoa {self.nome} tem {self.idade} anos.")
        self.idade += 1
        print(f"No próximo ano, {self.nome} terá {self.idade} anos")
    
    def apresentar(self):
        print(f"Olá! {self.nome}, tenho {self.idade} anos, sou da cor {self.cor}, tenho {self.escolaridade} e a minha renda mensal é de R${self.renda} \n")


pessoa1 = Pessoa(nome = "Lucas", idade = 23, cor = "Parda", escolaridade= "Ensino superior incompleto", renda= 2200)  
pessoa2 = Pessoa(nome = "Maria", idade = 22, cor = "Branca", escolaridade= "Ensino superior incompleto", renda= 1600)      
pessoa1.apresentar()
pessoa1.fazerAniversario()
pessoa2.apresentar()
pessoa2.fazerAniversario()

        