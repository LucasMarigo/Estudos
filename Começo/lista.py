lista1 = []
lista2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lista3 = [1, 2, 3, "texto", True]
print(f"A lista 1 é do tipo {type(lista1)}")
print(lista1)
print(f"A lista 2 é do tipo {type(lista2)}")
print(lista2)
print(f"A lista 3 é do tipo {type(lista3)}")
print(lista3)


cavaleiros_jedi = ["Obi-wan Kenobi", "Mace Windu", "Mestre Yoda", "Luke Skywalker", "Anakin Skywalker"]
for jedi in cavaleiros_jedi:
    print(f"{jedi} é um dos cavaleiros da ordem Jedi")

cavaleiros_jedi = ["Obi-wan Kenobi", "Mace Windu", "Mestre Yoda", "Luke Skywalker", "Anakin Skywalker"]
print(cavaleiros_jedi[0]) #Exibe o primeiro elemento da lista
print(cavaleiros_jedi[1]) #Exibe o segundo elemento da lista
print(cavaleiros_jedi[-1]) #Exibe o último elemento da lista
print(cavaleiros_jedi[1:3]) #Exibe os elementos que estão entre os índices 1 e 3, onde o 3 não está incluído
print(cavaleiros_jedi[:3]) #Exibe os elementos que estão entre o início da lista e o índice 3, onde o 3 não está incluído
print(cavaleiros_jedi[2:]) #Exibe os elementos que estão entre o índice 2 e o final da lista

cavaleiros_jedi = ["Obi-Wan Kenobi", "Mace Windu", "Mestre Yoda", "Luke Skywalker", "Anakin Skywalker"]
print(f"A lista original é \n{cavaleiros_jedi}")
cavaleiros_jedi.append("Mestre Yoda")
print(f"Após a adição do elemento Mestre Yoda utilizando o append, a lista é \n{cavaleiros_jedi}")
print(f"O índice do elemento Mace Windu é {cavaleiros_jedi.index('Mace Windu')}")
cavaleiros_jedi.insert(1, "Rey")
print(f"Após a adição do elemento Rey na posição 1 utilizando o insert, a lista é \n{cavaleiros_jedi}")
print(f"A contagem do elemento Mestre Yoda é {cavaleiros_jedi.count('Mestre Yoda')}")
cavaleiros_jedi.pop()
print(f"Após o uso do pop, a lista é \n{cavaleiros_jedi}")
cavaleiros_jedi.pop(0)
print(f"Após o uso do pop com o índice 0, a lista é \n{cavaleiros_jedi}")
cavaleiros_jedi.reverse()
print(f"Após o uso do reverse, a lista é \n{cavaleiros_jedi}")
cavaleiros_jedi.sort()
print(f"Após o uso do sort, a lista é \n{cavaleiros_jedi}")
cavaleiros_jedi.sort()
print(f"Após o uso do sort(reverse=True), a lista é \n{cavaleiros_jedi}")