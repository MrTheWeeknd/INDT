lado1 = float(input("Digite o valor do lado1: "))
lado2 = float(input("Digite o valor do lado2: "))
lado3 = float(input("Digite o valor do lado3: "))

def verificaTriangulo(l1, l2, l3) :
    if(l1 == l2 == l3) : return "Equilátero"
    elif((l1 != l2 != l3) and (l1 !=  l3)) : return "Escaleno"
    else : return "Isósceles"

print(verificaTriangulo(lado1, lado2, lado3))