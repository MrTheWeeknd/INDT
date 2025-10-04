frutas = ["maça", "banana", "laranja", "pera", "kiwi", "manga", "maça"]
frutas2 = ["melancia"]
numeros = [1, 2, 3, 4, 5]
listaDeListas = [frutas, numeros]

print(frutas[0]) # maça
print(frutas[-1]) # laranja

# modificar elementos
print(frutas[1]) = "abacaxi"

print(frutas.append("uva")) # adiciona no final
print(frutas.insert(1, "morango")) # adiciona na posição desejada

print(frutas.remove("maça")) # remove o elemento
print(frutas.pop()) # remove o último elemento

print(frutas.sort()) # ordena a lista
print(frutas.reverse()) # inverte a lista

print(frutas[:3]) # fatiamento
print(frutas[1:]) # do índice 1 até o final
print(frutas[:-1]) # do início até o penúltimo
print(frutas[-1:-5:-1]) # do último até o quinto (invertido)

print(frutas.count("maça")) # conta quantas vezes o elemento aparece
print(frutas.index("kiwi")) # retorna o índice do elemento
print(frutas.copy()) # copia a lista
print(len(frutas)) # tamanho da lista
print(frutas.clear()) # limpa a lista

print(frutas + frutas2) # concatena listas
print(frutas * 3) # repete a lista
print("maça" in frutas) # verifica se o elemento está na lista
print("abacaxi" not in frutas) # verifica se o elemento não está na lista

print(sum(numeros)) # soma os elementos


