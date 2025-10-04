horarioDeEntrada = input("Digite o horário de início (HH:MM): ")
minutosAdicionados = int(input("Digite quantos minutos você deseja adicionar: "))

def adicionarTempo(hora, incremento) :    
    horario = hora.split(":")[0]
    minuto = hora.split(":")[1]
    
    totalMinutos = int(horario) * 60 + int(minuto) + int(incremento)
    horario = (totalMinutos // 60) % 24
    minuto = (totalMinutos % 60)

    return f"A nova hora é {horario}:{minuto}"


print(adicionarTempo(horarioDeEntrada, minutosAdicionados))