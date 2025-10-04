class Aluno :
    def __init__ (self, aluno, nota1, nota2) :
        self.aluno = aluno
        self.nota1 = nota1
        self.nota2 = nota2

    def calcularMedia(self) :
        media = (self.nota1 + self.nota2)/2
        print(f"A média é {media}")
        return media

    def conferirAprovacao(self) :
        mediaFinal = self.calcularMedia()
        if(mediaFinal >= 7) : print("Aprovado")
        else: print("Reprovado")

aluno1 = Aluno("Lucas", 10, 10)
aluno2 = Aluno("Maria", 8, 5)

aluno1.calcularMedia()
aluno1.conferirAprovacao()
aluno2.conferirAprovacao()