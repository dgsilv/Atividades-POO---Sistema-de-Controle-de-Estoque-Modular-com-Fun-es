estoque_comida = {
    "sanduíche": 5,
    "bolo": 6,
    "biscoito": 7,
    "chocolate": 12,
    "fruta": 9,
    "iogurte": 4,
    "salada": 3,
    "sopa": 6,
    "pizza": 2,
    "macarrão": 8
}

estoque_bebida = {
    "refrigerante": 10,
    "suco": 8,
    "água": 20,
    "café": 15,
    "leite": 12,
    "chá": 7,
    "suco de laranja": 9,
    "refrigerante de limão": 5,
    "água de coco": 6,
    "suco de uva": 4
}


def mostrar_estoque(estoque_escolhido):

    print("\nEstoque atual:")
    for produto, quantidade in estoque_escolhido.items():
        print(f"{produto}: {quantidade}")


def adicionar_produto(nome, quantidade, estoque_escolhido):

    if nome in estoque_escolhido:
        estoque_escolhido[nome] += quantidade
        print(f"Adicionado {quantidade} unidades de {nome}. Novo total: {estoque_escolhido[nome]}")
    else:
        estoque_escolhido[nome] = quantidade
        print(f"Novo produto adicionado: {nome} com {quantidade} unidades")


def remover_produto(nome, quantidade, estoque_escolhido):

    if nome in estoque_escolhido:
        if estoque_escolhido[nome] >= quantidade:
            estoque_escolhido[nome] -= quantidade
            print(f"Removido {quantidade} unidades de {nome}. Novo total: {estoque_escolhido[nome]}")
        else:
            print(f"Não há estoque suficiente de {nome}")
    else:
        print(f"Produto {nome} não encontrado")


def consultar_produto(nome, estoque_escolhido):
    if nome in estoque_escolhido:
        print(f"{nome}: {estoque_escolhido[nome]} unidades")
    else:
        print(f"Produto {nome} não encontrado")


def menu():
    while True:
        print("\nOpções:")
        print("1. Mostrar estoque")
        print("2. Adicionar produto")
        print("3. Remover produto")
        print("4. Consultar produto")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            tipo = input("Gerenciar 'comida' ou 'bebida'? ").lower()
            if tipo == 'comida':
                mostrar_estoque(estoque_comida)
            elif tipo == 'bebida':
                mostrar_estoque(estoque_bebida)
            else:
                print("Tipo inválido. Escolha 'comida' ou 'bebida'.")
        elif opcao == '2':
            tipo = input("Gerenciar 'comida' ou 'bebida'? ").lower()
            if tipo == 'comida':
                nome = input("Nome do produto: ")
                try:
                    quantidade = int(input("Quantidade: "))
                    if quantidade > 0:
                        adicionar_produto(nome, quantidade, estoque_comida)
                    else:
                        print("Quantidade deve ser maior que zero.")
                except ValueError:
                    print("Quantidade inválida. Insira um número inteiro.")
            elif tipo == 'bebida':
                nome = input("Nome do produto: ")
                try:
                    quantidade = int(input("Quantidade: "))
                    if quantidade > 0:
                        adicionar_produto(nome, quantidade, estoque_bebida)
                    else:
                        print("Quantidade deve ser maior que zero.")
                except ValueError:
                    print("Quantidade inválida. Insira um número inteiro.")
            else:
                print("Tipo inválido. Escolha 'comida' ou 'bebida'.")
        elif opcao == '3':
            tipo = input("Gerenciar 'comida' ou 'bebida'? ").lower()
            if tipo == 'comida':
                nome = input("Nome do produto: ")
                try:
                    quantidade = int(input("Quantidade: "))
                    if quantidade > 0:
                        remover_produto(nome, quantidade, estoque_comida)
                    else:
                        print("Quantidade deve ser maior que zero.")
                except ValueError:
                    print("Quantidade inválida. Insira um número inteiro.")
            elif tipo == 'bebida':
                nome = input("Nome do produto: ")
                try:
                    quantidade = int(input("Quantidade: "))
                    if quantidade > 0:
                        remover_produto(nome, quantidade, estoque_bebida)
                    else:
                        print("Quantidade deve ser maior que zero.")
                except ValueError:
                    print("Quantidade inválida. Insira um número inteiro.")
            else:
                print("Tipo inválido. Escolha 'comida' ou 'bebida'.")
        elif opcao == '4':
            tipo = input("Gerenciar 'comida' ou 'bebida'? ").lower()
            if tipo == 'comida':
                nome = input("Nome do produto: ")
                consultar_produto(nome, estoque_comida)
            elif tipo == 'bebida':
                nome = input("Nome do produto: ")
                consultar_produto(nome, estoque_bebida)
            else:
                print("Tipo inválido. Escolha 'comida' ou 'bebida'.")
        elif opcao == '5':
            repor_automatico()  # Aplica a ambos os estoques
            salvar_relatorio()  # Salva ambos os estoques
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida. Tente novamente.")


def salvar_relatorio():
    with open("estoque.txt", "w") as file:
        file.write("Estoque de Comida:\n")
        for produto, quantidade in estoque_comida.items():
            file.write(f"{produto}: {quantidade}\n")
        file.write("\nEstoque de Bebida:\n")
        for produto, quantidade in estoque_bebida.items():
            file.write(f"{produto}: {quantidade}\n")
    print("Relatório salvo em estoque.txt")


def repor_automatico():
    print("Repondo estoque de comida...")
    for produto in list(estoque_comida.keys()):
        if estoque_comida[produto] < 3:
            estoque_comida[produto] += 5
            print(f"Reposto {produto} no estoque de comida: nova quantidade = {estoque_comida[produto]}")

    print("Repondo estoque de bebida...")
    for produto in list(estoque_bebida.keys()):
        if estoque_bebida[produto] < 3:
            estoque_bebida[produto] += 5
            print(f"Reposto {produto} no estoque de bebida: nova quantidade = {estoque_bebida[produto]}")


if __name__ == "__main__":
    menu()
