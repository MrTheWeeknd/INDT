nota1 = float(input("Digite a primeira nota: "))
peso1 = int(input("Digite o peso da nota 1: "))

nota2 = float(input("Digite a segunda nota: "))
peso2 = int(input("Digite o peso da nota 2: "))

nota3 = float(input("Digite a terceira nota: "))
peso3 = int(input("Digite o peso da nota 3: "))

def calcularMediaPonderada(nota1, peso1, nota2, peso2, nota3, peso3) :
    return (nota1 * peso1 + nota2 * peso2 + nota3 * peso3) / (peso1 + peso2 + peso3)

print("A média é maior ou igual a 6? ", calcularMediaPonderada(nota1, peso1, nota2, peso2, nota3, peso3) >= 6)