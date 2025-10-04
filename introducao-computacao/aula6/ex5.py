menor = 0 
maior = 0

idade = -1

while(idade != 0) :
    idade = int(input("Digite a idade: "))
    if(idade == 0) : break
    elif(idade >= 18) : maior =+ 1
    else : menor =+ 1

print("Qtd pessoas maiores de idade: ", maior)
print("Qtd pessoas menores de idade: ", menor)