n1 = int(input("Digite o n1: "))
n2 = int(input("Digite o n2: "))
n3 = int(input("Digite o n3: "))

def verificaMaior(n1, n2, n3) :
    if (n1 >= n2 and  n1 >= n3) : return f"O número maior é {n1}"
    elif (n2 >= n3 and n2 >= n1) : return f"O número maior é {n2}"
    else : return f"O número maior é {n3}"

print(verificaMaior(n1, n2, n3))