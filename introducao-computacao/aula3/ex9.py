valorOriginal = float(input("Digite o valor original do produto: "))
valorAtual = float(input("Digite o valor atual do produto: "))

def calcularVariacao(valor1, valor2) :
    diferenca = abs(valor2 - valor1)
    return (diferenca/valor1)*100

print("O produto variou mais de 20%?", calcularVariacao(valorOriginal, valorAtual) >= 20)


    