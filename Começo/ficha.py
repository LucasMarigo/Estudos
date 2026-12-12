op = 0
ficha = {} #criaçõa do dicionario
while op!= 4:
    print("\nFICHA CADASTRAL")
    print("1 - Incluir informaçoes na ficha")
    print("2 - Recuperar informaçoes da ficha")
    print("3 - Exibir a ficha completa")
    print("4 - Sair")
    op = int(input("informe a opção desejada: "))
    if op == 1:
        chave = input(("\nEm qual campo deseja inserir os dados? "))
        valor = input(f"Qual é o dado que deseja incluir no campo {chave}?")
        ficha.update({chave:valor})
#ficha[chave] = valor #esra notação tambem é muito ustilizada e gera o mesmo efeito da linha acima
    elif op == 2:
        print(f"\nOs campos disponiveis na ficha sao: {ficha.keys()}")
        chave = input("Voce deseja obter os dados de qual campo?")
        if chave in ficha.keys():
            print(F"{chave} -> {ficha.get(chave)}")
            #print(F"{chave} -> {ficha[chave]}") #como o if ja garente que a chave existe, poderiamos utilizar esta notação sem correr riscos
        else:
            print("O campo informado nao existe na ficha cadstral.")
    elif op == 3:
        print("\n---FICHA---")
        for campo, dado in ficha.items():
            print(f"{campo.upper()} -> {dado}")
        print("----------------------------")
    elif op == 4:
        print("Saindo do sistema de ficha cadstral")
        break
    else:
        print("Por favor, escolha uma opção valida")