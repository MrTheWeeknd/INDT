idade = int(input("Digite a sua idade: "))

def calcularMeses(idade) :
    return idade * 12

def calcularDias(idade):
    return idade * 365

def calcularHora(idade):
    return calcularDias(idade) * 24

print("Horas: ", calcularHora(idade))
print("Dias: ", calcularDias(idade))
print("Meses: ", calcularMeses(idade))