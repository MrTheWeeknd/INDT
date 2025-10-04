entrada = int(input("Digite um número para somar: "))
soma = entrada

while (entrada != 0 and entrada > 0) :
    entrada = int(input("Digite um número para somar: "))
    soma = soma + entrada
    print(soma)
    
    if(entrada == 0) : break

    