numero = int(input("Digite um número: "))

def operaNumero(numero) :
    if(numero >= 0) : return numero**0.5
    else : return int(numero**2)

print(operaNumero(numero))