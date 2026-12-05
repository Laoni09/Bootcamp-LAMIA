def buscar_produto(estoque, nome):
    for p in estoque:
        if p.nome == nome:
            print(f"Nome: {p.nome}, Preço: {p.preco}, Quantidade: {p.quantidade}")
            break
    else:
        print('Produto não encontrado!')