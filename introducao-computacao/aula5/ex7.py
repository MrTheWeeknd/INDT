numero = int(input("Insira o número para exibir o fatorial: "))
n = 1

for n in range (numero) :
    fatorial = n * (numero - n)
    print(fatorial)
    numero = numero + 1

print(fatorial)