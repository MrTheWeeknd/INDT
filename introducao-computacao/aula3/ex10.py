qtdComodos = int(input("Digite o total de cômodos: "))
consumoMedioPorComodo = float(input("Digite o consumo médio por cômodo: "))
limiteMaximo = 500

def consumoTotal(qtdComodos, consumoMedioPorComodo) :
    return qtdComodos * consumoMedioPorComodo

print("Sua média de consumo por cômodo é maior que 75?", consumoTotal(qtdComodos, consumoMedioPorComodo) > 75, "\n", "Ultrapassa o limite permitido?", consumoTotal(qtdComodos, consumoMedioPorComodo) < limiteMaximo)