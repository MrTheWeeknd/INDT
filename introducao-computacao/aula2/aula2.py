# # # # # print('Hello World!')
# # # # # ##

# # # # # x = 10
# # # # # print(type(x))
# # # # # ##

# # # # # cidade1 = 'São Paulo'
# # # # # cidade2 = 'Rio de Janeiro'

# # # # # print(cidade1.strip())
# # # # # print(cidade1.lower())
# # # # # print(cidade1.upper())
# # # # # print(cidade1.replace("São", "Santo"))
# # # # # print(cidade1.find("Paulo"))
# # # # # print(cidade1.rfind("o"))
# # # # # print(cidade1.index("São"))
# # # # # print(cidade1.find("a"))
# # # # # print(cidade2.split())
# # # # # print(cidade2[0:8])
# # # # # print(cidade2[0:6:2])
# # # # # print(cidade2[-1])
# # # # # print(cidade2[4:])
# # # # # print(cidade2[:6])
# # # # # print(cidade2[::2])
# # # # # print(cidade2[::-1])
# # # # # print("de" in cidade2)
# # # # # print("De" in cidade2)

# # # # # palindromo = "socorram me subi no onibus em marrocos"
# # # # # print(palindromo[::-1]) 

# # # # ## Exercicio verificar se uma frase é palindromo
# # # # # frase = input("Digite uma frase: ")
# # # # # def verifica_palindromo(frase):
# # # # #     frase = frase.replace(" ", "").lower()
# # # # #     if(frase == frase[::-1]):
# # # # #         return True
# # # # #     else:
# # # # #         return False
    
# # # # # print(verifica_palindromo(frase))


# # # # ## Extrair informações de uma string
# # # # string = "NF:BR-2025/09/03-INV-004587|Total=R$12.345,67|Status=APROVADO"

# # # # print("Questão 1: ", string[3:5])
# # # # print("Questão 2: ", string[6:16].replace("/", " ").split())
# # # # print("Questão 3: ", string[17:27][-3:])
# # # # print("Questão 4: ", string[34:45])
# # # # print("Questão 5: ", string[53:61][::-1])
# # # # print("Questão 6: ", string[6:16][::2])


# # # # print("VERSÃO REFATORADA")
# # # # lista = string.split("|")
# # # # print(lista)
# # # # print("1: ", lista[0].split("-")[0][3:])
# # # # print("2: ", lista[0].split("-")[1].split("/"))
# # # # print("3: ", lista[0].split("/")[2][-3:])
# # # # print("4: ", lista[1].split("=")[1])
# # # # print("5: ", lista[2].split("=")[1][::-1])
# # # # print("6: ", lista[0].split("-")[1][::2])

# # # cidade = input("Digite o nome da cidade: ")
# # # estado= input("Digite o nome do estado: ")
# # # print(f"Informação: {cidade}/{estado}")

# # # idade = input("Digite a sua idade: ")
# # # print(type(idade))
# # # idadeInt = int(idade)
# # # print(type(idadeInt))

# # nome = input("Digite seu nome: ")
# # sobrenome = input("Digite seu sobrenome: ")
# # email = f"{nome}.{sobrenome}@empresa.com"
# # print(email.lower())

# frase = input("Digite uma frase com 3 palavras entre colchetes: ")
# fraseMelhorada = frase.replace("[", "").replace("]", "")
# print(fraseMelhorada)

nomeCompleto = input("Digite seu nome completo: ")
idade = input("Digite sua idade: ")
telefone = input("Digite seu telefone: ")
print(f"Seu nome é {nomeCompleto}, sua idade é {idade} e seu telefone é {telefone}")