onibus = 0
carro = 0
moto = 0
bicicleta = 0
outroTransporte = 0

zonaNorte = 0
zonaSul = 0
outraZona = 0

mulher = 0
homem = 0   
outroGenero = 0

gastoBicicleta = 0
gastoMensalBicicleta = 0
outroTransporteZonaNorte = 0
carroZonaSul = 0
mediaIdadeMulherOnibus = 0
somaIdadeMulherOnibus = 0
qtdMulherOnibus = 0


while True :
    transporte = int(input("Qual seu meio de transporte? \n 0-Sair \n 1-Ônibus \n 2-Carro \n 3-Moto \n 4-Bicicleta \n 5-Outros \n"))

    if transporte == 0 : break
    elif transporte == 1 : onibus += 1
    elif transporte == 2 : carro += 1
    elif transporte == 3 : moto += 1
    elif transporte == 4 : bicicleta += 1
    elif transporte == 5 : outroTransporte += 1
    else : 
        print("\n ---------- Opção Inválida ---------- \n")
        continue

    zona = int(input("Qual a zona que você mora? \n 1-Zona Norte \n 2-Zona Sul \n 3-Outros \n"))
    if zona > 3 or zona < 1 :
        print("\n ---------- Opção Inválida ---------- \n")
        continue

    if zona == 1 and transporte == 5 : outroTransporteZonaNorte += 1
    elif zona == 2 and transporte == 2 : carroZonaSul += 1 


    gasto = float(input("Qual o gasto mensal com transporte? \n"))
    if transporte == 4 : 
        gastoBicicleta += gasto
        gastoMensalBicicleta = gastoBicicleta / bicicleta

    idade = int(input("Qual a sua idade? \n"))
    if idade < 0 : 
        print("\n ---------- Opção Inválida ---------- \n")
        continue

    genero = int(input("Qual o seu gênero? \n 1-Feminino \n 2-Masculino \n 3-Outros \n"))
    if genero == 1 : mulher += 1
    elif genero == 2 : homem += 1
    elif genero == 3 : outroGenero += 1
    else : 
        print("\n ---------- Opção Inválida ---------- \n")
        continue

    if genero == 1 and transporte == 1 : 
        somaIdadeMulherOnibus += idade
        qtdMulherOnibus += 1
        mediaIdadeMulherOnibus = somaIdadeMulherOnibus / qtdMulherOnibus

print("Qtd pessoas que usam ônibus:", onibus)
print("Qtd pessoas que usam carro:", carro)
print("Qtd pessoas que usam moto:", moto)
print("Qtd pessoas que usam bicicleta:", bicicleta)
print("Qtd pessoas que usam outro transporte:", outroTransporte)
print("Gasto mensal total com bicicletas:", gastoMensalBicicleta)
print("Qtd pessoas que usam outro transporte e moram na zona norte:", outroTransporteZonaNorte)
print("Qtd pessoas que usam carro e moram na zona sul:", carroZonaSul)
print("Média de idade das mulheres que usam ônibus:", mediaIdadeMulherOnibus)

