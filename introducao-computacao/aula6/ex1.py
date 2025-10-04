n = int(input("Digite o limite de interação: "))
numero = 1
soma = 0

while(numero <= n) :
    if(numero % 2 == 0) : 
        soma = soma + numero
    numero = numero + 1

print(soma)
    