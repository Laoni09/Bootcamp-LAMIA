from classes.Produto import Produto

# mesma coisa da pratica 1 mas com função
def cadastrar_produto(estoque, nome, preco, quantidade):
    estoque.append(Produto(nome, preco, quantidade))

    # itera pelos produto e verifica se ele já existe
    if nome in [p.nome for p in estoque]:
        print('Produto já cadastrado!')

    # impressão
    print('Produto cadastrado com sucesso!')