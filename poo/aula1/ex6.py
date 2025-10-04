class Paciente :
    def __init__ (self, nome, idade, cpf, doenca):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf
        self.doenca = doenca
    
    def exibir_dados(self):
        print(f"O nome do paciente é {self.nome}, ele tem {self.idade} anos, o número do CPF é {self.cpf} e está doente de {self.doenca} ")

    def atualizar_doenca(self):
        novaDoenca = input(f"Qual o seu novo diagnóstico, paciente {self.nome}? ")
        print(f"O nome do paciente é {self.nome}, ele tem {self.idade} anos, o número do CPF é {self.cpf} e o novo diagnóstico de doença é {novaDoenca} ")

paciente1 = Paciente("Lucas", 22, 70468410201, doenca = input(f"Qual a sua doença, paciente Lucas? "))
paciente2 = Paciente("Maria", 22, 12345678900, doenca = input(f"Qual a sua doença, paciente Maria? ") )
paciente1.exibir_dados()
paciente2.exibir_dados()
paciente1.atualizar_doenca()