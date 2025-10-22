temperatura = []
soma = 0
for i in range(1):
    temp = int(input("Digite a temperatura SEGUNDA:"))
    temp = int(input("Digite a temperatura TERÇA:"))
    temp = int(input("Digite a temperatura QUARTA:"))
    temp = int(input("Digite a temperatura QUINTA:"))
    temp = int(input("Digite a temperatura SEXTA:"))
    temp = int(input("Digite a temperatura SABADO:"))
    temp = int(input("Digite a temperatura DOMINGO:"))
    temperatura.append(temp)
media =sum(temperatura) / len(temperatura)/7
print(media)


