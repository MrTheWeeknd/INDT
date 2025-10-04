horaRegistrada = input("Digite a sua hora trabalhada: (ex: 7.5)")

def calcularTamanhoHora(horaRegistrada):
    if(len(horaRegistrada) == 3) : horaRegistrada + "0" 

print(calcularTamanhoHora(horaRegistrada))

minutos = (float(horaRegistrada.split(".")[1]) / 100) * 60

print(f"Suas horas trabalhadas são {horaRegistrada.split(".")[0]}:{str(minutos).split(".")[0][:2]}h")


    