nome = input("Digite seu nome: ")
idade = int(input("Digite a sua idade: "))
codigo = int(input("Digite seu código de acesso: "))

def validarAcesso(nome, idade, codigo):
    if ((len(nome) > 0) and (18 <= idade <= 60) and ((codigo > 100) and (codigo % 2 == 0))) : return "Acesso válido"
    else : return "Acesso inválido"

print(validarAcesso(nome, idade, codigo))