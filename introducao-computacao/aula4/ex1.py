numero = float(input("Digite um número que deseja verificar: "))

def verificaNumero(numero) :
    if(numero >= 0) : return "Positivo" 
    else : return "Negativo"

print(verificaNumero(numero))