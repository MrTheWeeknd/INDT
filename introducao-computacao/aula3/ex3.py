celsius = float(input("Digite a temperatura em Celsius: "))

def calcularFahrenheit(celsius) :
    return (celsius * 9/5) + 32

def calcularKelvin(celsius):
    return celsius + 273.15

print(f"O valor de {round(celsius, 2)}°C em Fahrenheit é {round(calcularFahrenheit(celsius), 2)} e em Kelvin é {round(calcularKelvin(celsius), 2)}")