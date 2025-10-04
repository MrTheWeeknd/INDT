times = []
gols = [[], [], [], []]
proporcao = 0
quantidadeTimes = 0

for i in range(4) :
    time = input(f"Digite o time {i}: ")
    proporcao = 0
    for j in range(5) :
        gol = int(input(f"Quantos gols o {time} marcou na partida {j}: "))
        if(gol >= 2) : 
            proporcao += 20
        gols[i].append(gol)
    times.append([time, gols[i], proporcao])

for i in range(4):
    if(60 <= times[i][2] < 100) : quantidadeTimes += 1

for i in range(4) :
    print(f"Para o time {times[i][0]} a proporção de mais de 2 gols marcados é {times[i][2]}%")

print(f"A quantidade de times com proporção maior ou igual a 60% é {quantidadeTimes}")