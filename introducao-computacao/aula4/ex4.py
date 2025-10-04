n1 = float(input("Digite a n1: "))
n2 = float(input("Digite a n2: "))
n3 = float(input("Digite a n3: "))

def verificaMedia(n1, n2, n3):
    media = (n1 + n2 + n3) / 3

    if(media >= 7) : return "Aprovado"
    elif(5 <= media) : return "Recuperação"
    else : return "Reprovado"

print(verificaMedia(n1, n2, n3))