import numpy as np

temp1 = float(input("Digite a temperatura 1 em Celsius: "))
temp2 = float(input("Digite a temperatura 2 em Celsius: "))
temp3 = float(input("Digite a temperatura 3 em Celsius: "))
temp4 = float(input("Digite a temperatura 4 em Celsius: "))
temp5 = float(input("Digite a temperatura 5 em Celsius: "))
temp6 = float(input("Digite a temperatura 6 em Celsius: "))
temp7 = float(input("Digite a temperatura 7 em Celsius: "))
temp8 = float(input("Digite a temperatura 8 em Celsius: "))

vetorCelsius = np.array([temp1, temp2, temp3, temp4, temp5, temp6, temp7, temp8])
vetorFahrenheit = np.empty([])
menor = vetorCelsius[0]
maior = vetorCelsius[0]
media = 0

for temperatura in range(len(vetorCelsius)) :
    print((vetorCelsius[temperatura] * 9/5) + 32)
    vetorFahrenheit.add((vetorCelsius[temperatura] * 9/5) + 32)
    
    

print("Valores em °C: ", vetorCelsius)
print("Valores em Fahrenheit: ", vetorFahrenheit)

# if(vetorCelsius[temperatura] < menor ) : menor = vetorCelsius[temperatura]
# if(vetorCelsius[temperatura] > maior) : maior = vetorCelsius[temperatura]


        

