base1 = float(input("Digite o valor da base do primeiro terreno: "))
altura1 = float(input("Digite o valor da altura do primeiro terreno: "))

base2 = float(input("Digite o valor da base do segundo terreno: "))
altura2 = float(input("Digite o valor da altura do segundo terreno: "))

def calcularValorArea(base, altura) :
    return base * altura

print("A área do primeiro terreno é maior que a área do segundo terreno? ", calcularValorArea(base1, altura1) > calcularValorArea(base2, altura2))