from collections import deque

pilha = deque()
listaPilha = []

for i in range(10):
    elemento = int(input(f"Digite o valor {i}: "))
    pilha.append(elemento)
    listaPilha.append(elemento)


print("Pop da pilha: ", pilha.pop()) 
print("Topo da pilha: ", pilha[-1])
print("Pilha: ", pilha)

print("Pop da pilha: ", listaPilha.pop()) 
print("Topo da pilha: ", listaPilha[-1])
print("Pilha: ", listaPilha)