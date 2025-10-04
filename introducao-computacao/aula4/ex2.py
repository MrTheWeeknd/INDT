idade = int(input("Digite a sua idade para verificação: "))

def verificaIdade(idade) :
    if (0 <= idade < 18 ) : return "Você é menor de idade"
    else : return "Você é maior de idade"

print(verificaIdade(idade))