class Biblioteca:
    def __init__(self, nome, lista_de_livros):
        self.nome = nome
        self.lista_de_livros = []
    
    def adicionar_livro(self) :
        for i in range(3):
            titulo = input(f"Digite o título do livro {i} a ser adicionado: ")
            self.lista_de_livros.append(titulo)
    
    def listar_livros(self) :
        print(f"Lista de livros: {self.lista_de_livros}")

leitor = Biblioteca("Lucas", [])
leitor.adicionar_livro()
leitor.listar_livros()