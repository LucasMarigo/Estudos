inimigos = [(10, 15), (30,30), (15,25), (7,10)]
for x, y in inimigos:
    print(f"O inimigo esta na posição x={x} e y={y}")
x = int(input("Digite a posição x do inimigo que deseja acertar "))
y = int(input("Digite a posição y do inimigo que deseja acertar "))
if (x, y) in inimigos:
    print("ACERTOU!")
    inimigos.remove((x, y))
else:
    print("Não foi possivel encontrar nenhum inimigo na posição indicada ")
print(f"Os inimigos ainda existem são: {inimigos}")