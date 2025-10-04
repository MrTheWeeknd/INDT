entrada = int(input("Insira o número que deseja ver a tabuada: "))
numero = 0 

for numero in range(11) :
    multiplicacao = numero * entrada
    print(f"{entrada} x {numero} = {multiplicacao}")
    numero = numero + 1

