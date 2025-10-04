temperatura1 = float(input("Digite a primeira temperatura registrada: "))
temperatura2 = float(input("Digite a segunda temperatura registrada: "))
temperatura3 = float(input("Digite a terceira temperatura registrada: "))

def calcularMediaTemperatura(t1, t2, t3) :
    return (t1 + t2 + t3) / 3

def calcularDiferenca(t1, t2, t3):
    return max(t1, t2, t3) - min (t1, t2, t3) 

mediaTemperatura = calcularMediaTemperatura(temperatura1, temperatura2, temperatura3)
print("A média é: ", mediaTemperatura)

diferenca = calcularDiferenca(temperatura1, temperatura2, temperatura3)
print("A diferença entre a maior e a menor temperatura é: ", diferenca)

print("A média é maior que 40 ou há alguma temperatura maior que 50°C? ", mediaTemperatura > 40 or (temperatura1 > 50 or temperatura2 > 50 or temperatura3 >50))