dicionario = {
    "nome": "Star Wars - Episódio IV - Uma nova esperança",
    "diretor": "George Lucas",
    "lançamento": 1977,
    "bilheteria": 775000000.00
}
print(f"O dicionário completo é {dicionario}")
print(f"O valor da chave nome é {dicionario['nome']}")
dicionario["gênero"] = "Space opera"
print(f"O dicionário completo é {dicionario}")

#Algumas funcoes diferentes
print(f"O método .keys() retorna \n{dicionario.keys()}")
print("Se percorrermos a lista retornada com um loop for teremos: ")
for chave in dicionario.keys():
    print(chave)
print(f"\nO método .values() retorna \n{dicionario.values()}")
print("Se percorrermos a lista retornada com um loop for teremos: ")
for valor in dicionario.values():
    print(valor)
print(f"\nO método .items() retorna \n{dicionario.items()}")
print("Como foi retornada uma lista de tuplas e as tuplas podem ser desempacotadas, teremos: ")
for chave, valor in dicionario.items():
    print(f"{chave} -- {valor}")