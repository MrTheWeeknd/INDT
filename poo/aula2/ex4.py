class Aluno:
    def __init__(self, nome, idade, curso):
        self.nome = nome
        self.idade = idade
        self.curso = curso

    def __str__(self):
        return f"Olá! Eu me chamo {self.nome}, tenho {self.idade} anos e curso {self.curso}"
    
class Escola:
    def __init__(self, escola, lista_de_alunos):
        self.escola = escola
        self.lista_de_alunos = lista_de_alunos  

    def adicionar_aluno(self):
        for i in range(2): 
            nome = input(f"Digite o nome do aluno {i}: ")
            idade = int(input(f"Digite a idade do aluno {i}: "))
            curso = input(f"Digite o curso do aluno {i}: ")

            self.lista_de_alunos.append(Aluno(nome, idade, curso))

    def __str__(self):
        saudacao = f"Bem-vindo à escola {self.escola}! A nossa lista de alunos é:\n"
        for aluno in self.lista_de_alunos:
            saudacao += str(aluno) + "\n"
        return saudacao


escola = Escola("Adventista", [])
escola.adicionar_aluno()
print(escola)
