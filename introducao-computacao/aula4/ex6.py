senha = input("Digite a senha para verificação: ")

def verificaSenha(senha):
    if ((8 > len(senha) > 12) or (senha[0].isdigit()== True) or (senha.find("@") == -1)) : return "Essa senha é inválida"
    else: return "Senha válida"

print(verificaSenha(senha))
