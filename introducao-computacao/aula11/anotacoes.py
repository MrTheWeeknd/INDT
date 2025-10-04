#PILHA

# maneira mais eficiente de implementar pilhas
# porém posso também usar listas normais como pilhas, ou seja, pilha = []

from collections import deque

pilha = deque()
pilha.append(1)
pilha.append(2) 
pilha.append(3)

print("pilha:", pilha)
print(pilha.pop()) 
print(pilha[-1])


#FILA

from collections import deque

fila = deque()
fila2 = deque()
fila.append(1)
fila.appendleft(2)
fila.appendleft(3)
fila.insert(2,4)
fila2.append(["Lucas", 23]) 


print("fila: ", fila)
print(fila.popleft()) 
print(fila[0])
print(fila2[0][1])