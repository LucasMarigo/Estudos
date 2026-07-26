calorias = []
resposta = ""
while resposta.upper() != "NAO":
    caloria = int(input("Por favor, informe a quantidade de calorias consumidas nesta refeição: "))
    calorias.append(caloria)
    resposta = input("Deseje SIM para informar mais uma caloria ou NÃO para encerrar a digitação")
total = 0
print("As calorias informadas para esta dia foram: ")
for caloria in calorias:
    total = total + caloria
    print(caloria)
media = total / len(calorias)
print(f"Ao longo do dia foram consumidas {total} calorias, com uma media de {media:.2f} calorias por refeição")