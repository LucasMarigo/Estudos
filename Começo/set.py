#cria um set vazio
conjunto = set()
#adicionando itens ao conjunto ser
conjunto.add("dodogama")
conjunto.add("Anjanath")
conjunto.add("Brachdios")
conjunto.add("dodogama")
print(f"O conteudo do set que foi recebendo elementos com o metodo add() é \n{conjunto}")
#a repetição de nomes nao se aplica ao set
lista = ["Barioth", "Legiana", "Alatreon", "Fatalis", "Barioth"]
novo_conjunto = set(lista)
print(f"\nPodemos criar um set a partir de uma lista de um outro set pu de qualquer estrutura iteravel. A lista é \n{lista}")
print(f"O conteudo do set construido a partir da lista é \n{novo_conjunto}")#Lista sem a repetição